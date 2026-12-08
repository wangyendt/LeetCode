#!/usr/bin/env python3
"""Rebuild the local LeetCode engineering taxonomy and bilingual search index.

Run after the catalog download finishes. --self-test uses only a temporary archive.
"""

import argparse
from collections import Counter, defaultdict
from contextlib import closing
from dataclasses import dataclass
import json
import math
from pathlib import Path
import re
import sqlite3
import sys
import unicodedata
from urllib.parse import quote

from fetch_leetcode import ARCHIVE_ROOT, json_field, write_if_changed


@dataclass(frozen=True)
class Domain:
    filename: str
    title: str
    rationale: str
    projects: tuple


DOMAINS = {
    "D01": Domain("01_streaming_and_sliding_window.md", "实时流式信号处理、SWAG 双栈与滑窗原语",
                  "把在线信号压缩成可增删的窗口状态；利用结合律、单调性或有序结构控制延迟与内存。",
                  ("Wearable IMU Micro-Gesture (Sliding Twist / SWAG)",
                   "AR Glasses Streaming Gesture TCN", "Multi-Channel EMG Envelope",
                   "Wearable PPG Heart-Rate Filtering")),
    "D02": Domain("02_intervals_timestamps_and_sync.md", "时间戳对齐、区间合并、扫描线与防抖切分",
                  "把异步事件转成有序端点或区间，再进行对齐、覆盖、切分与间隙合并。",
                  ("Multi-Sensor Timestamp Alignment", "Offline Waveform Annotation Tool",
                   "Label QA & Segmentation", "Dual-Device EMG Sync", "BLE Reconnect Gap Merge")),
    "D03": Domain("03_graphs_slam_and_calibration.md", "多相机外参链、位姿图、标定拓扑与 SLAM 图论",
                  "用图表达传感器连接和相对约束；路径、连通性和冗余边分别用于组合变换、检查拓扑和发现回环。",
                  ("Multi-Camera Kalibr Calibration (igraph)", "Binocular Optical Alignment",
                   "VIO / SLAM Pose Graph (Kimera-VIO / Basalt)", "Hand-Eye Calibration")),
    "D04": Domain("04_geometry_vision_and_spatial.md", "2D/3D 几何、凸包/凹包、角点聚类与空间索引",
                  "在点、图像和栅格上处理方向、邻近关系与连通区域，并以空间索引压缩候选集。",
                  ("2D/3D Convex & Concave Hull", "Calibration Board Skew Analysis",
                   "Multi-Exposure Corner Extraction", "Eye Tracking & OST Geometry",
                   "Stereo AprilTag Matching")),
    "D05": Domain("05_sequence_fsm_and_decoding.md", "手势/语音序列切分、在线状态机、模板匹配与滞回 DP",
                  "把事件序列转成有限状态、对齐路径或切分边界；显式表示冷却期和历史状态。",
                  ("Wearable Gesture FSM & Hysteresis", "Micro-Gesture Sequence Decoding",
                   "EMG & Silent-Speech Segmentation", "Edge Keyword Spotting (KWS)",
                   "DTW Template Alignment")),
    "D06": Domain("06_threshold_search_and_opt.md", "阈值二分、参数灵敏度优化、数据切分与统计采样",
                  "先寻找可行性的单调性，再搜索阈值；把资源分配、最坏情况与采样误差分开建模。",
                  ("Optical Alignment Threshold Analysis", "Calibration Sensitivity Simulation",
                   "LOSO Dataset Balancing & QA Gates")),
    "D07": Domain("07_edge_systems_bits_and_cache.md", "端侧低功耗位运算、缓存/环形缓冲、协议编解码与时间旅行 KV",
                  "用位域和紧凑数据结构表达设备状态，通过缓存、编解码和事件调度限制运行开销。",
                  ("Ultra-Low-Power Edge Firmware", "BLE / Packet Stream Protocol Parsing",
                   "Edge Inference Runtime (ncnn)")),
    "D08": Domain("08_dynamic_range_queries.md", "线段树、树状数组、ST 表与海量波形/标注动态区间查询",
                  "把大量区间读写聚合成可复用的索引节点，或重排离线操作以避免重复扫描。",
                  ("Tools/BIT.py", "Tools/FenwickTree.py", "Tools/SegmentTree.py",
                   "Large-Scale Offline Waveform Indexing")),
    "D09": Domain("09_math_invariants_and_hashing.md", "滚动哈希、周期检测、矩阵递推与数值/概率原语",
                  "用哈希、数论不变量与递推结构减少重复计算，识别周期与重复信号。",
                  ("PPG Periodicity Detection", "Tools/manachers.py", "Tools/z-Algorithm.py",
                   "Streaming Clip Deduplication", "IMU Orientation Fusion (VQF)")),
    "D99": Domain("99_non_algorithms_and_general.md", "非算法题与通用思维、构造及模拟",
                  "保留数据库、脚本等非算法类别，以及没有达到工程分类阈值的题目；不强行附加工程标签。",
                  ()),
}
GENERAL = "general_algorithms_and_puzzles"
ROUTED_GROUPS = ("database", "shell", "javascript", "pandas", "concurrency", GENERAL)
PRIMARY_THRESHOLD = 5.0
SECONDARY_THRESHOLD = 4.0
ANCHOR_THRESHOLD = 6.0
ANCHOR_BONUS = 1.25
ANCHOR_CAP = 2.5


@dataclass(frozen=True)
class Rule:
    domain: str
    subpattern: str
    tags: tuple
    phrases: tuple


def rule(domain, subpattern, tags, *phrases):
    """Tag suffixes: '+' is a core default, '?' needs corroboration.
    A phrase is (evidence label, regex or ' && '-separated regex clauses[, extra weight]).
    """
    return Rule(domain, subpattern,
                tuple((token.rstrip("?+"), {"?": 3, "+": 5}.get(token[-1], 6))
                      for token in tags.split()),
                tuple((label, tuple(re.compile(part) for part in expr.split(" && ")), bonus[0] if bonus else 0)
                      for label, expr, *bonus in phrases))


# Use bounded evidence groups rather than counting word occurrences. The regex
# clauses in a compound must all match the same bilingual title/statement source.
RULES = (
    rule("D01", "swag_semigroup_and_bitwise_window", "sliding-window? bit-manipulation?",
         ("SWAG/aggregate queue", r"\bswag\b|sliding window aggregation|aggregate queue|双栈.{0,10}(?:队列|滑窗)|半群", 2)),
    rule("D01", "monotonic_deque_and_stack", "monotonic-queue monotonic-stack",
         ("monotonic deque/stack", r"monotoni[cp] (?:stack|deque|queue)|单调(?:队列|栈)"),
         ("next greater or window maximum", r"next (?:greater|smaller)|daily temperatures|sliding window maximum|下一个更[大小]|每日温度|滑动窗口最大值")),
    rule("D01", "sliding_median_and_top_k", "heap-priority-queue? ordered-set?",
         ("rolling order statistic", r"sliding window median|sliding (?:top|k.th)|滑动窗口中位数|滑窗.{0,8}(?:前 k|第 k)", 2),
         ("stream/window + rank query",
          r"\b(?:streams?|sliding windows?)\b|数据流|滑动窗口 && "
          r"\b(?:median|top[- ]?k|k[ -]?th (?:largest|smallest))\b|中位数|第\s*k\s*[大小]|前\s*k\s*(?:大|小)", 2)),
    rule("D01", "variable_sliding_window_and_two_pointers", "sliding-window two-pointers?",
         ("two pointers or sliding window", r"two[- ]pointers?|sliding windows?|双指针|滑动窗口"),
         ("longest/shortest contiguous constraint",
          r"\b(?:longest|shortest|minimum size|maximum length)\b|最长|最短|最小长度 && "
          r"\b(?:subarray|substring|at most k|at least k)\b|子数组|子串", 1)),
    rule("D01", "prefix_sum_and_subarray_constraints", "prefix-sum",
         ("prefix sums or constrained subarrays", r"prefix sums?|range sum query immutable|subarray sum equals|前缀和|子数组的和|和为\s*k\s*的子数组")),
    rule("D01", "streaming_stats_and_sampling", "data-stream",
         ("streaming statistics", r"moving average|reservoir sampl|streaming (?:variance|mean|statistics)|移动平均|滑动平均|蓄水池抽样")),
    rule("D02", "interval_merge_intersect_and_cover", "sorting?",
         ("intervals + merging/coverage",
          r"\bintervals?\b|区间 && \b(?:merge|overlap|intersect|cover|insert|disjoint)\w*\b|合并|交集|覆盖|不重叠|插入", 2),
         ("explicit interval exercise", r"merge intervals|interval list intersections|区间列表的交集|合并区间", 1)),
    rule("D02", "sweep_line_and_difference_array", "sweep-line line-sweep difference-array",
         ("endpoint sweep or difference array", r"\b(?:sweep line|line sweep|difference array|skyline)\b|扫描线|差分数组|天际线", 1),
         ("range update bookings", r"car pooling|flight bookings|population year|航班预订|人口最多|拼车")),
    rule("D02", "k_way_merge_and_timestamp_sync", "merge-sort? heap-priority-queue?",
         ("k-way merge", r"\bk[- ]way merge\b|merge\s+k\s+sorted|合并\s*k\s*个升序", 2),
         ("timestamps + alignment",
          r"timestamps?|时间戳 && synchroniz|align|matching|gap|对齐|同步|间隙", 2)),
    rule("D02", "scheduling_cooldown_and_debounce", "scheduling",
         ("cooldown/debounce scheduling", r"task scheduler|cooldown|cool[ -]?down period|debounc|任务调度|冷却|防抖"),
         ("minimum separation between events",
          r"\b(?:tasks?|events?|intervals?)\b|任务|事件 && minimum (?:gap|separation)|at least.{0,20}(?:apart|interval)|至少间隔|最小间隔")),
    rule("D03", "shortest_path_and_extrinsic_chain", "shortest-path dijkstra 0-1-bfs a-search bellman-ford-algorithm floyd-warshall-algorithm",
         ("path or extrinsic chain", r"shortest path|dijkstra|bellman.ford|network delay|extrinsic chain|最短路径|最短路|网络延迟|外参链", 1)),
    rule("D03", "weighted_union_find_and_loop_consistency", "union-find+",
         ("ratio equations / weighted DSU", r"evaluate division|weighted (?:union.find|disjoint.set)|loop consistency|除法求值|带权并查集|回环一致性", 2),
         ("ratios + constraints", r"\b(?:ratios?|quotients?|division)\b|比值|比例|除法 && \b(?:equations?|variables?|queries|constraints?)\b|方程|变量|查询|约束", 2)),
    rule("D03", "mst_bridges_articulation_and_topology", "minimum-spanning-tree strongly-connected-component biconnected-component topological-sort "
         "eulerian-circuit eulerian-path eulerian-graph bridge-graph articulation-point directed-acyclic-graph graph+",
         ("graph structure", r"minimum spanning tree|critical connections|articulation points?|topological sort|course schedule|最小生成树|关键连接|割点|拓扑排序|课程表", 2),
         ("graph bridges", r"\b(?:edges?|graph|vertices)\b|图中|节点|边缘? && \bbridges?\b|桥边|割边|删去一条边")),
    rule("D03", "bipartite_matching_and_flow", "bipartite-matching network-flow bipartite-graph maximum-flow maximum-matching flow-network",
         ("graph matching/flow", r"bipartite|maximum flow|max.flow|min.cut|二分图|最大流|最小割|匈牙利算法", 1)),
    rule("D03", "tree_hierarchy_lca_and_graph_dp", "tree+ binary-tree+ binary-search-tree+ dp-on-trees tree-dp lowest-common-ancestor binary-lifting",
         ("ancestors or tree DP", r"lowest common ancestor|binary lifting|tree diameter|tree dp|树形动态规划|最近公共祖先|倍增|树的直径", 2)),
    rule("D04", "convex_hull_lines_and_computational_geometry", "geometry",
         ("hull/orientation/line geometry", r"(?:convex|concave) hull|erect the fence|max points on a line|collinear|cross product|凸包|凹包|共线|围栏|叉积", 2)),
    rule("D04", "spatial_hashing_quadtree_and_nearest_neighbors", "geometry? divide-and-conquer?",
         ("spatial index or neighbor query", r"quad[ -]?tree|spatial hash|closest points|nearest neighbou?r|四叉树|空间哈希|最近邻|最接近原点的", 2)),
    rule("D04", "grid_connected_components_and_vision_floodfill", "matrix?",
         ("flood fill/image components", r"flood fill|number of islands|connected components in (?:a|the) grid|岛屿数量|区域填充|图像渲染", 2),
         ("grid + component", r"\b(?:grid|pixels?|matrix)\b|网格|图像 && \b(?:islands?|connected region|adjacent cells?)\b|岛屿|连通区域|相邻单元格")),
    rule("D04", "matrix_transforms_and_2d_prefix", "matrix+ prefix-sum?",
         ("2D aggregation or image transform", r"2d prefix|submatrix sum|matrix block sum|rotate image|transpose matrix|二维前缀|子矩阵和|矩阵区域和|旋转图像|矩阵转置", 2),
         ("matrix + rectangular region", r"\bmatrix\b|矩阵 && \b(?:rectangle|rectangular region|submatrix)\b|矩形区域|子矩阵")),
    rule("D05", "hysteresis_cooldown_and_state_machine_dp", "dynamic-programming? memoization?",
         ("state machine/hysteresis", r"\bfsm\b|(?:finite )?state machines?|hysteresis|状态机|滞回", 2),
         ("cooldown + sequential state", r"\bcool[ -]?down\b|冷却|冻结期 && stock|transitions?| consecutive|wait|买卖|股票|状态|等待", 2),
         ("constrained actions", r"best time to buy and sell stock|买卖股票的最佳时机|transactions?.{0,40}(?:fee|cooldown)")),
    rule("D05", "sequence_alignment_dtw_and_edit_dp", "longest-common-subsequence longest-increasing-subsequence dynamic-programming? string?",
         ("alignment or edit distance", r"sequence alignment|dynamic time warping|\bdtw\b|edit distance|最长公共子序列|序列对齐|动态时间规整|编辑距离|longest common subsequence", 2)),
    rule("D05", "segmentation_and_partition_dp", "knapsack-problem 0-1-knapsack complete-knapsack dynamic-programming+ memoization+",
         ("segmentation DP", r"word break|decode ways|palindrome partition|minimum (?:cuts|segments)|单词拆分|解码方法|分割回文|最少切割", 2),
         ("partition + ordering or cost", r"\b(?:partition|split|segment)\w*\b|分割|切分 && \b(?:minimum cost|valid partition|contiguous|way[s]? to split)\b|最小代价|有效分割|连续子数组")),
    rule("D05", "trie_kmp_automaton_and_pattern_matching", "trie string-matching suffix-array suffix-tree suffix-automaton "
         "bracket-sequences knuth-morris-pratt-algorithm aho-corasick-algorithm",
         ("automaton/string matcher", r"\bkmp\b|\btrie\b|aho.corasick|regular expression matching|wildcard matching|字典树|前缀树|自动机|正则表达式匹配|通配符匹配", 2)),
    rule("D06", "binary_search_on_answer_and_thresholds", "binary-search+",
         ("monotone feasibility", r"binary search on (?:the )?answer|minimum feasible|maximum feasible|monotone predicate|二分答案|单调性判定|最小可行|最大可行", 2),
         ("capacity or speed threshold", r"ship packages within|koko eating bananas|minimum speed|minimum capacity|在\s*d\s*天内送达|珂珂吃香蕉|最小速度|最小容量", 2)),
    rule("D06", "greedy_allocation_and_load_balancing", "greedy+",
         ("load balancing/assignment", r"load balancing|allocate resources|assign cookies|minimum number of workers|负载均衡|资源分配|分发饼干|任务分配", 2),
         ("allocate + capacity or cost", r"\b(?:assign|distribute|allocate)\w*\b|分配|分发 && \b(?:capacity|minimum cost|workers|machines)\b|容量|最小开销|工人|机器")),
    rule("D06", "minimax_and_convex_optimization_tricks", "minimax-algorithm li-chao-tree",
         ("minimax/convex optimization", r"\bminimax\b|minimi[sz]e the maximum|maximi[sz]e the minimum|convex optimization|convex hull trick|极小极大|最大值最小|最小值最大|凸优化", 2)),
    rule("D06", "probability_expectation_and_weighted_sampling", "probability-and-statistics reservoir-sampling rejection-sampling randomized+",
         ("expected value or weighted sampling", r"expected (?:value|number)|weighted (?:random|sampling)|random pick with weight|概率期望|数学期望|按权重随机|加权采样", 2)),
    rule("D07", "cache_ring_buffer_and_o1_structures", "design+ doubly-linked-list+ iterator+ queue+",
         ("cache/buffer or versioned store", r"\b(?:lru|lfu) cache\b|ring buffer|circular (?:deque|queue|buffer)|time based key.value|\btimemap\b|snapshot array|\bsnapshotarray\b|all o.one|缓存淘汰|循环(?:队列|双端队列|缓冲)|基于时间的键值|快照数组", 2.5),
         ("instant lookup in past versions", r"\b(?:key.value|timestamps?|snapshots?|versions?)\b|键值|时间戳|快照|版本 && \b(?:get|lookup|restore|previous)\b|检索|恢复|历史")),
    rule("D07", "bit_manipulation_bitmask_and_registers", "bit-manipulation bitmask",
         ("bitwise/mask operation", r"bitwise (?:and|or|xor|operation)|bit ?masks?|hamming distance|按位(?:与|或|异或)|位掩码|汉明距离", 2),
         ("binary representation", r"population count|number of 1 bits|reverse bits|二进制位|位运算|颠倒二进制位")),
    rule("D07", "protocol_parser_codec_and_serialization", "design? string?",
         ("codec/protocol parsing", r"serializ|deserializ|protocol parser|encode and decode|utf.8 validation|decode string|string to integer|序列化|反序列化|协议解析|字符串解码|字符串转换整数", 2)),
    rule("D07", "priority_queue_event_loop_and_rate_limiter", "heap-priority-queue+",
         ("rate limiting / event processing", r"rate limit|token bucket|event loop|single.threaded cpu|process tasks using servers|限流|令牌桶|事件循环|单线程\s*cpu|使用服务器处理任务", 2),
         ("priority event queue", r"priority queue|优先队列 && events?|requests?|tasks?|事件|请求|任务")),
    rule("D08", "fenwick_bit_and_order_statistics", "binary-indexed-tree ordered-set+",
         ("Fenwick or compressed ranks", r"fenwick|binary indexed tree|count of smaller numbers after self|树状数组|计算右侧小于当前元素", 2)),
    rule("D08", "segment_tree_and_lazy_propagation", "segment-tree range-minimum-maximum-query",
         ("segment tree/range modifications", r"segment tree|lazy propagation|range sum query\s*-?\s*mutable|线段树|懒标记|区域和检索.{0,5}可修改", 2),
         ("range + queries and updates", r"\brange\b|区间 && \b(?:queries|query)\b|查询 && \b(?:update|modify)\w*\b|修改|更新", 2)),
    rule("D08", "offline_queries_mo_and_coordinate_compression", "sparse-table sqrt-decomposition sorting?",
         ("offline/sparse indexing", r"offline quer|coordinate compression|mo['’]?s (?:algorithm|ordering)|sparse table|离线查询|坐标压缩|莫队|稀疏表", 2)),
    rule("D09", "rolling_hash_periodicity_and_dedup", "rolling-hash hash-function string-matching?",
         ("hash and periodicity", r"rolling hash|rabin.karp|repeated substring pattern|longest duplicate substring|repeated dna|滚动哈希|字符串周期|重复的子字符串|最长重复子串|重复的\s*dna", 2),
         ("palindrome/period implementation", r"manacher|z[- ](?:algorithm|function)|prefix function|周期检测|最长回文子串")),
    rule("D09", "linear_recurrence_and_matrix_exponentiation", "matrix-exponentiation linear-algebra memoization?",
         ("recurrence and power", r"matrix exponentiation|linear recurrence|fast doubling|fibonacci|tribonacci|矩阵快速幂|线性递推|快速倍增|斐波那契|泰波那契", 2)),
    rule("D09", "number_theory_gcd_and_modular_arithmetic", "number-theory greatest-common-divisor least-common-multiple "
         "euclidean-algorithm prime-factorization prime-number-sieve primality-test",
         ("gcd, primes and modular arithmetic", r"greatest common divisor|\bgcd\b|least common multiple|modular inverse|count primes|euclidean algorithm|最大公约数|最小公倍数|模逆|质数|欧几里得", 2),
         ("modular arithmetic or divisibility", r"modular arithmetic|prime factori[sz]ation|modulo multiplication|模运算|质因数分解")),
    rule("D09", "combinatorics_and_invariants", "combinatorics game-theory math+ nim-game inclusion-exclusion-principle sprague-grundy-theorem",
         ("counting or invariant", r"combinatorics|inclusion.exclusion|binomial coefficient|pigeonhole|\binvariant\b|组合计数|容斥|二项式系数|鸽巢原理|不变量", 2)),
)
RULE_BY_SUBPATTERN = {item.subpattern: item for item in RULES}
SUBPATTERNS = {
    domain: tuple(item.subpattern for item in RULES if item.domain == domain)
    if domain != "D99" else ROUTED_GROUPS
    for domain in DOMAINS
}


@dataclass(frozen=True)
class Evidence:
    source: str
    signal: str
    weight: float


@dataclass(frozen=True)
class Match:
    domain: str
    subpattern: str
    evidence: tuple
    primary: bool = False

    @property
    def score(self):
        return sum(item.weight for item in self.evidence)

    def signals(self):
        return [{"source": item.source, "signal": item.signal, "weight": item.weight}
                for item in self.evidence]


def signal_text(*values):
    text = unicodedata.normalize("NFKC", " ".join(value or "" for value in values)).casefold()
    text = re.sub(r"[–—−]", "-", text)
    return " ".join(re.sub(r"[\x60*]", "", text).split())


def tag_text(tag):
    return " ".join(tag.get(key) or "" for key in ("slug", "name", "translatedName"))


def read_problems(db):
    problems = {row["title_slug"]: dict(row) for row in db.execute("""
        SELECT title_slug, frontend_id, numeric_id, title, translated_title, difficulty,
               category_title, source_bucket, ac_rate, likes, content_md,
               translated_content_md, tags_json, local_solved, md_rel_path
        FROM problems ORDER BY title_slug""")}
    for problem in problems.values():
        problem["tags"] = {tag["slug"]: tag for tag in json_field(problem.pop("tags_json"), [])
                           if isinstance(tag, dict) and tag.get("slug")}
    for slug, tag_slug, name, translated_name in db.execute(
        "SELECT title_slug, tag_slug, tag_name, tag_translated_name FROM problem_tags "
        "ORDER BY title_slug, tag_slug"
    ):
        if slug in problems:
            tag = {"slug": tag_slug, "name": name, "translatedName": translated_name}
            problems[slug]["tags"][tag_slug] = tag
    for problem in problems.values():
        problem["tags"] = [tag for _, tag in sorted(problem["tags"].items())]
    return problems


TRAVERSAL_TAGS = {"depth-first-search", "breadth-first-search"}
TREE_TAGS = {"tree", "binary-tree", "binary-search-tree", "dp-on-trees", "tree-dp"}
DP_TAGS = {"dynamic-programming", "memoization", "knapsack-problem"}
WINDOW_TAGS = {"sliding-window", "data-stream"}
WINDOW_TEXT = re.compile(r"\b(?:sliding (?:windows?|subarrays?)|data streams?|stream of integers)\b|滑动(?:窗口|子数组)|滑窗|数据流")
SUBARRAY_TEXT = re.compile(r"\b(?:subarrays?|sliding (?:windows?|subarrays?)|contiguous subsequences?)\b|子数组|滑动窗口|滑窗|连续子序列")
AGGREGATE_TEXT = re.compile(
    r"\bbitwise\s*(?:or|and|xor)\b|按位\s*(?:异或|或|与)|\b(?:gcd|greatest common divisor)\b|最大公约数|"
    r"difference between (?:the |its )?(?:maximum and minimum|minimum and maximum)|"
    r"(?:最大值.{0,15}最小值|最小值.{0,15}最大值).{0,12}(?:之差|差值)"
)
ARRAY_RANGE_TEXT = re.compile(
    r"\b\w+\(\s*(?:arr|nums)\s*,\s*l\s*,\s*r\s*\)|"
    r"\b(?:from|between) (?:index |indices )?l (?:to|and) (?:index )?r\b|下标\s*l\s*(?:到|至)\s*r"
)
ORDER_TEXT = re.compile(
    r"\b(?:median|x[- ]sum|mk\s*average|order statistics?)\b|中位数|"
    r"(?:\b(?:k|x|\d+)\s*-?\s*(?:th|st|nd|rd)\s+(?:smallest|largest)\b|第\s*(?:k|x|\d+)\s*[大小])|"
    r"\btop\s*[- ]?\s*(?:k|x|\d+)\s*(?:most|largest|smallest|elements)\b|前\s*(?:k|x|\d+)\s*(?:大|小|个最常)|"
    r"smallest\s*k\s+elements.{0,90}largest\s*k\s+elements|最小的\s*k\s*个.{0,35}最大的\s*k\s*个"
)
WINDOW_PARTITION = re.compile(
    r"starting index of the second subarray.{0,140}subarray.{0,130}\bdist\b|"
    r"第二个子数组.{0,65}子数组.{0,60}\bdist\b"
)
INTERVAL_TITLE = re.compile(
    r"\b(?:intervals?|time slots?|calendars?|meetings?|attend.*events?|range module|"
    r"summary ranges|free time|days? spent together|points to cover|range (?:is|are) covered)\b|"
    r"区间|日程安排|会议|空闲时间|时间段|范围模块|汇总区间"
)
INTERVAL_CONTEXT = re.compile(
    r"(?:\bstart(?:ing)?\s*(?:time|day|\[)|\bstarttime\b).{0,85}"
    r"(?:\bend(?:ing)?\s*(?:time|day|\[)|\bendtime\b)|"
    r"\b(?:non[- ]overlapping|disjoint|intersecting|overlapping) (?:time slots?|intervals?|events?|meetings?)\b|"
    r"\b(?:intervals?|segments?)\b.{0,55}\b(?:covered|covering|overlap|intersection|endpoints?)\b|"
    r"\b(?:arriv(?:e|al)|depart(?:ure)?)\s*(?:time|day|date)\w*.{0,90}"
    r"\b(?:arriv(?:e|al)|depart(?:ure)?)\s*(?:time|day|date)\w*|"
    r"(?:开始时间|起始时间|开始日期).{0,50}(?:结束时间|结束日期)|(?:不重叠|重叠)的(?:区间|会议|时间段)"
)
SCHEDULE_TITLE = re.compile(
    r"\b(?:schedul(?:e[rs]?|ing)|reschedul\w*|cooldown|appointments?|booking[s]?|jobs?|servers?|cpu)\b|"
    r"\b(?:finish|complete|process)\b.{0,24}\b(?:tasks?|jobs?)\b|waiting time|minimum processing time|"
    r"调度|任务安排|冷却|防抖|重新安排|预约|服务器处理任务|等待时间"
)
SCHEDULE_CONTEXT = re.compile(
    r"\b(?:jobs?|tasks?|meetings?|appointments?|events?|work sessions?|departures?|arrivals?)\b.{0,120}"
    r"\b(?:deadlines?|durations?|start times?|end times?|cooldown|time slots?|processing times?|waiting time)\b|"
    r"(?:任务|会议|日程).{0,50}(?:截止时间|开始时间|结束时间|耗时|冷却|时间段|等待时间)"
)
SYNC_TITLE = re.compile(
    r"\b(?:time series|time difference|synchronized traffic lights|signal activation times|"
    r"merge (?:(?:\w+ )?sorted (?:arrays?|lists?)|two 2d arrays)|sorted merge)\b|"
    r"时间序列|时间差|信号激活时间|同步交通灯|合并两个(?:有序|排序)"
)
SYNC_CONTEXT = re.compile(
    r"\b(?:timepoints?|time points?|timestamps?|time series)\b.{0,100}"
    r"\b(?:align|synchroniz|aggregat|gap|difference|merge)\w*\b|"
    r"(?:时间点|时间戳|时间序列).{0,50}(?:对齐|同步|合并|时间差|间隙)"
)
UPDATE_VERB = r"\b(?:increment|decrement|increase|decrease|add|subtract|shift)\w*\b"
RANGE_UPDATE = re.compile(
    rf"{UPDATE_VERB}[^.;]{{0,45}}\b(?:each|every|all) (?:of the )?(?:index|indices|elements?|positions?|characters?)\b"
    r"[^.;]{0,45}\b(?:range|interval|subarray)\b|"
    rf"\bsubarray\b[^.;]{{0,75}}{UPDATE_VERB}[^.;]{{0,20}}\ball (?:its |the )?elements\b|"
    rf"{UPDATE_VERB}[^.;]{{0,35}}\b(?:elements?|characters?)\b[^.;]{{0,25}}"
    r"\bfrom (?:the )?index \w+ to (?:the )?index \w+\b|"
    r"\bsubset of indices\b[^.;]{0,35}\b(?:range|interval)\b.{0,75}"
    rf"{UPDATE_VERB}[^.;]{{0,30}}\bselected indices\b|"
    r"(?:区间|范围)[^。；]{0,35}(?:每个|所有)(?:元素|下标|位置|字符)[^。；]{0,20}(?:增加|减少|加上|移位)"
)
GRID_TEXT = re.compile(r"\b(?:grid|maze|pixels?|flood fill|islands?)\b|网格|迷宫|像素|洪水填充|岛屿|图像渲染")
GRAPH_TEXT = re.compile(r"\b(?:graph|nodes?|vertices|tree|adjacency (?:list|matrix))\b|图论|节点|顶点|二叉树|邻接")


def contextual_evidence(tags, title, *statements):
    """Score discriminating combinations once, rather than rewarding generic co-tags."""
    signals = {}

    def add(pattern, label, weight):
        signals.setdefault(pattern, []).append(Evidence("context", label, weight))

    # Use the task description, not examples and constraints, for context rules.
    core = "\n".join(re.split(
        r"\bexample\s*1\s*[:：]|\bconstraints\s*[:：]|示例\s*1\s*[:：]|提示\s*[:：]", statement, 1
    )[0] for statement in statements)
    text = title + " " + core
    window = bool(tags & WINDOW_TAGS) or bool(WINDOW_TEXT.search(text))
    subarray = bool(SUBARRAY_TEXT.search(text))
    hidden_aggregate = ("bit-manipulation" in tags
                        and bool(tags & {"segment-tree", "sparse-table", "range-minimum-maximum-query"})
                        and bool(ARRAY_RANGE_TEXT.search(core)))
    if ((subarray or window) and AGGREGATE_TEXT.search(text)) or hidden_aggregate:
        add("swag_semigroup_and_bitwise_window",
            "range with bitwise/GCD/min–max aggregation" if not hidden_aggregate
            else "bit manipulation + range-index tag + explicit array endpoints", 13)
    if window and (ORDER_TEXT.search(text) or "ordered-set" in tags
                   or ("heap-priority-queue" in tags and WINDOW_PARTITION.search(core))):
        add("sliding_median_and_top_k", "stream/window with rank, trimming, or bounded heap selection", 11)
    if "two-pointers" in tags and (window or subarray) and "linked-list" not in tags:
        add("variable_sliding_window_and_two_pointers", "two pointers on a contiguous window", 3)

    if INTERVAL_TITLE.search(title):
        add("interval_merge_intersect_and_cover", "interval/meeting/calendar in title", 9)
    elif INTERVAL_CONTEXT.search(core):
        add("interval_merge_intersect_and_cover", "explicit start/end or interval overlap", 8)
    if not (tags & (TREE_TAGS | {"graph", "topological-sort", "directed-acyclic-graph"})
            or re.search(r"stocks?|买卖股票|快照|time based key|timestamped (?:key|value)", title)):
        if SCHEDULE_TITLE.search(title):
            add("scheduling_cooldown_and_debounce", "scheduling/cooldown in title", 9)
        elif SCHEDULE_CONTEXT.search(core):
            add("scheduling_cooldown_and_debounce", "events or tasks with timing constraints", 8)
    if SYNC_TITLE.search(title) or SYNC_CONTEXT.search(core):
        add("k_way_merge_and_timestamp_sync", "sorted-input merge or time-series alignment", 8)
    if RANGE_UPDATE.search(core):
        add("sweep_line_and_difference_array", "additive updates across whole intervals", 8)

    tree = bool(tags & TREE_TAGS)
    if tags & TRAVERSAL_TAGS:
        grid = GRID_TEXT.search(title) or (not tree and (
            ("matrix" in tags and not re.search(r"adjacency matrix|邻接矩阵", core))
            or GRID_TEXT.search(core)))
        if grid:
            add("grid_connected_components_and_vision_floodfill", "BFS/DFS on a grid or matrix", 8)
        elif tree:
            add("tree_hierarchy_lca_and_graph_dp", "tree traversal", 4)
        elif "graph" in tags or GRAPH_TEXT.search(text) or "backtracking" not in tags:
            add("mst_bridges_articulation_and_topology", "non-grid BFS/DFS", 3 if "graph" in tags else 5)
    if tags & {"dp-on-trees", "tree-dp"} or (tree and tags & DP_TAGS):
        add("tree_hierarchy_lca_and_graph_dp", "dynamic programming on trees", 7)
    if "bitmask" in tags and tags & DP_TAGS:
        add("segmentation_and_partition_dp", "dynamic programming over bitmask states", 4)
        add("bit_manipulation_bitmask_and_registers", "bitmask state encoding", 3)
    return signals, window


def direct_evidence(problem):
    title = signal_text(problem["title"], problem["translated_title"])
    english = signal_text(problem["content_md"])
    chinese = signal_text(problem["translated_content_md"])
    sources = (("title", title, 4), ("statement", english + " " + chinese, 3))
    tags = {tag["slug"].lower() for tag in problem["tags"]}
    context, window = contextual_evidence(tags, title, english, chinese)
    specialized_window = bool(context.keys() & {"swag_semigroup_and_bitwise_window", "sliding_median_and_top_k"})
    evidence = {}
    for item in RULES:
        # A recognized operator/rank query is more informative than generic sliding-window wording.
        if specialized_window and item.subpattern == "variable_sliding_window_and_two_pointers":
            continue
        hits = []
        matched_tags = [(slug, weight) for slug, weight in item.tags if slug in tags
                        and not (item.domain == "D08" and slug == "ordered-set" and window)]
        if matched_tags:
            slug, weight = max(matched_tags, key=lambda tag: tag[1])
            hits.append(Evidence("tag", slug, weight))
        for label, expressions, bonus in item.phrases:
            for source, text, weight in sources:
                if all(expression.search(text) for expression in expressions):
                    hits.append(Evidence(source, label, weight + bonus))
                    break
        hits.extend(context.get(item.subpattern, ()))
        if hits:
            evidence[item.subpattern] = tuple(hits)
    return evidence


def best_per_domain(evidence):
    matches = [
        Match(RULE_BY_SUBPATTERN[subpattern].domain, subpattern, signals)
        for subpattern, signals in evidence.items()
    ]
    best = {}
    for match in sorted(matches, key=lambda item: (-item.score, item.domain, item.subpattern)):
        best.setdefault(match.domain, match)
    return list(best.values())


def classify(problems, edges):
    algorithms = {slug for slug, problem in problems.items()
                  if problem["source_bucket"] != "non_algorithms" or problem["category_title"] == "LCCI"}
    direct = {slug: direct_evidence(problems[slug]) for slug in sorted(algorithms)}
    anchors = {
        slug: tuple(match for match in best_per_domain(evidence) if match.score >= ANCHOR_THRESHOLD)
        for slug, evidence in direct.items()
    }
    neighbors = defaultdict(set)
    for source, target in edges:
        if source != target and source in algorithms and target in algorithms:
            neighbors[source].add(target)
            neighbors[target].add(source)
    classified = {}
    for slug, problem in problems.items():
        if slug not in algorithms:
            category = (problem["category_title"] or "other").strip().lower() or "other"
            classified[slug] = (Match("D99", category, (Evidence("route", category, 0),), True),)
            continue
        votes = defaultdict(list)
        for neighbor in sorted(neighbors[slug]):
            for anchor in anchors[neighbor]:
                votes[anchor.subpattern].append((-anchor.score, neighbor))
        evidence = dict(direct[slug])
        for subpattern, supporting in votes.items():
            bonus = []
            for _, neighbor in sorted(supporting)[:int(ANCHOR_CAP / ANCHOR_BONUS)]:
                bonus.append(Evidence("similar", neighbor, ANCHOR_BONUS))
            evidence[subpattern] = evidence.get(subpattern, ()) + tuple(bonus)
        ranked = best_per_domain(evidence)
        if ranked and ranked[0].score >= PRIMARY_THRESHOLD:
            best, *alternatives = ranked
            primary = Match(best.domain, best.subpattern, best.evidence, True)
        else:
            primary = Match("D99", GENERAL, (), True)
            alternatives = ranked
        secondary = [match for match in alternatives if match.score >= SECONDARY_THRESHOLD][:2]
        classified[slug] = (primary, *secondary)
    return classified


HAN = re.compile(r"([\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff\U00020000-\U000323af])")


def fts_text(text):
    """Keep English words; separate Han characters so FTS5 can match Chinese phrases."""
    return HAN.sub(r" \1 ", unicodedata.normalize("NFKC", text or ""))


def rebuild_tables(db, problems, classified):
    db.execute("DELETE FROM problem_engineering_map")
    db.executemany("""
        INSERT INTO problem_engineering_map
        (title_slug, domain_id, subpattern, score, matched_signals, is_primary)
        VALUES (?, ?, ?, ?, ?, ?)
        """, ((slug, match.domain, match.subpattern, match.score,
               json.dumps(match.signals(), ensure_ascii=False), int(match.primary))
              for slug, matches in classified.items() for match in matches))
    db.execute("DELETE FROM problems_fts")
    db.executemany("""
        INSERT INTO problems_fts (title_slug, frontend_id, title, translated_title,
                                  tags_text, domains_text, content_md, translated_content_md)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, ((slug, problem["frontend_id"], fts_text(problem["title"]), fts_text(problem["translated_title"]),
               fts_text(" ".join(tag_text(tag) for tag in problem["tags"])),
               fts_text(" ".join(f"{match.domain} {match.subpattern} {DOMAINS[match.domain].title}"
                                 for match in classified[slug])),
               fts_text(problem["content_md"]), fts_text(problem["translated_content_md"]))
              for slug, problem in problems.items()))


def is_new(problem):
    return (problem["numeric_id"] or 0) > 2750


def is_new_unsolved(problem):
    return is_new(problem) and not problem["local_solved"]


def status(problem):
    if problem["local_solved"]:
        return "已刷"
    return "新题2023+" if is_new(problem) else "未刷"


def global_totals(problems):
    buckets = Counter(problem["source_bucket"] for problem in problems.values())
    return {
        "total": len(problems),
        "algorithms": buckets["algorithms"],
        "cn_special": buckets["cn_special"],
        "non_algorithms": buckets["non_algorithms"],
        "local_solved": sum(bool(problem["local_solved"]) for problem in problems.values()),
        "post_2023_total": sum(is_new(problem) for problem in problems.values()),
        "post_2023_unsolved": sum(is_new_unsolved(problem) for problem in problems.values()),
    }


def problem_order(problem):
    n = problem["numeric_id"]
    return (n is None, n or 0, problem["frontend_id"] or "", problem["title_slug"])


def quality_order(member):
    problem, match = member
    likes = max(0, problem["likes"] or 0)
    # Log scaling breaks ties and rewards popularity without swamping evidence.
    return (-(match.score + math.log1p(likes) / 4), -match.score, -likes, problem_order(problem))


def analytics_item(problem, match):
    fields = ("frontend_id", "title_slug", "title", "translated_title", "difficulty",
              "likes", "ac_rate", "tags", "md_rel_path")
    return {
        **{key: problem[key] for key in fields},
        "domain_id": match.domain,
        "subpattern": match.subpattern,
        "score": match.score,
        "matched_signals": match.signals(),
        "is_primary": match.primary,
        "local_solved": bool(problem["local_solved"]),
    }


IMPLICIT_SUBPATTERNS = {
    "swag_semigroup_and_bitwise_window", "sliding_median_and_top_k",
    "weighted_union_find_and_loop_consistency", "mst_bridges_articulation_and_topology",
    "hysteresis_cooldown_and_state_machine_dp", "cache_ring_buffer_and_o1_structures",
}


def implicit_gems(problems, classified):
    candidates = []
    for slug, matches in classified.items():
        engineering = [match for match in matches if match.domain != "D99"]
        if not engineering:
            continue
        intersection = {match.domain for match in engineering} >= {"D01", "D07"}
        scored = []
        for match in engineering:
            weight = sum(item.weight for item in match.evidence
                         if item.source in {"statement", "similar"} or (
                             item.source == "context" and match.subpattern in IMPLICIT_SUBPATTERNS))
            if weight >= 3 or intersection:
                strength = weight + (2 if match.subpattern in IMPLICIT_SUBPATTERNS else 0)
                strength += 2 if intersection else 0
                scored.append((strength, match))
        if scored:
            strength, match = max(scored, key=lambda item: (item[0], item[1].score, item[1].primary))
            problem = problems[slug]
            candidate = analytics_item(problem, match)
            candidate["implicit_strength"] = strength
            candidate["domains"] = [entry.domain for entry in engineering]
            candidates.append(((-strength, *quality_order((problem, match))), candidate))
    return [entry for _, entry in sorted(candidates, key=lambda item: item[0])[:60]]


def summarize(problems, classified):
    members = {domain: [] for domain in DOMAINS}
    for slug, matches in classified.items():
        for match in matches:
            members[match.domain].append((problems[slug], match))
    summary = {"global": global_totals(problems), "domains": {},
               "implicit_gem_candidates": implicit_gems(problems, classified)}
    for domain, group in members.items():
        counts = dict.fromkeys(SUBPATTERNS[domain], 0)
        for _, match in group:
            counts[match.subpattern] = counts.get(match.subpattern, 0) + 1
        group.sort(key=quality_order)
        solved = sum(bool(problem["local_solved"]) for problem, _ in group)
        summary["domains"][domain] = {
            "primary_count": sum(match.primary for _, match in group),
            "total": len(group),
            "solved": solved,
            "unsolved": len(group) - solved,
            "post_2023_unsolved": sum(is_new_unsolved(problem) for problem, _ in group),
            "subpattern_counts": counts,
            "top_post_2023_unsolved": [
                analytics_item(problem, match)
                for problem, match in group if is_new_unsolved(problem)
            ][:40],
            "top_classics": [analytics_item(problem, match) for problem, match in group[:25]],
        }
    return summary, members


def md_cell(value):
    value = str(value or "—").replace("\n", " ").replace("\r", " ")
    return re.sub(r"([\\|\[\]*_`<>])", r"\\\1", value)


def problem_link(relative):
    relative = str(relative or "")
    if (not relative or "\\" in relative or ":" in relative
            or any(part in {"", ".", ".."} for part in relative.split("/"))):
        raise ValueError(f"Invalid problem Markdown path: {relative!r}")
    return "../problems/" + quote(relative, safe="/")


def ac_percent(value):
    return f"{value:.1f}%" if value is not None else "—"


def markdown_table(headers, rows):
    return "\n".join(["| " + " | ".join(headers) + " |", "| " + " | ".join(["---"] * len(headers)) + " |"]
                     + ["| " + " | ".join(map(str, row)) + " |" for row in rows])


def problem_table(members):
    rows = []
    for problem, match in members:
        title = problem["translated_title"] or problem["title"] or problem["title_slug"]
        rows.append((
            md_cell(problem["frontend_id"]), f"[{md_cell(title)}]({problem_link(problem['md_rel_path'])})",
            md_cell(problem["difficulty"]), f"`{status(problem)}`", ac_percent(problem["ac_rate"]),
            problem["likes"] if problem["likes"] is not None else "—",
            "Primary" if match.primary else "Secondary",
        ))
    return markdown_table(("ID", "Title", "Difficulty", "Status", "AC%", "Likes", "Domain role"), rows) \
        if rows else "_No matching problems._"


def project_ref(project, repo):
    # Link only known repository files; external project URLs were not supplied.
    if project.startswith("Tools/") and (repo / project).is_file():
        return f"[`{project}`](../../{quote(project, safe='/')})"
    return f"`{project}`"


def domain_markdown(domain_id, summary, members, repo):
    domain = DOMAINS[domain_id]
    groups = defaultdict(list)
    for problem, match in members:
        groups[match.subpattern].append((problem, match))
    patterns = tuple(dict.fromkeys((*SUBPATTERNS[domain_id], *sorted(groups))))
    sections = [
        f"# {domain_id} — {domain.title}\n\n[Taxonomy index](README.md)",
        "## Domain Engineering Rationale & Project Mapping\n\n" + domain.rationale
        + "\n\n" + ("\n".join(f"- {project_ref(project, repo)}" for project in domain.projects)
                      if domain.projects else "_No project mapping._"),
        "## Subpattern Summary\n\n" + markdown_table(
            ("Subpattern", "Primary", "Secondary", "Solved", "New & unsolved"),
            [(f"`{pattern}`", primary, len(group) - primary,
              sum(bool(problem["local_solved"]) for problem, _ in group),
              sum(is_new_unsolved(problem) for problem, _ in group))
             for pattern in patterns for group in (groups[pattern],)
             for primary in (sum(match.primary for _, match in group),)]),
        f"## Top 25 Post-2023 Unsolved Gems\n\n"
        f"{summary['post_2023_unsolved']} in this domain (front-end numeric ID > 2750).\n\n"
        + problem_table([(problem, match) for problem, match in members if is_new_unsolved(problem)][:25]),
        "## Canonical Classics\n\n" + problem_table(members[:25]),
        "## Complete Problem Index",
    ]
    for pattern in patterns:
        group = sorted(groups[pattern], key=lambda item: problem_order(item[0]))
        sections.append(f"### {pattern}\n\n" + problem_table(group))
    return "\n\n".join(sections) + "\n"


def readme_markdown(summary, repo):
    project_domains = defaultdict(list)
    overview = []
    for domain_id, domain in DOMAINS.items():
        stats = summary["domains"][domain_id]
        overview.append((f"[{domain_id}]({domain.filename})", domain.title, stats["primary_count"],
                         stats["total"], stats["solved"], stats["post_2023_unsolved"]))
        for project in domain.projects:
            project_domains[project].append(domain_id)
    matrix = [(project_ref(project, repo), *("✓" if domain in project_domains[project] else ""
                                            for domain in DOMAINS if domain != "D99"))
              for project in sorted(project_domains, key=str.casefold)]
    totals = summary["global"]
    return "\n\n".join((
        "# LeetCode Engineering Taxonomy",
        f"{totals['total']} problems · {totals['local_solved']} locally solved · "
        f"{totals['post_2023_unsolved']} post-2023 unsolved (numeric ID > 2750).",
        "## Domain overview",
        markdown_table(("Domain", "Focus", "Primary", "All mapped", "Solved", "New & unsolved"), overview),
        "## Project × Engineering Domain Matrix",
        markdown_table(("Project", *(f"[{domain}]({DOMAINS[domain].filename})"
                                    for domain in DOMAINS if domain != "D99")), matrix),
        "## How to read the scores",
        f"The strongest matching topic tag contributes 6 points (5 for core defaults and 3 for weak tags). "
        f"Distinct bilingual title or statement signals contribute 4 or 3 points respectively, "
        f"Context bonuses separate bitwise and order-statistic windows from generic windows, "
        f"grid traversal from graph traversal, and tree DP from general DP. "
        f"Each directly anchored neighbor adds {ANCHOR_BONUS:g}, capped at {ANCHOR_CAP:g} per subpattern. "
        f"The best subpattern per domain competes for primary (≥ {PRIMARY_THRESHOLD:g}) or secondary "
        f"(≥ {SECONDARY_THRESHOLD:g}, at most two). Rankings combine engineering score and "
        f"log-scaled likes. Domain totals include secondary mappings, so they are not additive.",
    )) + "\n"


def build_archive(root):
    db_path = root / "data" / "leetcode.sqlite"
    with closing(sqlite3.connect(db_path.resolve().as_uri() + "?mode=rw", uri=True)) as db:
        db.row_factory = sqlite3.Row
        with db:
            db.execute("BEGIN IMMEDIATE")
            problems = read_problems(db)
            edges = db.execute("SELECT title_slug, similar_slug FROM problem_similar")
            classified = classify(problems, edges)
            summary, members = summarize(problems, classified)
            rendered = {
                DOMAINS[domain].filename: domain_markdown(
                    domain, summary["domains"][domain], group, root.parent)
                for domain, group in members.items()
            }
            rendered["README.md"] = readme_markdown(summary, root.parent)
            rebuild_tables(db, problems, classified)
    for filename, content in rendered.items():
        write_if_changed(root / "taxonomy" / filename, content)
    write_if_changed(root / "data" / "analytics_summary.json",
                     json.dumps(summary, ensure_ascii=False, indent=2) + "\n")
    return summary


def _fixture_archive(root):
    """Shared offline fixtures for the build and query self-tests."""
    from fetch_leetcode import open_database, write_problem

    rows = (
        ("bitwise-window", "3001", "Smallest Valid Range", "隐式滑窗",
         "", "计算每个子数组的按位或并缩短窗口。", "", False, "Algorithms", "algorithms"),
        ("align-streams", "3002", "Align timestamps", "时间戳对齐",
         "Synchronize independent samples.", "", "", False, "Algorithms", "algorithms"),
        ("weighted-ratios", "399", "Evaluate Division", "除法求值",
         "Answer ratio queries over equations and variables.", "", "union-find", True, "Algorithms", "algorithms"),
        ("convex-hull", "587", "Erect the Fence", "安装栅栏",
         "Find the convex hull of the points.", "", "geometry", True, "Algorithms", "algorithms"),
        ("cooldown-fsm", "309", "Best Time to Buy and Sell Stock with Cooldown", "股票冷却期",
         "A cooldown is required after selling stock.", "", "dynamic-programming", True, "Algorithms", "algorithms"),
        ("shipping-capacity", "1011", "Ship Packages Within D Days", "运送包裹",
         "Find the minimum feasible capacity.", "", "binary-search", False, "Algorithms", "algorithms"),
        ("versioned-values", "981", "Versioned Values", "版本化键值",
         "Build a TimeMap that restores a previous key-value using timestamps.", "",
         "", False, "Algorithms", "algorithms"),
        ("fenwick", "315", "Count of Smaller Numbers After Self", "右侧较小元素",
         "Track order statistics in a Fenwick tree.", "", "binary-indexed-tree", True, "Algorithms", "algorithms"),
        ("duplicate", "1044", "Longest Duplicate Substring", "最长重复子串",
         "Compare substrings using a rolling hash.", "", "rolling-hash", False, "Algorithms", "algorithms"),
        ("warehouse", "3700", "Warehouse SQL", "库存",
         "Return rows using an SQL query.", "", "", False, "Database", "non_algorithms"),
        ("generic", "5", "Hello", "你好",
         "Return the greeting.", "", "", False, "Algorithms", "algorithms"),
        ("scheduler-anchor", "621", "Task Scheduler", "任务调度",
         "Schedule jobs with a mandatory gap.", "", "scheduling", False, "Algorithms", "algorithms"),
        ("scheduler-followup", "LCR 100", "Debounce", "去抖",
         "Process successive inputs.", "", "", False, "Algorithms", "cn_special"),
        ("two-hop", "LCR 101", "Recovery Phase", "恢复阶段",
         "Process successive inputs.", "", "", False, "Algorithms", "cn_special"),
    )
    edges = {"scheduler-followup": ["scheduler-anchor"], "two-hop": ["scheduler-followup"],
             "weighted-ratios": ["convex-hull"]}
    with closing(open_database(root)) as db, db:
        for slug, frontend, title, zh, en, body_zh, tag, solved, category, bucket in rows:
            numeric = int(frontend) if frontend.isascii() and frontend.isdecimal() else None
            relative = f"fixtures/{frontend}_{slug}.md"
            write_problem(db, {
                "title_slug": slug, "frontend_id": frontend, "numeric_id": numeric,
                "title": title, "translated_title": zh, "difficulty": "Medium",
                "category_title": category, "source_bucket": bucket,
                "ac_rate": 49.5, "likes": 33, "local_solved": int(solved), "md_rel_path": relative,
                "content_md": en, "translated_content_md": body_zh,
                "tags_json": json.dumps([{"slug": tag, "name": tag.replace("-", " ")}] if tag else []),
                "similar_json": json.dumps([{"titleSlug": target} for target in edges.get(slug, [])]),
            })
            write_if_changed(root / "problems" / relative, f"# {title}\n")
        # Exercise search text sourced only from normalized official tags.
        db.execute("UPDATE problem_tags SET tag_translated_name = '滚动哈希'"
                   " WHERE title_slug = 'duplicate'")


def self_test():
    from tempfile import TemporaryDirectory
    import unittest
    from urllib.parse import unquote

    class BuildTests(unittest.TestCase):
        def setUp(self):
            temp = TemporaryDirectory()
            self.addCleanup(temp.cleanup)
            self.root = Path(temp.name) / "EngineeringArchive"
            _fixture_archive(self.root)
            self.summary = build_archive(self.root)

        def test_domain_coverage_implicit_signals_and_one_hop(self):
            db_file = self.root / "data/leetcode.sqlite"
            with closing(sqlite3.connect(db_file)) as db:
                result = {slug: (domain, subpattern) for slug, domain, subpattern in db.execute(
                    "SELECT title_slug, domain_id, subpattern FROM problem_engineering_map WHERE is_primary")}
                self.assertEqual(set(DOMAINS), {domain for domain, _ in result.values()})
                self.assertEqual(set(result), {slug for slug, in db.execute("SELECT title_slug FROM problems")})
                self.assertEqual(result["bitwise-window"], ("D01", "swag_semigroup_and_bitwise_window"))
                self.assertEqual(result["warehouse"], ("D99", "database"))
                self.assertEqual(result["generic"], ("D99", GENERAL))
                self.assertEqual(result["two-hop"], ("D99", GENERAL))
                row = db.execute(
                    "SELECT score, matched_signals FROM problem_engineering_map "
                    "WHERE title_slug='scheduler-followup' AND is_primary").fetchone()
                self.assertEqual(result["scheduler-followup"], ("D02", "scheduling_cooldown_and_debounce"))
                self.assertEqual(row[0], 5.25)
                self.assertIn({"source": "similar", "signal": "scheduler-anchor", "weight": 1.25},
                              json.loads(row[1]))
                self.assertIsNotNone(db.execute(
                    "SELECT 1 FROM problem_engineering_map WHERE title_slug='bitwise-window'"
                    " AND domain_id='D07' AND NOT is_primary").fetchone())
                self.assertFalse(db.execute(
                    "SELECT 1 FROM problem_engineering_map GROUP BY title_slug "
                    "HAVING count(*)>3 OR sum(is_primary)<>1").fetchall())

        def test_exports_links_and_analytics(self):
            taxonomy = self.root / "taxonomy"
            md_files = list(taxonomy.glob("*.md"))
            self.assertEqual({path.name for path in md_files},
                             {"README.md", *(domain.filename for domain in DOMAINS.values())})
            for path in md_files:
                content = path.read_text(encoding="utf-8")
                for link in re.findall(r"\]\(([^)]+)\)", content):
                    self.assertTrue((path.parent / unquote(link)).is_file(), (path.name, link))
                if path.name != "README.md":
                    for heading in ("Project Mapping", "Subpattern Summary", "Top 25 Post-2023 Unsolved Gems",
                                    "Canonical Classics", "Complete Problem Index"):
                        self.assertIn(heading, content)
            overview = (taxonomy / "README.md").read_text(encoding="utf-8")
            self.assertIn("Project × Engineering Domain Matrix", overview)
            domain_page = (taxonomy / DOMAINS["D02"].filename).read_text(encoding="utf-8")
            self.assertIn("LCR%20100_scheduler-followup.md", domain_page)
            summary = json.loads((self.root / "data/analytics_summary.json").read_text(encoding="utf-8"))
            self.assertEqual(summary, self.summary)
            self.assertEqual(summary["global"]["total"], 14)
            self.assertEqual(summary["global"]["post_2023_unsolved"], 3)
            self.assertEqual(summary["domains"]["D07"]["post_2023_unsolved"], 1)
            self.assertIn("bitwise-window", {item["title_slug"] for item in summary["implicit_gem_candidates"]})
            for domain in summary["domains"].values():
                self.assertEqual(domain["total"], sum(domain["subpattern_counts"].values()))
                self.assertEqual(domain["total"], domain["solved"] + domain["unsolved"])

        def test_legacy_lcci_bucket_still_uses_algorithm_rules(self):
            legacy = {"source_bucket": "non_algorithms", "category_title": "LCCI", "tags": [],
                      "translated_title": "", "content_md": "", "translated_content_md": ""}
            matches = classify({"specific": dict(legacy, title="Convex Hull"),
                                "generic": dict(legacy, title="Unclassified Puzzle")}, [])
            self.assertEqual(matches["specific"][0].domain, "D04")
            self.assertEqual((matches["generic"][0].domain, matches["generic"][0].subpattern),
                             ("D99", GENERAL))

        @staticmethod
        def classify_example(tags=(), title="Example", statement="", translated="",
                             category="Algorithms", bucket="algorithms"):
            problem = {"tags": [{"slug": tag} for tag in tags], "title": title,
                       "content_md": statement, "translated_content_md": translated,
                       "translated_title": "", "category_title": category, "source_bucket": bucket}
            return classify({"example": problem}, [])["example"]

        def test_core_topic_tags_clear_primary_threshold(self):
            core = {
                "D01": "sliding-window monotonic-queue monotonic-stack prefix-sum data-stream",
                "D02": "sweep-line line-sweep difference-array",
                "D03": "graph shortest-path union-find minimum-spanning-tree topological-sort "
                       "biconnected-component strongly-connected-component eulerian-circuit "
                       "tree binary-tree binary-search-tree dp-on-trees",
                "D04": "geometry matrix",
                "D05": "dynamic-programming memoization knapsack-problem trie string-matching "
                       "suffix-array bracket-sequences",
                "D06": "binary-search greedy randomized probability-and-statistics reservoir-sampling "
                       "rejection-sampling minimax-algorithm",
                "D07": "bit-manipulation bitmask design heap-priority-queue queue doubly-linked-list iterator",
                "D08": "segment-tree binary-indexed-tree ordered-set range-minimum-maximum-query",
                "D09": "math number-theory combinatorics rolling-hash matrix-exponentiation game-theory",
            }
            for domain, tags in core.items():
                for tag in tags.split():
                    with self.subTest(domain=domain, tag=tag):
                        self.assertEqual(self.classify_example([tag])[0].domain, domain)

        def test_contexts_disambiguate_competing_tags(self):
            cases = (
                (("two-pointers", "linked-list"), "", "", "D99", GENERAL),
                (("two-pointers",), "", "Return a qualifying subarray.",
                 "D01", "variable_sliding_window_and_two_pointers"),
                (("graph", "matrix", "breadth-first-search"), "Flood Fill", "Visit adjacent cells in the grid.",
                 "D04", "grid_connected_components_and_vision_floodfill"),
                (("graph", "matrix", "depth-first-search"), "Connected Graph", "The input is an adjacency matrix.",
                 "D03", "mst_bridges_articulation_and_topology"),
                (("tree", "dynamic-programming", "dp-on-trees"), "", "",
                 "D03", "tree_hierarchy_lca_and_graph_dp"),
                (("sorting", "prefix-sum"), "Days Without Meetings", "",
                 "D02", "interval_merge_intersect_and_cover"),
                (("two-pointers",), "Aggregate Two Time Series", "", "D02", "k_way_merge_and_timestamp_sync"),
                (("prefix-sum",), "", "Decrement the value at each index in the range [l, r].",
                 "D02", "sweep_line_and_difference_array"),
                (("greedy",), "", "Add coins so that every integer in the range is obtainable.",
                 "D06", "greedy_allocation_and_load_balancing"),
                (("sliding-window", "bit-manipulation"), "Shortest Subarray",
                 "Compute the bitwise \x60OR\x60 of all its elements.", "D01", "swag_semigroup_and_bitwise_window"),
                (("bit-manipulation", "sparse-table"), "", "Minimize |func(arr, l, r) - target|.",
                 "D01", "swag_semigroup_and_bitwise_window"),
                (("sliding-window", "heap-priority-queue"), "Find X-Sum of All K-Long Subarrays", "",
                 "D01", "sliding_median_and_top_k"),
                (("sliding-window",), "Shortest Sliding Subarray",
                 "Consider a sliding window. Return the xth smallest integer.",
                 "D01", "sliding_median_and_top_k"),
            )
            for tags, title, text, domain, subpattern in cases:
                with self.subTest(tags=tags, title=title):
                    match = self.classify_example(tags, title, text)[0]
                    self.assertEqual((match.domain, match.subpattern), (domain, subpattern))
            zh = self.classify_example(["sliding-window", "prefix-sum"], translated="找出子数组按位与的结果。")
            self.assertEqual(zh[0].subpattern, "swag_semigroup_and_bitwise_window")
            maximum = self.classify_example(
                ["sliding-window", "monotonic-queue", "range-minimum-maximum-query"], "Sliding Window Maximum")
            self.assertEqual((maximum[0].domain, maximum[0].subpattern), ("D01", "monotonic_deque_and_stack"))
            self.assertIn("D08", {match.domain for match in maximum[1:]})
            bitmask_dp = self.classify_example(["dynamic-programming", "bitmask"])
            self.assertEqual({match.domain for match in bitmask_dp}, {"D05", "D07"})
            concurrency = self.classify_example(["design", "queue"], category="Concurrency", bucket="non_algorithms")
            self.assertEqual((concurrency[0].domain, concurrency[0].subpattern), ("D99", "concurrency"))

        def test_rebuild_fts_and_idempotency(self):
            db_path = self.root / "data/leetcode.sqlite"
            pages = {path: path.stat().st_mtime_ns for path in (self.root / "taxonomy").glob("*.md")}
            with closing(sqlite3.connect(db_path)) as db, db:
                self.assertEqual(db.execute("SELECT count(*) FROM problems_fts").fetchone()[0], 14)
                self.assertEqual(db.execute("SELECT title_slug FROM problems_fts WHERE problems_fts MATCH ?",
                                            ('"' + fts_text("按位或") + '"',)).fetchone()[0], "bitwise-window")
                db.execute("INSERT INTO problems_fts(title_slug, title) VALUES ('stale', 'obsolete')")
            self.assertEqual(build_archive(self.root), self.summary)
            with closing(sqlite3.connect(db_path)) as db:
                self.assertEqual(db.execute("SELECT count(*) FROM problems_fts").fetchone()[0], 14)
                self.assertEqual(db.execute("PRAGMA integrity_check").fetchone()[0], "ok")
            self.assertEqual(pages, {path: path.stat().st_mtime_ns for path in pages})

    suite = unittest.defaultTestLoader.loadTestsFromTestCase(BuildTests)
    return int(not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful())


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive-root", type=Path, default=ARCHIVE_ROOT,
                        help="archive directory containing data/leetcode.sqlite")
    parser.add_argument("--self-test", action="store_true", help="use an isolated temporary archive")
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test()
    try:
        summary = build_archive(args.archive_root)
    except (sqlite3.Error, ValueError, OSError) as error:
        print(f"build_archive: {error}", file=sys.stderr)
        return 1
    print(f"Classified {summary['global']['total']} problems; rebuilt FTS5 and wrote 11 taxonomy pages.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
