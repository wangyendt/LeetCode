#!/usr/bin/env python3
"""Download and cache LeetCode CN's free public catalog with the Python stdlib.

SQLite is the resume checkpoint. Normal runs fetch only uncached/incomplete
details; --update refreshes catalog statistics on cached rows, and --force
refetches details. --regen-md rebuilds the Markdown from cached HTML offline.
"""

import argparse
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from contextlib import closing
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from html.parser import HTMLParser
import http.client
import json
import os
from pathlib import Path
import random
import re
import sqlite3
import sys
import tempfile
from threading import Event
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlsplit
from urllib.request import Request, urlopen


ARCHIVE_ROOT = Path(__file__).resolve().parents[1]
BASE_URL = "https://leetcode.cn"
CATALOG_URL = BASE_URL + "/api/problems/all/"
GRAPHQL_URL = BASE_URL + "/graphql"
QUESTION_FIELDS = """
    questionId questionFrontendId titleSlug title translatedTitle
    difficulty categoryTitle isPaidOnly content translatedContent stats likes
    hints similarQuestions
    topicTags { slug name translatedName }
    codeSnippets { lang langSlug code }
"""
DIFFICULTIES = {1: "Easy", 2: "Medium", 3: "Hard"}
ALGORITHM_CATEGORIES = frozenset({"", "Algorithms", "LCCI"})
LANGUAGES = {"python3": ("Python3", "python"), "cpp": ("C++", "cpp")}
NUMERIC = re.compile(r"[0-9]+\Z")
SOLVED_ID = re.compile(r"/(\d+)\.")
EXCLUDED_DIRS = {"Tools", "Interview", "EngineeringArchive"}
EXCLUDED_PATH_PARTS = (
    "checkpoint", "[not submitted]",
    "/how many problems solved.py", "/search_contest_result.py",
)

SCHEMA = """
CREATE TABLE IF NOT EXISTS problems (
    title_slug TEXT PRIMARY KEY NOT NULL,
    question_id TEXT, frontend_id TEXT, is_numeric INTEGER, numeric_id INTEGER,
    title TEXT, translated_title TEXT, difficulty TEXT, category_title TEXT,
    source_bucket TEXT, is_paid_only INTEGER, is_post_2023 INTEGER,
    ac_rate REAL, total_accepted INTEGER, total_submission INTEGER, likes INTEGER,
    content_html TEXT, translated_content_html TEXT,
    content_md TEXT, translated_content_md TEXT,
    hints_json TEXT, similar_json TEXT, tags_json TEXT, code_snippets_json TEXT,
    local_solved INTEGER, local_solution_paths_json TEXT, online_status TEXT,
    md_rel_path TEXT, fetched_at TEXT
);
CREATE TABLE IF NOT EXISTS problem_tags (
    title_slug TEXT NOT NULL REFERENCES problems(title_slug) ON DELETE CASCADE,
    tag_slug TEXT NOT NULL, tag_name TEXT, tag_translated_name TEXT,
    PRIMARY KEY (title_slug, tag_slug)
);
CREATE INDEX IF NOT EXISTS idx_problem_tags_slug ON problem_tags(tag_slug);
CREATE TABLE IF NOT EXISTS problem_similar (
    title_slug TEXT NOT NULL REFERENCES problems(title_slug) ON DELETE CASCADE,
    similar_slug TEXT NOT NULL, similar_title TEXT, similar_difficulty TEXT,
    PRIMARY KEY (title_slug, similar_slug)
);
CREATE INDEX IF NOT EXISTS idx_problem_similar_slug ON problem_similar(similar_slug);
CREATE TABLE IF NOT EXISTS problem_engineering_map (
    title_slug TEXT NOT NULL REFERENCES problems(title_slug) ON DELETE CASCADE,
    domain_id TEXT NOT NULL, subpattern TEXT NOT NULL, score REAL,
    matched_signals TEXT, is_primary INTEGER,
    PRIMARY KEY (title_slug, domain_id, subpattern)
);
CREATE INDEX IF NOT EXISTS idx_engineering_domain_primary
    ON problem_engineering_map(domain_id, is_primary);
CREATE INDEX IF NOT EXISTS idx_engineering_title_slug
    ON problem_engineering_map(title_slug);
CREATE VIRTUAL TABLE IF NOT EXISTS problems_fts USING fts5(
    title_slug UNINDEXED, frontend_id, title, translated_title, tags_text,
    domains_text, content_md, translated_content_md
);
"""


class Element:
    def __init__(self, tag, attrs=()):
        self.tag = tag
        self.attrs = dict(attrs)
        self.children = []


class StatementParser(HTMLParser):
    VOID_TAGS = {"area", "base", "br", "col", "embed", "hr", "img", "input",
                 "link", "meta", "param", "source", "track", "wbr"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Element("")
        self.stack = [self.root]

    def handle_starttag(self, tag, attrs):
        # Some statements omit end tags on consecutive list/table items.
        same_level = (
            {"td", "th"} if tag in {"td", "th"} else {tag}
        )
        if self.stack[-1].tag in same_level and tag in {"li", "p", "tr", "td", "th"}:
            self.stack.pop()
        node = Element(tag, attrs)
        self.stack[-1].children.append(node)
        if tag not in self.VOID_TAGS:
            self.stack.append(node)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in self.VOID_TAGS:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        for index in range(len(self.stack) - 1, 0, -1):
            if self.stack[index].tag == tag:
                del self.stack[index:]
                break

    def handle_data(self, data):
        self.stack[-1].children.append(data)


BLOCK_TAGS = {
    "article", "blockquote", "div", "h1", "h2", "h3", "h4", "h5", "h6",
    "hr", "ol", "p", "pre", "section", "table", "ul",
}
HIDDEN_TAGS = {"script", "style"}


def plain_text(node):
    if isinstance(node, str):
        return node
    if node.tag == "br":
        return "\n"
    if node.tag in HIDDEN_TAGS:
        return ""
    return "".join(plain_text(child) for child in node.children)


def backticks(text, minimum=1):
    return "`" * max(minimum, 1 + max((len(run) for run in re.findall(r"`+", text)), default=0))


def fenced_code(code, language=""):
    fence = backticks(code, minimum=3)
    if not code.endswith("\n"):
        code += "\n"
    return f"{fence}{language}\n{code}{fence}"


def escape_md(text):
    return re.sub(r"([\\`*\[\]_])", r"\\\1", text)


def link_target(url):
    url = (url or "").strip()
    try:
        if urlsplit(url).scheme.lower() not in {"", "http", "https", "mailto"}:
            return ""
    except ValueError:
        return ""
    if url.startswith("//"):
        url = "https:" + url
    elif url.startswith("/"):
        url = BASE_URL + url
    return quote(url, safe="/:?#[]@!$&'+,;=%~")


def render_inline(node):
    if isinstance(node, str):
        # Escape angle brackets only when they might start markup or an autolink.
        text = re.sub(r"\s+", " ", node)
        text = re.sub(r"<(?=[A-Za-z/!?])", "&lt;", text)
        return escape_md(text)
    tag = node.tag
    if tag in HIDDEN_TAGS:
        return ""
    if tag == "br":
        return "  \n"
    if tag == "code":
        code = plain_text(node).replace("\n", " ")
        if not code.strip():
            return code
        fence = backticks(code)
        pad = " " if code.startswith(("`", " ")) or code.endswith(("`", " ")) else ""
        return f"{fence}{pad}{code}{pad}{fence}"
    if tag == "img":
        alt = escape_md(node.attrs.get("alt") or "")
        src = link_target(node.attrs.get("src"))
        return f"![{alt}]({src})" if src else alt
    body = "".join(render_inline(child) for child in node.children)
    if tag == "a":
        href = link_target(node.attrs.get("href"))
        return f"[{body.strip() or href}]({href})" if href else body
    if tag in {"sup", "sub"}:
        return f"<{tag}>{body}</{tag}>"
    marker = {"b": "**", "strong": "**", "i": "*", "em": "*",
              "s": "~~", "del": "~~"}.get(tag)
    if marker and body.strip():
        return (body[:len(body) - len(body.lstrip())] + marker + body.strip()
                + marker + body[len(body.rstrip()):])
    return body


def render_flow(children):
    blocks, inline = [], []

    def flush():
        if inline:
            text = "".join(inline).strip()
            if text:
                blocks.append(text)
            inline.clear()

    for child in children:
        if isinstance(child, Element) and child.tag in BLOCK_TAGS:
            flush()
            text = render_block(child)
            if text:
                blocks.append(text)
        else:
            inline.append(render_inline(child))
    flush()
    return "\n\n".join(blocks)


def table_markdown(node):
    rows = []

    def collect(parent):
        for child in parent.children:
            if not isinstance(child, Element):
                continue
            if child.tag in {"thead", "tbody", "tfoot"}:
                collect(child)
            elif child.tag == "tr":
                cells = [cell for cell in child.children
                         if isinstance(cell, Element) and cell.tag in {"th", "td"}]
                if cells:
                    values = ["<br>".join(line.rstrip() for line in
                                          render_flow(cell.children).splitlines()).replace("|", "\\|")
                              for cell in cells]
                    rows.append((values, any(cell.tag == "th" for cell in cells)))

    collect(node)
    if not rows:
        return ""
    width = max(len(values) for values, _ in rows)
    header = rows.pop(0)[0] if rows[0][1] else []

    def line(values):
        return "| " + " | ".join(values + [""] * (width - len(values))) + " |"

    return "\n".join([line(header), line(["---"] * width)]
                     + [line(values) for values, _ in rows])


def render_block(node):
    tag = node.tag
    if tag == "pre":
        code = plain_text(node).replace("\r\n", "\n").replace("\r", "\n")
        if code.startswith("\n"):
            code = code[1:]
        language = ""
        for element in [node] + [child for child in node.children
                                   if isinstance(child, Element) and child.tag == "code"]:
            match = re.search(r"(?:^|\s)language-([\w+-]+)", element.attrs.get("class") or "")
            if match:
                language = match[1]
                break
        return fenced_code(code, language)
    if tag in {"ul", "ol"}:
        try:
            number = int(node.attrs.get("start") or 1)
        except ValueError:
            number = 1
        items = []
        for child in node.children:
            if isinstance(child, Element) and child.tag == "li":
                marker = f"{number}. " if tag == "ol" else "- "
                number += 1
                lines = render_flow(child.children).split("\n")
                items.append(marker + lines[0] + "".join(
                    "\n" + (" " * len(marker) + line if line else "") for line in lines[1:]))
        return "\n".join(items)
    if tag == "table":
        return table_markdown(node)
    if tag == "hr":
        return "---"
    body = render_flow(node.children)
    if tag == "blockquote":
        return "\n".join("> " + line if line else ">" for line in body.splitlines())
    if tag in {"h1", "h2", "h3", "h4", "h5", "h6"} and body:
        return "#" * int(tag[1]) + " " + body
    return body


def html_to_markdown(html):
    parser = StatementParser()
    parser.feed(html or "")
    parser.close()
    return render_flow(parser.root.children)


def scan_local_solutions(root):
    """Mirror the original script's path substring rules; return repo-relative paths."""
    solved = {}
    for directory, dirs, files in os.walk(root):
        dirs[:] = [name for name in dirs if name not in EXCLUDED_DIRS
                   and not any(part in "/" + name for part in EXCLUDED_PATH_PARTS)]
        for name in files:
            file = Path(directory, name)
            rel = file.relative_to(root).as_posix()
            path = "/" + rel
            if (not any(ext in path for ext in (".py", ".ipynb"))
                    or any(part in path for part in EXCLUDED_PATH_PARTS)
                    or not file.is_file()):
                continue
            match = SOLVED_ID.search(path)
            if match:
                solved.setdefault(int(match[1]), []).append(rel)
    return {problem_id: sorted(paths) for problem_id, paths in solved.items()}


def safe_component(text, separator="_"):
    """Keep letters/digits (including CJK), underscores and hyphens only."""
    value = "".join(c if c.isalnum() or c in "_-" else separator for c in text)
    return re.sub(re.escape(separator) + r"+", separator, value).strip("_-") or "unknown"


def bucket_path(frontend_id, slug, category):
    slug = safe_component(slug, "-")
    if category not in ALGORITHM_CATEGORIES:
        bucket = "non_algorithms"
        group = safe_component(category.lower(), "-")
        prefix = safe_component(frontend_id)
    elif NUMERIC.fullmatch(frontend_id):
        bucket = "algorithms"
        number = int(frontend_id)
        start = number // 500 * 500
        group = f"{max(1, start):04d}-{start + 499:04d}"
        prefix = f"{number:04d}"
    else:
        bucket = "cn_special"
        match = re.match(r"(LCP|LCR|LCS)(?=\s|\d|[-_.]|$)", frontend_id, re.IGNORECASE)
        group = match[1].upper() if match else (
            "interview" if frontend_id.startswith("面试题") else "other")
        prefix = safe_component(frontend_id)
    return bucket, f"{bucket}/{group}/{prefix}_{slug}.md"


class FetchError(Exception):
    """A request or response failure safe to report without logging credentials."""


def retry_delay(header, attempt):
    server_delay = 0
    if header:
        try:
            server_delay = int(header)
        except ValueError:
            try:
                server_delay = (
                    parsedate_to_datetime(header) - datetime.now(timezone.utc)
                ).total_seconds()
            except (ValueError, TypeError, OverflowError):
                pass
    return max(server_delay, 0.5 * 2 ** attempt)


class LeetCodeClient:
    def __init__(self, cookie=None, attempts=4, timeout=20):
        self.cookie = cookie
        self.attempts = attempts
        self.timeout = timeout
        self.stop = Event()

    def request(self, url, payload=None):
        headers = {
            "Accept": "application/json",
            "User-Agent": "LeetCodeEngineeringArchive/1.0 (Python urllib)",
            "Referer": BASE_URL + "/problemset/",
        }
        body = None
        if payload is not None:
            headers.update({"Content-Type": "application/json", "Origin": BASE_URL})
            body = json.dumps(payload).encode("utf-8")
        request = Request(url, data=body, headers=headers)
        if self.cookie:
            request.add_unredirected_header("Cookie", self.cookie)
        for attempt in range(self.attempts):
            if self.stop.wait(random.uniform(0.1, 0.25)):
                raise FetchError("interrupted")
            retry_after = None
            try:
                with urlopen(request, timeout=self.timeout) as response:
                    data = json.load(response)
                if not isinstance(data, dict):
                    raise FetchError("expected a JSON object")
                return data
            except HTTPError as error:
                reason = f"HTTP {error.code}"
                retry_after = error.headers.get("Retry-After") if error.headers else None
                error.close()
                if error.code != 429 and not 500 <= error.code < 600:
                    raise FetchError(reason) from None
            except (URLError, OSError, http.client.HTTPException):
                reason = "network error or timeout"
            except ValueError:
                raise FetchError("invalid JSON response") from None
            if attempt + 1 < self.attempts and self.stop.wait(retry_delay(retry_after, attempt)):
                raise FetchError("interrupted")
        raise FetchError(f"{reason} after {self.attempts} attempts")

    def catalog(self):
        pairs = self.request(CATALOG_URL).get("stat_status_pairs")
        if not isinstance(pairs, list):
            raise FetchError("catalog response is missing stat_status_pairs")
        catalog = {}
        for entry in pairs:
            if not isinstance(entry, dict) or entry.get("paid_only") is not False:
                continue
            stat = entry.get("stat")
            slug = stat.get("question__title_slug") if isinstance(stat, dict) else None
            if isinstance(slug, str) and slug:
                catalog[slug] = entry
        return catalog

    def questions(self, slugs):
        selections = "\n".join(
            f"q{i}: question(titleSlug: {json.dumps(slug)}) {{ {QUESTION_FIELDS} }}"
            for i, slug in enumerate(slugs)
        )
        response = self.request(GRAPHQL_URL, {"query": f"query ArchiveQuestions {{\n{selections}\n}}"})
        data = response.get("data")
        if not isinstance(data, dict):
            raise FetchError("GraphQL returned no question data")
        found = {}
        for i, slug in enumerate(slugs):
            question = data.get(f"q{i}")
            if isinstance(question, dict) and question.get("titleSlug") == slug:
                found[slug] = question
        return found

    def fetch_batch(self, slugs):
        found, failures = {}, {}
        try:
            found = self.questions(slugs)
        except FetchError as error:
            batch_error = str(error)
        else:
            batch_error = "missing or invalid GraphQL question"
        if len(slugs) == 1 and not found:
            return found, {slugs[0]: batch_error}
        for slug in slugs:
            if slug in found and (found[slug].get("isPaidOnly") or has_statement(found[slug])):
                continue
            if len(slugs) == 1:
                break
            try:
                question = self.questions([slug]).get(slug)
            except FetchError as error:
                if slug not in found:
                    failures[slug] = str(error)
            else:
                if question:
                    found[slug] = question
                elif slug not in found:
                    failures[slug] = "missing or invalid GraphQL question"
        return found, failures


def has_statement(question):
    return any(isinstance(text, str) and text.strip()
               for text in (question.get("content"), question.get("translatedContent")))


def load_cookie(path):
    if path is None:
        return None
    cookie = path.read_text(encoding="utf-8").strip()
    if cookie.lower().startswith("cookie:"):
        cookie = cookie[len("cookie:"):].strip()
    if not cookie or any(not 32 <= ord(char) <= 126 for char in cookie):
        raise ValueError("--cookie-file must contain a single printable Cookie header")
    return cookie


def dump_json(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def json_field(value, default):
    if isinstance(value, str):
        try:
            value = json.loads(value)
        except ValueError:
            return default
    return value if isinstance(value, type(default)) else default


def as_int(value):
    if value is None:
        return None
    try:
        return int(str(value).replace(",", "").strip())
    except ValueError:
        return None


def as_percent(value):
    if value is None:
        return None
    try:
        percent = float(str(value).strip().removesuffix("%"))
    except ValueError:
        return None
    return percent if 0 <= percent <= 100 else None


def catalog_counts(entry):
    stat = entry["stat"]
    return as_int(stat.get("total_acs")), as_int(stat.get("total_submitted"))


def percentage(accepted, submitted):
    return 100 * accepted / submitted if accepted is not None and submitted else None


def catalog_difficulty(entry):
    difficulty = entry.get("difficulty")
    return DIFFICULTIES.get(difficulty.get("level")) if isinstance(difficulty, dict) else None


def text_attr(mapping, key):
    value = mapping.get(key)
    return "" if value is None else str(value)


def local_fields(numeric_id, solved):
    paths = solved.get(numeric_id, [])
    return int(bool(paths)), dump_json(paths)


def problem_record(slug, question, entry, solved, authenticated=False, previous_status=None):
    stat = entry["stat"]
    frontend_id = (text_attr(question, "questionFrontendId")
                   or text_attr(stat, "frontend_question_id")).strip()
    numeric_id = int(frontend_id) if NUMERIC.fullmatch(frontend_id) else None
    category = text_attr(question, "categoryTitle").strip()
    bucket, md_rel_path = bucket_path(frontend_id, slug, category)
    counts = json_field(question.get("stats"), {})
    accepted, submitted = catalog_counts(entry)
    detail_accepted = as_int(counts.get("totalAcceptedRaw", counts.get("totalAccepted")))
    detail_submitted = as_int(counts.get("totalSubmissionRaw", counts.get("totalSubmission")))
    if detail_accepted is not None:
        accepted = detail_accepted
    if detail_submitted is not None:
        submitted = detail_submitted
    ac_rate = as_percent(counts.get("acRate"))
    if ac_rate is None:
        ac_rate = percentage(accepted, submitted)
    content = text_attr(question, "content")
    translated_content = text_attr(question, "translatedContent")
    hints = [hint for hint in json_field(question.get("hints"), []) if isinstance(hint, str)]
    similar = [item for item in json_field(question.get("similarQuestions"), [])
               if isinstance(item, dict) and item.get("titleSlug")]
    tags = [tag for tag in json_field(question.get("topicTags"), [])
            if isinstance(tag, dict) and tag.get("slug")]
    snippets = [item for item in json_field(question.get("codeSnippets"), [])
                if isinstance(item, dict) and item.get("langSlug") in LANGUAGES
                and isinstance(item.get("code"), str)]
    local_solved, paths_json = local_fields(numeric_id, solved)
    return {
        "title_slug": slug,
        "question_id": text_attr(question, "questionId") or text_attr(stat, "question_id"),
        "frontend_id": frontend_id,
        "is_numeric": int(numeric_id is not None),
        "numeric_id": numeric_id,
        "title": text_attr(question, "title") or text_attr(stat, "question__title") or slug,
        "translated_title": text_attr(question, "translatedTitle"),
        "difficulty": question.get("difficulty") or catalog_difficulty(entry),
        "category_title": category,
        "source_bucket": bucket,
        "is_paid_only": 0,
        "is_post_2023": int(numeric_id is not None and numeric_id > 2750),
        "ac_rate": ac_rate,
        "total_accepted": accepted,
        "total_submission": submitted,
        "likes": as_int(question.get("likes")),
        "content_html": content,
        "translated_content_html": translated_content,
        "content_md": html_to_markdown(content),
        "translated_content_md": html_to_markdown(translated_content),
        "hints_json": dump_json(hints),
        "similar_json": dump_json(similar),
        "tags_json": dump_json(tags),
        "code_snippets_json": dump_json(snippets),
        "local_solved": local_solved,
        "local_solution_paths_json": paths_json,
        "online_status": entry.get("status") if authenticated else previous_status,
        "md_rel_path": md_rel_path,
        "fetched_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    }


def write_problem(db, row):
    columns = ", ".join(row)
    values = ", ".join(":" + key for key in row)
    updates = ", ".join(f"{key} = excluded.{key}" for key in row if key != "title_slug")
    db.execute(f"INSERT INTO problems ({columns}) VALUES ({values}) "
               f"ON CONFLICT(title_slug) DO UPDATE SET {updates}", row)
    slug = row["title_slug"]
    db.execute("DELETE FROM problem_tags WHERE title_slug = ?", (slug,))
    db.executemany("INSERT OR REPLACE INTO problem_tags VALUES (?, ?, ?, ?)", (
        (slug, tag["slug"], tag.get("name"), tag.get("translatedName"))
        for tag in json.loads(row["tags_json"])
    ))
    db.execute("DELETE FROM problem_similar WHERE title_slug = ?", (slug,))
    db.executemany("INSERT OR REPLACE INTO problem_similar VALUES (?, ?, ?, ?)", (
        (slug, item["titleSlug"], item.get("title") or item.get("translatedTitle"),
         item.get("difficulty")) for item in json.loads(row["similar_json"])
    ))


def refresh_cached_metadata(db, solved, catalog=None, update=False, authenticated=False):
    rows = db.execute("""SELECT title_slug, numeric_id, local_solved, local_solution_paths_json,
                         ac_rate, total_accepted, total_submission, online_status FROM problems""")
    with db:
        for row in rows:
            slug = row["title_slug"]
            local_solved, paths = local_fields(row["numeric_id"], solved)
            fields = {"local_solved": local_solved, "local_solution_paths_json": paths}
            if catalog is not None and slug in catalog:
                entry = catalog[slug]
                if update:
                    accepted, submitted = catalog_counts(entry)
                    if accepted is not None:
                        fields["total_accepted"] = accepted
                    if submitted is not None:
                        fields["total_submission"] = submitted
                    rate = percentage(fields.get("total_accepted", row["total_accepted"]),
                                      fields.get("total_submission", row["total_submission"]))
                    if rate is not None:
                        fields["ac_rate"] = rate
                if authenticated:
                    fields["online_status"] = entry.get("status")
            changed = {key: value for key, value in fields.items() if row[key] != value}
            if changed:
                assignments = ", ".join(key + " = ?" for key in changed)
                db.execute(f"UPDATE problems SET {assignments} WHERE title_slug = ?",
                           (*changed.values(), slug))


def render_problem(row):
    slug = row["title_slug"]
    quoted_slug = quote(slug, safe="")
    frontmatter = {
        "id": row["frontend_id"],
        "slug": slug,
        "difficulty": row["difficulty"],
        "category": row["category_title"],
        "tags": [tag["slug"] for tag in json.loads(row["tags_json"])],
        "ac_rate": row["ac_rate"],
        "likes": row["likes"],
        "local_solved": bool(row["local_solved"]),
        "leetcode_cn_url": f"{BASE_URL}/problems/{quoted_slug}/",
        "leetcode_com_url": f"https://leetcode.com/problems/{quoted_slug}/",
    }
    title_parts = dict.fromkeys(filter(None, (row["translated_title"], row["title"])))
    title = " / ".join(escape_md(part) for part in title_parts)
    hints = [html_to_markdown(hint) for hint in json.loads(row["hints_json"])]
    hint_lines = []
    for hint in filter(None, hints):
        first, *rest = hint.splitlines()
        hint_lines.append("- " + first + "".join("\n  " + line if line else "\n" for line in rest))
    similar_lines = []
    for item in json.loads(row["similar_json"]):
        item_slug = item["titleSlug"]
        label = item.get("translatedTitle") or item.get("title") or item_slug
        difficulty = item.get("difficulty")
        suffix = " (" + escape_md(difficulty) + ")" if difficulty else ""
        similar_lines.append(f"- [{escape_md(label)}]({BASE_URL}/problems/"
                             f"{quote(item_slug, safe='')}/){suffix}")
    snippets = {item["langSlug"]: item["code"] for item in json.loads(row["code_snippets_json"])}
    sections = [
        "---\n" + "\n".join(f"{key}: {dump_json(value)}" for key, value in frontmatter.items())
        + "\n---",
        f"# {escape_md(row['frontend_id'])}. {title}",
        "## 中文题目\n\n" + (row["translated_content_md"] or "_暂无中文题面。_"),
        "## English Statement\n\n" + (row["content_md"] or "_No English statement available._"),
        "## Hints\n\n" + ("\n".join(hint_lines) or "_No hints available._"),
        "## Similar Questions\n\n" + ("\n".join(similar_lines) or "_No similar questions listed._"),
    ]
    for lang, (label, fence) in LANGUAGES.items():
        code = snippets.get(lang)
        sections.append(f"## {label} Starter Code\n\n"
                        + (fenced_code(code, fence) if code else "_No starter code available._"))
    return "\n\n".join(sections) + "\n"


def write_if_changed(path, content):
    data = content.encode("utf-8")
    try:
        if path.read_bytes() == data:
            return
    except FileNotFoundError:
        pass
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(dir=path.parent, prefix=".fetch-", delete=False) as out:
            temporary = Path(out.name)
            out.write(data)
        temporary.replace(path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


INDEX_SQL = """
    SELECT title_slug, question_id, frontend_id, is_numeric, numeric_id, title,
           translated_title, difficulty, category_title, source_bucket, is_paid_only,
           is_post_2023, ac_rate, total_accepted, total_submission, likes, tags_json,
           local_solved, local_solution_paths_json, online_status, md_rel_path, fetched_at
    FROM problems ORDER BY is_numeric DESC, numeric_id, frontend_id, title_slug
"""


class Archive:
    def __init__(self, root, db):
        self.root = root
        self.db = db
        self.data = root / "data"
        self.problems = (root / "problems").resolve()

    def write_markdown(self, row):
        relative = Path(row["md_rel_path"])
        path = self.problems / relative
        if relative.is_absolute() or not path.resolve().is_relative_to(self.problems):
            raise ValueError(f"Invalid cached Markdown path: {relative}")
        write_if_changed(path, render_problem(row))

    def sync_markdown(self):
        rows = self.db.execute("SELECT * FROM problems ORDER BY title_slug")
        for row in rows:
            self.write_markdown(row)

    def regenerate_markdown(self):
        with self.db:
            for row in self.db.execute(
                "SELECT title_slug, content_html, translated_content_html, "
                "content_md, translated_content_md FROM problems"
            ):
                english = html_to_markdown(row["content_html"])
                chinese = html_to_markdown(row["translated_content_html"])
                if (row["content_md"], row["translated_content_md"]) != (english, chinese):
                    self.db.execute(
                        "UPDATE problems SET content_md = ?, translated_content_md = ? "
                        "WHERE title_slug = ?", (english, chinese, row["title_slug"])
                    )
        self.sync_markdown()

    def write_index(self):
        lines = []
        for row in self.db.execute(INDEX_SQL):
            entry = dict(row)
            for field in ("tags", "local_solution_paths"):
                entry[field] = json.loads(entry.pop(field + "_json"))
            for field in ("is_numeric", "is_paid_only", "is_post_2023", "local_solved"):
                entry[field] = bool(entry[field])
            lines.append(dump_json(entry) + "\n")
        write_if_changed(self.data / "problems_index.jsonl", "".join(lines))

    def write_state(self, state):
        write_if_changed(self.data / "fetch_state.json",
                         json.dumps(state, ensure_ascii=False, indent=2, sort_keys=True) + "\n")

    def read_state(self):
        try:
            return json_field((self.data / "fetch_state.json").read_text(encoding="utf-8"), {})
        except FileNotFoundError:
            return {}

    def cache_status(self):
        rows = self.db.execute("""SELECT title_slug, online_status,
            COALESCE(trim(content_html, char(9,10,13,32)), '') <> ''
            OR COALESCE(trim(translated_content_html, char(9,10,13,32)), '') <> '' AS complete
            FROM problems""")
        return {row["title_slug"]: (bool(row["complete"]), row["online_status"]) for row in rows}


def open_database(root):
    data = root / "data"
    data.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(data / "leetcode.sqlite")
    try:
        db.row_factory = sqlite3.Row
        db.execute("PRAGMA foreign_keys = ON")
        db.executescript(SCHEMA)
    except BaseException:
        db.close()
        raise
    return db


def batches(client, slugs, size, workers):
    """Yield completed batches with at most 'workers' requests in flight."""
    executor = ThreadPoolExecutor(max_workers=workers)
    chunks = iter(slugs[offset:offset + size] for offset in range(0, len(slugs), size))
    pending = set()

    def enqueue():
        chunk = next(chunks, None)
        if chunk:
            pending.add(executor.submit(client.fetch_batch, chunk))

    try:
        for _ in range(min(workers, (len(slugs) + size - 1) // size)):
            enqueue()
        while pending:
            done, pending = wait(pending, return_when=FIRST_COMPLETED)
            for future in done:
                yield future.result()
                enqueue()
    finally:
        client.stop.set()
        executor.shutdown(wait=False, cancel_futures=True)


def execute(args, root=ARCHIVE_ROOT, client=None):
    cookie = load_cookie(args.cookie_file)
    solved = scan_local_solutions(root.parent)
    with closing(open_database(root)) as db:
        archive = Archive(root, db)
        state = archive.read_state()
        if args.regen_md:
            refresh_cached_metadata(db, solved)
            archive.regenerate_markdown()
            archive.write_index()
            print(f"Regenerated Markdown for {db.execute('SELECT count(*) FROM problems').fetchone()[0]} cached problems.")
            return 0

        # Repair outputs from a previous interruption before depending on the network.
        refresh_cached_metadata(db, solved)
        archive.sync_markdown()
        archive.write_index()
        client = client or LeetCodeClient(cookie=cookie)
        try:
            catalog = client.catalog()
        except FetchError as error:
            state["catalog_error"] = str(error)
            archive.write_state(state)
            raise

        if args.update or cookie:
            refresh_cached_metadata(db, solved, catalog, args.update, bool(cookie))
            archive.sync_markdown()

        cache = archive.cache_status()
        pending = [slug for slug in catalog if args.force or not cache.get(slug, (False,))[0]]
        if args.limit is not None:
            pending = pending[:args.limit]
        known_failures = {slug: reason for slug, reason in json_field(state.get("failed_slugs"), {}).items()
                          if slug in catalog}
        fetched = 0
        run_failures = {}
        next_progress = 100

        def checkpoint():
            archive.write_state({
                "free_catalog_count": len(catalog),
                "cached_count": len(cache),
                "remaining_count": sum(not cache.get(slug, (False,))[0] for slug in catalog),
                "failed_slugs": known_failures,
                "missing_content_slugs": sorted(slug for slug, (complete, _) in cache.items()
                                                if not complete),
            })

        checkpoint()
        print(f"Catalog: {len(catalog)} free, {len(cache)} cached, {len(pending)} scheduled.", flush=True)
        try:
            with closing(batches(client, pending, args.batch_size, args.workers)) as results:
                for questions, failures in results:
                    records = []
                    for slug, question in questions.items():
                        complete, previous_status = cache.get(slug, (False, None))
                        if question.get("isPaidOnly"):
                            failures[slug] = "catalog/detail disagreement: question is paid-only"
                            continue
                        if complete and not has_statement(question):
                            failures[slug] = "empty statements on refresh; kept cached content"
                            continue
                        records.append(problem_record(slug, question, catalog[slug], solved,
                                                      bool(cookie), previous_status))
                    with db:
                        for row in records:
                            write_problem(db, row)
                    for row in records:
                        slug = row["title_slug"]
                        cache[slug] = (bool(row["content_html"].strip()
                                            or row["translated_content_html"].strip()),
                                       row["online_status"])
                        known_failures.pop(slug, None)
                    known_failures.update(failures)
                    run_failures.update(failures)
                    checkpoint()
                    for row in records:
                        archive.write_markdown(row)
                    fetched += len(records)
                    while fetched >= next_progress:
                        print(f"Fetched {next_progress}/{len(pending)} problems.", flush=True)
                        next_progress += 100
        finally:
            archive.write_index()

        missing = sum(not complete for complete, _ in cache.values())
        print(f"Saved {fetched} problems; {len(run_failures)} fetch failures, "
              f"{missing} cached without statements. See data/fetch_state.json.")
        return int(bool(run_failures))


def positive_int(value):
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError("must be a positive integer")
    return number


def make_parser():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--batch-size", type=positive_int, default=8,
                        help="GraphQL aliases per request (default: 8)")
    parser.add_argument("--workers", type=positive_int, default=3,
                        help="concurrent batch workers (default: 3)")
    parser.add_argument("--limit", type=positive_int, help="maximum detail fetches to schedule")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--update", action="store_true",
                      help="refresh cached acceptance statistics from the current catalog")
    mode.add_argument("--regen-md", action="store_true",
                      help="offline: reconvert cached HTML and regenerate Markdown")
    parser.add_argument("--force", action="store_true", help="refetch details for cached slugs too")
    parser.add_argument("--cookie-file", type=Path,
                        help="optional file with a single Cookie header; save catalog solve status")
    parser.add_argument("--self-test", action="store_true", help="run offline unit and mock tests")
    return parser


def main(argv=None):
    parser = make_parser()
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test()
    if args.regen_md and any((args.force, args.limit, args.cookie_file)):
        parser.error("--regen-md does not accept --force, --limit or --cookie-file")
    try:
        return execute(args)
    except KeyboardInterrupt:
        print("\nInterrupted; committed batches will be reused on the next run.", file=sys.stderr)
        return 130
    except (FetchError, ValueError, OSError, sqlite3.Error) as error:
        print(f"fetch_leetcode: {error}", file=sys.stderr)
        return 1


def self_test():
    from contextlib import redirect_stdout
    from io import BytesIO, StringIO
    import unittest
    from unittest.mock import Mock, patch

    def entry(slug, frontend_id, paid=False):
        return {
            "paid_only": paid, "status": "ac", "difficulty": {"level": 1},
            "stat": {"question__title_slug": slug, "frontend_question_id": frontend_id,
                     "total_acs": 4, "total_submitted": 10},
        }

    def question(slug, frontend_id, category="Algorithms"):
        return {
            "titleSlug": slug, "questionId": "9010", "questionFrontendId": frontend_id,
            "title": "Sample English", "translatedTitle": "中文示例", "difficulty": "Easy",
            "categoryTitle": category, "isPaidOnly": False,
            "content": "<p>Write a solution.</p>", "translatedContent": "<p>请提交答案。</p>",
            "stats": '{"totalAcceptedRaw": 12, "totalSubmissionRaw": 15, "acRate":"80%"}',
            "likes": 5, "hints": ["Use a <code>set</code>."],
            "topicTags": [{"slug": "array", "name": "Array", "translatedName": "数组"}],
            "similarQuestions": '[{"titleSlug":"similar","title":"Similar","difficulty":"Easy"}]',
            "codeSnippets": [{"langSlug": lang, "code": "sample"} for lang in ("python3", "cpp", "java")],
        }

    class FetchTests(unittest.TestCase):
        def setUp(self):
            self.temp = tempfile.TemporaryDirectory()
            self.addCleanup(self.temp.cleanup)
            self.root = Path(self.temp.name) / "EngineeringArchive"
            self.parser = make_parser()

        def test_html_to_markdown(self):
            html = (
                "<p>A &amp; B &lt; C&nbsp;中文 <strong>bold</strong> <em>italic</em> "
                "<code>a_b</code> x<sup>2</sup> H<sub>2</sub>O<br>next</p>"
                '<p><a href="/problems/sample/">problem</a> '
                '<img alt="diagram" src="//example.com/p(1).png" /></p>'
                "<ol start='2'><li>one<ul><li>nested</li></ul></li><li>two</li></ol>"
                '<pre><code class="language-python">\nif a &lt; b:\n    print(&quot;x&quot;)\n</code></pre>'
                "<table><thead><tr><th>A</th><th>B</th></tr></thead>"
                "<tbody><tr><td>x|y</td><td>z<br>w</td></tr></tbody></table>"
            )
            md = html_to_markdown(html)
            for fragment in (
                "A & B < C 中文 **bold** *italic* `a_b` x<sup>2</sup> H<sub>2</sub>O  \nnext",
                "[problem](https://leetcode.cn/problems/sample/)",
                "![diagram](https://example.com/p%281%29.png)",
                "2. one\n\n   - nested\n3. two",
                '```python\nif a < b:\n    print("x")\n```',
                "| A | B |\n| --- | --- |\n| x\\|y | z<br>w |",
            ):
                self.assertIn(fragment, md)
            self.assertEqual(html_to_markdown("<ul><li>A<li>B</ul>"), "- A\n- B")
            self.assertEqual(html_to_markdown("<pre>\n  ```\n</pre>"), "````\n  ```\n````")

        def test_schema(self):
            with closing(open_database(self.root)) as db:
                tables = {row[0] for row in db.execute(
                    "SELECT name FROM sqlite_master WHERE type = 'table'")}
                self.assertTrue({"problems", "problem_tags", "problem_similar",
                                 "problem_engineering_map", "problems_fts"} <= tables)
                columns = {row[1] for row in db.execute("PRAGMA table_info(problems)")}
                self.assertEqual(columns, set(problem_record("sample", question("sample", "1"),
                                                             entry("sample", "1"), {})))
                indexes = {tuple(row[2] for row in db.execute(f"PRAGMA index_info({name})"))
                           for name, in db.execute("SELECT name FROM sqlite_master WHERE type='index' "
                                                   "AND name LIKE 'idx_%'")}
                self.assertTrue({("tag_slug",), ("similar_slug",), ("domain_id", "is_primary"),
                                 ("title_slug",)} <= indexes)
                db.execute("INSERT INTO problems_fts (title_slug, content_md) VALUES ('a', 'window')")
                self.assertEqual(db.execute("SELECT title_slug FROM problems_fts "
                                            "WHERE problems_fts MATCH 'window'").fetchone()[0], "a")
            with closing(open_database(self.root)) as db:
                self.assertEqual(db.execute("PRAGMA integrity_check").fetchone()[0], "ok")

        def test_bucketing_and_sanitization(self):
            for frontend_id, category, path in (
                ("1", "Algorithms", "algorithms/0001-0499/0001_sample.md"),
                ("499", "Algorithms", "algorithms/0001-0499/0499_sample.md"),
                ("500", "", "algorithms/0500-0999/0500_sample.md"),
                ("4137", "Algorithms", "algorithms/4000-4499/4137_sample.md"),
                ("LCP 01", "Algorithms", "cn_special/LCP/LCP_01_sample.md"),
                ("LCR 042/.", "", "cn_special/LCR/LCR_042_sample.md"),
                ("LCS 03", "", "cn_special/LCS/LCS_03_sample.md"),
                ("面试题 01.01", "", "cn_special/interview/面试题_01_01_sample.md"),
                ("面试题 01.01", "LCCI", "cn_special/interview/面试题_01_01_sample.md"),
                ("ABC 01", "", "cn_special/other/ABC_01_sample.md"),
                ("175", "Database", "non_algorithms/database/175_sample.md"),
                ("LCR 04", "JavaScript", "non_algorithms/javascript/LCR_04_sample.md"),
                ("8", "pandas", "non_algorithms/pandas/8_sample.md"),
                ("1114", "Concurrency", "non_algorithms/concurrency/1114_sample.md"),
                ("195", "Shell", "non_algorithms/shell/195_sample.md"),
            ):
                with self.subTest(frontend_id=frontend_id, category=category):
                    self.assertEqual(bucket_path(frontend_id, "../sample", category),
                                     (path.split("/")[0], path))

        def test_local_scanner(self):
            actual = scan_local_solutions(ARCHIVE_ROOT.parent)
            self.assertEqual(len(actual), 1563)
            self.assertIn(1, actual)
            root = self.root.parent
            for rel in (
                "Easy/1. One/a.py", "Contests/week 2/1. One/a.ipynb", "Easy/2. Two/a.py.bak",
                "Easy/9. Empty/readme.md", "Hard/10. Not Submitted [not submitted]/a.py",
                "Tools/11. Tool/a.py", "Interview/12. Special/a.ipynb",
                "EngineeringArchive/13. Archive/a.py", "Contests/checkpoint/14. Check/a.py",
                "Easy/15. Report/how many problems solved.py", "16. Script/search_contest_result.py",
                "Easy/no numeric/a.py",
            ):
                path = root / rel
                path.parent.mkdir(parents=True, exist_ok=True)
                path.touch()
            self.assertEqual(scan_local_solutions(root), {
                1: ["Contests/week 2/1. One/a.ipynb", "Easy/1. One/a.py"],
                2: ["Easy/2. Two/a.py.bak"],
            })

        def test_retry_and_cookie(self):
            client = LeetCodeClient(cookie="session=mock", attempts=4)
            client.stop = Mock()
            client.stop.wait.return_value = False
            requests = []

            def http(request, timeout):
                requests.append(request)
                if len(requests) == 1:
                    raise HTTPError(request.full_url, 429, "", {"Retry-After": "2"}, BytesIO())
                if len(requests) == 2:
                    raise HTTPError(request.full_url, 503, "", {}, BytesIO())
                if len(requests) == 3:
                    raise URLError("offline")
                return BytesIO(b'{"stat_status_pairs": []}')

            with patch(__name__ + ".urlopen", side_effect=http):
                self.assertEqual(client.catalog(), {})
            delays = [call.args[0] for call in client.stop.wait.call_args_list]
            self.assertEqual(delays[1::2], [2, 1, 2])
            self.assertTrue(all(0.1 <= delay <= 0.25 for delay in delays[::2]))
            self.assertEqual(requests[0].get_header("Cookie"), "session=mock")
            self.assertNotIn("Cookie", requests[0].headers)

        def test_full_batch_fallback(self):
            client = LeetCodeClient()
            client.questions = Mock(side_effect=[
                FetchError("batch failed"), {"a": question("a", "1")}, {},
            ])
            rows, failures = client.fetch_batch(["a", "b"])
            self.assertEqual(set(rows), {"a"})
            self.assertEqual(set(failures), {"b"})
            self.assertEqual([call.args[0] for call in client.questions.call_args_list],
                             [["a", "b"], ["a"], ["b"]])

        def test_mock_fetch_resume_update_force_and_regenerate(self):
            rows = [entry("sample", "1"), entry("second", "2800"), entry("paid", "3", True)]
            requests = []
            fail_second = True

            def request(url, payload=None):
                requests.append((url, payload))
                if url == CATALOG_URL:
                    return {"stat_status_pairs": rows}
                self.assertEqual(url, GRAPHQL_URL)
                query = payload["query"]
                if 'q1: question(titleSlug: "second")' in query:
                    self.assertIn('q0: question(titleSlug: "sample")', query)
                    return {"data": {"q0": question("sample", "1"), "q1": None}}
                if 'q0: question(titleSlug: "second")' in query:
                    return {"data": {"q0": None if fail_second else question("second", "2800")}}
                self.assertIn('q0: question(titleSlug: "sample")', query)
                return {"data": {"q0": question("sample", "1")}}

            def run(*flags):
                client = LeetCodeClient()
                client.request = request
                output = StringIO()
                with redirect_stdout(output):
                    return execute(self.parser.parse_args(flags), self.root, client)

            solved_path = self.root.parent / "Easy/1. Sample/answer.py"
            solved_path.parent.mkdir(parents=True)
            solved_path.touch()
            self.assertEqual(run("--batch-size", "2"), 1)
            self.assertEqual([url for url, _ in requests], [CATALOG_URL, GRAPHQL_URL, GRAPHQL_URL])
            state_file = self.root / "data/fetch_state.json"
            state = json.loads(state_file.read_bytes())
            self.assertEqual(state["cached_count"], 1)
            self.assertEqual(state["remaining_count"], 1)
            self.assertEqual(set(state["failed_slugs"]), {"second"})

            with closing(open_database(self.root)) as db:
                row = db.execute("SELECT * FROM problems").fetchone()
                self.assertEqual((row["ac_rate"], row["total_accepted"], row["total_submission"]),
                                 (80, 12, 15))
                self.assertEqual(row["local_solved"], 1)
                self.assertIsNone(row["online_status"])
                self.assertEqual(row["translated_content_md"], "请提交答案。")
                self.assertEqual([item["langSlug"] for item in json.loads(row["code_snippets_json"])],
                                 ["python3", "cpp"])
                self.assertEqual(db.execute("SELECT tag_translated_name FROM problem_tags").fetchone()[0],
                                 "数组")
                self.assertEqual(db.execute("SELECT similar_slug FROM problem_similar").fetchone()[0],
                                 "similar")
                md_file = self.root / "problems" / row["md_rel_path"]

            original_md = md_file.read_bytes()
            self.assertIn("local_solved: true", original_md.decode())
            self.assertIn("## Python3 Starter Code", original_md.decode())
            fail_second = False
            requests.clear()
            self.assertEqual(run("--limit", "1"), 0)
            self.assertNotIn("sample", requests[-1][1]["query"])
            self.assertEqual(json.loads(state_file.read_bytes())["failed_slugs"], {})
            index = self.root / "data/problems_index.jsonl"
            original_index = index.read_bytes()
            indexed = [json.loads(line) for line in original_index.splitlines()]
            self.assertEqual([row["title_slug"] for row in indexed], ["sample", "second"])
            self.assertTrue(indexed[1]["is_post_2023"])

            before = (md_file.stat().st_mtime_ns, index.stat().st_mtime_ns,
                      state_file.stat().st_mtime_ns)
            requests.clear()
            self.assertEqual(run(), 0)
            self.assertEqual(requests, [(CATALOG_URL, None)])
            self.assertEqual(before, (md_file.stat().st_mtime_ns, index.stat().st_mtime_ns,
                                      state_file.stat().st_mtime_ns))

            md_file.unlink()
            with closing(open_database(self.root)) as db, db:
                db.execute("UPDATE problems SET content_md='stale' WHERE title_slug='sample'")
            requests.clear()
            self.assertEqual(run("--regen-md"), 0)
            self.assertEqual(requests, [])
            self.assertEqual(md_file.read_bytes(), original_md)
            self.assertEqual(index.read_bytes(), original_index)

            cookie_file = self.root.parent / "cookie.txt"
            cookie_file.write_text("Cookie: session=mock\n", encoding="utf-8")
            requests.clear()
            self.assertEqual(run("--update", "--cookie-file", str(cookie_file)), 0)
            self.assertEqual(requests, [(CATALOG_URL, None)])
            with closing(open_database(self.root)) as db:
                self.assertEqual(tuple(db.execute("SELECT ac_rate, online_status FROM problems "
                                                  "WHERE title_slug='sample'").fetchone()), (40, "ac"))
            requests.clear()
            self.assertEqual(run("--force", "--limit", "1"), 0)
            self.assertIn('q0: question(titleSlug: "sample")', requests[-1][1]["query"])
            with closing(open_database(self.root)) as db:
                self.assertEqual(tuple(db.execute("SELECT ac_rate, online_status FROM problems "
                                                  "WHERE title_slug='sample'").fetchone()), (80, "ac"))

        def test_committed_batch_survives_interrupt_before_markdown(self):
            def run(client):
                with redirect_stdout(StringIO()):
                    return execute(self.parser.parse_args([]), self.root, client)

            def client():
                result = LeetCodeClient()
                result.catalog = Mock(return_value={"sample": entry("sample", "1")})
                result.questions = Mock(return_value={"sample": question("sample", "1")})
                return result

            with patch.object(Archive, "write_markdown", side_effect=KeyboardInterrupt):
                with self.assertRaises(KeyboardInterrupt):
                    run(client())
            with closing(open_database(self.root)) as db:
                self.assertEqual(db.execute("SELECT count(*) FROM problems").fetchone()[0], 1)
            resumed = client()
            self.assertEqual(run(resumed), 0)
            resumed.questions.assert_not_called()
            self.assertTrue((self.root / "problems/algorithms/0001-0499/0001_sample.md").is_file())

    suite = unittest.defaultTestLoader.loadTestsFromTestCase(FetchTests)
    return int(not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful())


if __name__ == "__main__":
    sys.exit(main())
