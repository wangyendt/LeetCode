# LeetCode Engineering Archive（工程导向离线题库与研究知识库）

> 面向 **XR / 穿戴交互 / 实时信号处理（IMU/EMG/PPG/音频）/ 多相机标定 / SLAM-VIO** 工程实践构建的全量离线 LeetCode 知识库。  
> 目标不是“为了刷题而刷题”，而是把算法题抽象为可直接复用进真实工程系统的**数据结构原语、数学不变量与系统设计模式**。

## 1. 本地题库总览

| 指标 | 数值 | 说明 |
|---|---:|---|
| 免费公开题总数 | **3,732** | 来源 `leetcode.cn` 免费公开题，**中英双语题面完整率 100%（0 缺失）** |
| 标准主站编号题（Algorithms） | **3,177** | 编号覆盖 `1` ~ `4137` |
| 中文站专属算法题（CN Special） | **388** | `LCR` 194 + `LCCI 面试题` 109 + `LCP` 82 + `LCS` 3 |
| 非算法独立分桶（Non-Algorithms） | **167** | `Database` 105 + `JavaScript` 37 + `pandas` 15 + `Concurrency` 6 + `Shell` 4 |
| 本地仓库已刷命中 | **1,532** | 与本仓库 `how many problems solved.py`（共 1,563 题，含 31 道会员题）交叉标注 |
| 2023 年停刷后新题（`# > 2750`） | **1,124** | 其中 **1,111 道未刷**，是本次新题雷达的核心挖掘金矿 |

> 注：本地 SQLite 二进制索引库 `EngineeringArchive/data/leetcode.sqlite`（约 64 MB）与个人私密笔记目录 `EngineeringArchive/local_private/` 已加入 `.gitignore`，不提交到公开 Git 仓库；任意机器克隆后运行 `fetch_leetcode.py` 与 `build_archive.py` 即可在 3 分钟内完整重建本地 SQLite 与 FTS5 全文索引。

## 2. 目录结构

```text
EngineeringArchive/
├── README.md                              # 本总导航文档
├── data/
│   ├── problems_index.jsonl               # 轻量全量元数据索引（便于脚本二次分析）
│   ├── analytics_summary.json             # 全库统计、各域 Top 新题与隐式神题候选汇总
│   ├── fetch_state.json                   # 增量抓取状态记录
│   └── leetcode.sqlite                    # [Git ignored] 全量 SQLite + FTS5 全文检索库
├── problems/                              # 3,732 份中英双语离线 Markdown 题面（含标签/提示/相似题/Python3&C++模板）
│   ├── algorithms/                        # 0001-0499/ ~ 4000-4499/
│   ├── cn_special/                        # LCP/, LCR/, LCS/, interview/
│   └── non_algorithms/                    # database/, javascript/, pandas/, concurrency/, shell/
├── taxonomy/                              # 9 大工程领域 + 非算法/通用分桶完整索引
│   ├── README.md                          # 工程分类体系与「工程场景 × 算法原语」总矩阵
│   ├── 01_streaming_and_sliding_window.md # D01: 实时流式信号、SWAG 双栈、单调队列、滑窗分位数 (443 主 / 553 全)
│   ├── 02_intervals_timestamps_and_sync.md# D02: 时间戳对齐、区间合并、扫描线与防抖切分 (116 主 / 138 全)
│   ├── 03_graphs_slam_and_calibration.md  # D03: 多相机外参链、位姿图、标定拓扑与 SLAM 图论 (432 主 / 543 全)
│   ├── 04_geometry_vision_and_spatial.md  # D04: 2D/3D 几何、凸包/凹包、角点聚类与空间索引 (266 主 / 319 全)
│   ├── 05_sequence_fsm_and_decoding.md    # D05: 手势/语音序列切分、在线状态机、模板匹配与滞回 DP (450 主 / 785 全)
│   ├── 06_threshold_search_and_opt.md     # D06: 阈值二分、参数敏感性优化、负载切分与统计采样 (393 主 / 742 全)
│   ├── 07_edge_systems_bits_and_cache.md  # D07: 端侧位运算、缓存/环形缓冲、协议编解码与时间旅行 KV (304 主 / 636 全)
│   ├── 08_dynamic_range_queries.md        # D08: 线段树、树状数组、ST 表与海量波形/标注查询 (50 主 / 123 全)
│   ├── 09_math_invariants_and_hashing.md  # D09: 滚动哈希、周期检测、矩阵递推与数值/概率原语 (378 主 / 735 全)
│   └── 99_non_algorithms_and_general.md   # D99: 167 非算法分桶 + 733 基础实现/模拟/回溯题
├── research/                              # 5 篇工程专题深度研究报告（已脱敏，适合公开分享）
│   ├── 00_project_to_leetcode_map.md      # 7 大典型 XR/感知/标定工程场景 → 显式/隐式高价值题单全景图
│   ├── 01_new_problems_radar_2023_plus.md # 2023+ 停刷后（#2751–#4137）高工程 ROI 新题雷达
│   ├── 02_swag_and_sliding_window_theory.md # 专题一：从单调队列到 SWAG 双栈半群与滑窗统计统一理论（附泛型代码）
│   ├── 03_calibration_and_slam_graphs.md  # 专题二：多相机外参链、光学对齐与 SLAM 位姿图论抽象
│   └── 04_implicit_gems_cross_domain.md   # 专题三：名字看不出、却能直击工程痛点的 15 道「隐式神题」
└── scripts/                               # 零第三方依赖工具链（已在 how many problems solved.py 中安全排除）
    ├── fetch_leetcode.py                  # 全量/增量下载器（支持 --update / --cookie-file）
    ├── build_archive.py                   # 工程分类引擎 + FTS5 索引 + 分类文档生成器
    └── query_archive.py                   # 本地 CLI 快速检索工具
```

## 3. 推荐阅读顺序

1. **先看全局映射**：[00_project_to_leetcode_map.md](research/00_project_to_leetcode_map.md) — 按穿戴微手势、AR 眼镜流式交互、多通道 EMG/无声语音、多相机标定、VIO/SLAM、PPG 心率与离线标注七大工程方向反查最值得学的题目。
2. **快速补齐 2023 年后的新题**：[01_new_problems_radar_2023_plus.md](research/01_new_problems_radar_2023_plus.md) — 从 1,111 道未刷免费新题中提炼的 Tier S / Tier A 高工程价值新题。
3. **深入三大专题抽象**：
   - [02_swag_and_sliding_window_theory.md](research/02_swag_and_sliding_window_theory.md)（时间序列 & 双栈半群统一框架）
   - [03_calibration_and_slam_graphs.md](research/03_calibration_and_slam_graphs.md)（多相机外参链 & SLAM 图论）
   - [04_implicit_gems_cross_domain.md](research/04_implicit_gems_cross_domain.md)（跨领域隐式神题）
4. **按工程领域随时查字典**：进入 [taxonomy/README.md](taxonomy/README.md) 或直接用下方 CLI 检索。

## 4. 本地高频工具命令

```bash
# 查看全库与各工程域统计
python3 EngineeringArchive/scripts/query_archive.py --stats

# 查看 D01（流式/滑窗/SWAG）中 2023+ 未刷 Hard/Medium 新题
python3 EngineeringArchive/scripts/query_archive.py --domain D01 --new-only --unsolved --difficulty Hard --limit 20

# 中英文全文检索（基于 SQLite FTS5，毫秒级响应）
python3 EngineeringArchive/scripts/query_archive.py --search "sliding window bitwise" --limit 15
python3 EngineeringArchive/scripts/query_archive.py --search "最小生成树" --new-only --limit 15

# 按工程场景关键词快速检索（如 swag / calibration / slam / emg / ppg / annotation / ble）
python3 EngineeringArchive/scripts/query_archive.py --project calibration --unsolved --limit 20

# 查找与某道题官方相似的题目及本地已刷状态
python3 EngineeringArchive/scripts/query_archive.py --similar sliding-window-maximum

# 未来周赛出新题后：增量拉取新免费题并刷新分类与 FTS5 索引
python3 EngineeringArchive/scripts/fetch_leetcode.py --update
python3 EngineeringArchive/scripts/build_archive.py

# （可选）后续如需同步线上账号的完整 AC 状态，可将浏览器 Cookie 字符串放入本地未入库文件后运行：
python3 EngineeringArchive/scripts/fetch_leetcode.py --update --cookie-file /path/to/leetcode_cookie.txt
```
