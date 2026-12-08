#!/usr/bin/env python3
"""Query the local engineering archive without writing to SQLite."""

import argparse
from contextlib import closing
import json
from pathlib import Path
import re
import sqlite3
import sys
import unicodedata

from build_archive import (
    ARCHIVE_ROOT, DOMAINS, ac_percent, fts_text, global_totals, is_new, markdown_table,
    md_cell, status,
)


def parser_for_cli():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=Path, default=ARCHIVE_ROOT / "data" / "leetcode.sqlite")
    parser.add_argument("--stats", action="store_true", help="show overall and per-domain totals")
    parser.add_argument("--domain", type=str.upper, choices=DOMAINS, metavar="D01..D09|D99")
    parser.add_argument("--subpattern", type=str.lower, metavar="SUB")
    parser.add_argument("--project", metavar="KEYWORD", help="match engineering project labels, e.g. SWAG or Calibration")
    parser.add_argument("--search", metavar="QUERY",
                        help='FTS5 keywords (AND); use double quotes inside QUERY for a literal phrase')
    parser.add_argument("--new-only", action="store_true", help="numeric problem ID > 2750")
    solved = parser.add_mutually_exclusive_group()
    solved.add_argument("--unsolved", action="store_true")
    solved.add_argument("--solved", action="store_true")
    parser.add_argument("--difficulty", type=str.title, choices=("Easy", "Medium", "Hard"))
    parser.add_argument("--similar", metavar="SLUG", help="list cached problems officially linked from SLUG")
    parser.add_argument("--limit", type=int, default=25, help="maximum result count (default: 25)")
    parser.add_argument("--format", choices=("table", "md", "json"), default="table")
    parser.add_argument("--self-test", action="store_true", help="query an isolated temporary archive")
    return parser


def project_domains(keyword):
    keyword = keyword.casefold().strip()
    return {domain_id for domain_id, domain in DOMAINS.items()
            if keyword and any(keyword in project.casefold() for project in domain.projects)}


def search_expression(value):
    """Build a literal MATCH expression, preserving phrases and Chinese adjacency."""
    words = re.findall(r'"([^"]*)"|([^\s"]+)', value)
    tokens = [fts_text(phrase or word).strip() for phrase, word in words]
    tokens = [token for token in tokens if any(char.isalnum() for char in token)]
    if not tokens:
        raise ValueError("--search requires at least one letter or number")
    return " AND ".join('"' + token.replace('"', '""') + '"' for token in tokens)


def query(db, args):
    filters, params = [], []
    matching, mapping_params = [], []
    if args.domain:
        matching.append("m.domain_id = ?")
        mapping_params.append(args.domain)
    if args.subpattern:
        matching.append("m.subpattern = ?")
        mapping_params.append(args.subpattern)
    if args.project is not None:
        domains = sorted(project_domains(args.project))
        if not domains:
            return []
        matching.append("m.domain_id IN (" + ", ".join("?" for _ in domains) + ")")
        mapping_params.extend(domains)
    if args.search is not None:
        if not db.execute("SELECT 1 FROM problems_fts LIMIT 1").fetchone() and db.execute(
            "SELECT 1 FROM problems LIMIT 1"
        ).fetchone():
            raise ValueError("search index is empty; run build_archive.py after downloading")
        filters.append("problems_fts MATCH ?")
        params.append(search_expression(args.search))
    if args.similar:
        filters.append("EXISTS (SELECT 1 FROM problem_similar AS s WHERE s.title_slug = ? "
                       "AND s.similar_slug = p.title_slug AND s.title_slug <> s.similar_slug)")
        params.append(args.similar)
    if args.new_only:
        filters.append("p.numeric_id > 2750")
    if args.solved or args.unsolved:
        filters.append("COALESCE(p.local_solved, 0) = ?")
        params.append(int(args.solved))
    if args.difficulty:
        filters.append("p.difficulty = ?")
        params.append(args.difficulty)

    map_where = "WHERE " + " AND ".join(matching) if matching else ""
    map_join = "JOIN" if matching else "LEFT JOIN"
    fts_join = "JOIN problems_fts ON problems_fts.title_slug = p.title_slug" if args.search is not None else ""
    where = "WHERE " + " AND ".join(filters) if filters else ""
    search_order = "bm25(problems_fts, 0, 4, 6, 6, 3, 1, 1, 1), " if args.search is not None else ""
    stmt = f"""
        WITH mapped AS (
            SELECT m.*, ROW_NUMBER() OVER (
                PARTITION BY m.title_slug ORDER BY m.is_primary DESC, m.score DESC, m.domain_id, m.subpattern
            ) AS ordinal
            FROM problem_engineering_map AS m {map_where}
        )
        SELECT p.title_slug, p.frontend_id, p.numeric_id, p.title, p.translated_title,
               p.difficulty, p.category_title, p.source_bucket, p.local_solved,
               p.ac_rate, p.likes, p.md_rel_path, m.domain_id, m.subpattern, m.score, m.is_primary
        FROM problems AS p
        {map_join} mapped AS m ON m.title_slug = p.title_slug AND m.ordinal = 1
        {fts_join}
        {where}
        ORDER BY {search_order} m.score DESC, p.likes DESC, p.numeric_id IS NULL,
                 p.numeric_id, p.frontend_id, p.title_slug
        LIMIT ?
    """
    results = []
    for sql_row in db.execute(stmt, (*mapping_params, *params, args.limit)):
        row = dict(sql_row)
        row["local_solved"] = bool(row["local_solved"])
        row["is_primary"] = None if row["is_primary"] is None else bool(row["is_primary"])
        row["is_post_2023"] = is_new(row)
        results.append(row)
    return results


def stats(db):
    problems = {row["title_slug"]: row for row in db.execute(
        "SELECT title_slug, source_bucket, local_solved, numeric_id FROM problems")}
    overall = global_totals(problems)
    overall["unsolved"] = overall["total"] - overall["local_solved"]
    overall["classified"] = db.execute(
        "SELECT count(DISTINCT title_slug) FROM problem_engineering_map WHERE is_primary=1"
    ).fetchone()[0]
    domains = {domain: {"primary_count": 0, "total": 0, "solved": 0, "unsolved": 0, "post_2023": 0,
                        "post_2023_unsolved": 0} for domain in DOMAINS}
    for domain, primary, total, solved, new, new_unsolved in db.execute("""
        SELECT m.domain_id, SUM(m.is_primary), COUNT(*),
               SUM(CASE WHEN p.local_solved THEN 1 ELSE 0 END),
               SUM(CASE WHEN p.numeric_id > 2750 THEN 1 ELSE 0 END),
               SUM(CASE WHEN p.numeric_id > 2750 AND NOT COALESCE(p.local_solved, 0) THEN 1 ELSE 0 END)
        FROM problem_engineering_map AS m JOIN problems AS p USING (title_slug)
        GROUP BY m.domain_id
        """):
        domains[domain] = {"primary_count": primary, "total": total, "solved": solved,
                           "unsolved": total - solved, "post_2023": new, "post_2023_unsolved": new_unsolved}
    return {"global": overall, "domains": domains}


def text_width(text):
    return sum(0 if unicodedata.combining(char) else
               (2 if unicodedata.east_asian_width(char) in {"F", "W"} else 1) for char in text)


def text_table(headers, rows):
    cells = [[str(cell) for cell in row] for row in [headers, *rows]]
    widths = [max(map(text_width, column)) for column in zip(*cells)]
    return "\n".join([
        "  ".join(text + " " * (width - text_width(text)) for text, width in zip(row, widths)).rstrip()
        for row in cells
    ])


def format_results(result, fmt, is_stats=False):
    if fmt == "json":
        return json.dumps(result, indent=2, ensure_ascii=False)
    table = markdown_table if fmt == "md" else text_table
    if is_stats:
        overall = result["global"]
        title = (f"Total: {overall['total']} | Solved: {overall['local_solved']} | "
                 f"Unsolved: {overall['unsolved']} | Post-2023: {overall['post_2023_total']} | "
                 f"Classified: {overall['classified']}")
        title = f"**{title}**" if fmt == "md" else title
        columns = ("primary_count", "total", "solved", "unsolved", "post_2023", "post_2023_unsolved")
        rows = [(domain, *(item[key] for key in columns)) for domain, item in result["domains"].items()]
        return title + "\n\n" + table(
            ("Domain", "Primary", "All mapped", "Solved", "Unsolved", "Post-2023", "Post-2023 unsolved"), rows)
    if not result:
        return "No matching problems."
    rows = []
    for item in result:
        domain = item["domain_id"] or "—"
        if item["is_primary"] is False:
            domain += " (secondary)"
        title = item["translated_title"] or item["title"] or item["title_slug"]
        values = (item["frontend_id"] or "—", title, item["difficulty"] or "—", status(item),
                  ac_percent(item["ac_rate"]), domain, item["subpattern"] or "—", item["title_slug"])
        rows.append(tuple(md_cell(cell) for cell in values) if fmt == "md" else values)
    return table(("ID", "Title", "Difficulty", "Status", "AC%", "Domain", "Subpattern", "Slug"), rows)


def main(argv=None):
    parser = parser_for_cli()
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test()
    if args.limit < 1:
        parser.error("--limit must be positive")
    if args.stats and any((args.domain, args.subpattern, args.project is not None, args.search is not None,
                           args.similar, args.new_only, args.solved, args.unsolved, args.difficulty)):
        parser.error("--stats cannot be combined with filters")
    try:
        uri = args.db.resolve().as_uri() + "?mode=ro"
        with closing(sqlite3.connect(uri, uri=True)) as db:
            db.row_factory = sqlite3.Row
            result = stats(db) if args.stats else query(db, args)
        print(format_results(result, args.format, args.stats))
    except (sqlite3.Error, ValueError, OSError) as error:
        print(f"query_archive: {error}", file=sys.stderr)
        return 1
    return 0


def self_test():
    from contextlib import redirect_stdout
    from io import StringIO
    from tempfile import TemporaryDirectory
    import unittest

    from build_archive import _fixture_archive, build_archive

    class QueryTests(unittest.TestCase):
        @classmethod
        def setUpClass(cls):
            temporary = TemporaryDirectory()
            cls.addClassCleanup(temporary.cleanup)
            root = Path(temporary.name) / "EngineeringArchive"
            _fixture_archive(root)
            build_archive(root)
            cls.database = root / "data/leetcode.sqlite"

        def run_cli(self, *args, json_output=True):
            buffer = StringIO()
            options = ["--format", "json"] if json_output else []
            with redirect_stdout(buffer):
                self.assertEqual(main(["--db", str(self.database), *options, *args]), 0)
            return json.loads(buffer.getvalue()) if json_output else buffer.getvalue()

        def test_stats_and_output_formats(self):
            data = self.run_cli("--stats")
            self.assertEqual(data["global"]["total"], 14)
            self.assertEqual(data["global"]["local_solved"], 4)
            self.assertEqual(data["global"]["classified"], 14)
            self.assertEqual(set(data["domains"]), set(DOMAINS))
            self.assertEqual(data["domains"]["D03"]["solved"], 1)
            self.assertIn("Total: 14", self.run_cli("--stats", json_output=False))
            self.assertIn("| ID | Title |", self.run_cli("--domain", "D03", "--format", "md", json_output=False))

        def test_domain_new_solved_difficulty_subpattern_and_limit(self):
            result = self.run_cli("--domain", "d01", "--new-only", "--unsolved",
                                  "--difficulty", "medium", "--subpattern",
                                  "swag_semigroup_and_bitwise_window", "--limit", "1")
            self.assertEqual([row["title_slug"] for row in result], ["bitwise-window"])
            self.assertTrue(result[0]["is_post_2023"])
            self.assertTrue(result[0]["is_primary"])
            self.assertFalse(result[0]["local_solved"])
            self.assertEqual(self.run_cli("--domain", "D03", "--solved")[0]["title_slug"], "weighted-ratios")
            self.assertEqual(self.run_cli("--domain", "D01", "--difficulty", "Easy"), [])

        def test_bilingual_search_titles_statements_and_tags(self):
            for phrase, slug in (('"rolling hash"', "duplicate"), ("按位或", "bitwise-window"),
                                 ("版本化键值", "versioned-values"), ("滚动哈希", "duplicate"),
                                 ("order statistics", "fenwick")):
                with self.subTest(phrase=phrase):
                    rows = self.run_cli("--search", phrase)
                    self.assertEqual([row["title_slug"] for row in rows], [slug])

        def test_project_and_similar(self):
            results = self.run_cli("--project", "SWAG", "--new-only")
            self.assertEqual([row["title_slug"] for row in results], ["bitwise-window"])
            self.assertEqual(self.run_cli("--project", "SWAG", "--domain", "D03"), [])
            calibration = self.run_cli("--project", "Calibration")
            self.assertEqual({row["domain_id"] for row in calibration}, {"D03", "D04", "D06"})
            self.assertEqual(self.run_cli("--project", "nonexistent project"), [])
            similar = self.run_cli("--similar", "weighted-ratios", "--solved")
            self.assertEqual([row["title_slug"] for row in similar], ["convex-hull"])
            self.assertEqual(self.run_cli("--similar", "weighted-ratios", "--unsolved"), [])
            cross_domain = self.run_cli("--domain", "D07", "--search", "按位或")
            self.assertEqual(cross_domain[0]["title_slug"], "bitwise-window")
            self.assertFalse(cross_domain[0]["is_primary"])

    suite = unittest.defaultTestLoader.loadTestsFromTestCase(QueryTests)
    return int(not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful())


if __name__ == "__main__":
    sys.exit(main())
