# LeetCode Engineering Taxonomy

3732 problems · 1532 locally solved · 1111 post-2023 unsolved (numeric ID > 2750).

## Domain overview

| Domain | Focus | Primary | All mapped | Solved | New & unsolved |
| --- | --- | --- | --- | --- | --- |
| [D01](01_streaming_and_sliding_window.md) | 实时流式信号处理、SWAG 双栈与滑窗原语 | 443 | 553 | 231 | 214 |
| [D02](02_intervals_timestamps_and_sync.md) | 时间戳对齐、区间合并、扫描线与防抖切分 | 116 | 138 | 65 | 40 |
| [D03](03_graphs_slam_and_calibration.md) | 多相机外参链、位姿图、标定拓扑与 SLAM 图论 | 432 | 543 | 226 | 109 |
| [D04](04_geometry_vision_and_spatial.md) | 2D/3D 几何、凸包/凹包、角点聚类与空间索引 | 266 | 319 | 142 | 78 |
| [D05](05_sequence_fsm_and_decoding.md) | 手势/语音序列切分、在线状态机、模板匹配与滞回 DP | 450 | 785 | 313 | 245 |
| [D06](06_threshold_search_and_opt.md) | 阈值二分、参数灵敏度优化、数据切分与统计采样 | 393 | 742 | 344 | 227 |
| [D07](07_edge_systems_bits_and_cache.md) | 端侧低功耗位运算、缓存/环形缓冲、协议编解码与时间旅行 KV | 304 | 636 | 271 | 171 |
| [D08](08_dynamic_range_queries.md) | 线段树、树状数组、ST 表与海量波形/标注动态区间查询 | 50 | 123 | 42 | 60 |
| [D09](09_math_invariants_and_hashing.md) | 滚动哈希、周期检测、矩阵递推与数值/概率原语 | 378 | 735 | 293 | 248 |
| [D99](99_non_algorithms_and_general.md) | 非算法题与通用思维、构造及模拟 | 900 | 900 | 327 | 289 |

## Project × Engineering Domain Matrix

| Project | [D01](01_streaming_and_sliding_window.md) | [D02](02_intervals_timestamps_and_sync.md) | [D03](03_graphs_slam_and_calibration.md) | [D04](04_geometry_vision_and_spatial.md) | [D05](05_sequence_fsm_and_decoding.md) | [D06](06_threshold_search_and_opt.md) | [D07](07_edge_systems_bits_and_cache.md) | [D08](08_dynamic_range_queries.md) | [D09](09_math_invariants_and_hashing.md) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `2D/3D Convex & Concave Hull` |  |  |  | ✓ |  |  |  |  |  |
| `AR Glasses Streaming Gesture TCN` | ✓ |  |  |  |  |  |  |  |  |
| `Binocular Optical Alignment` |  |  | ✓ |  |  |  |  |  |  |
| `BLE / Packet Stream Protocol Parsing` |  |  |  |  |  |  | ✓ |  |  |
| `BLE Reconnect Gap Merge` |  | ✓ |  |  |  |  |  |  |  |
| `Calibration Board Skew Analysis` |  |  |  | ✓ |  |  |  |  |  |
| `Calibration Sensitivity Simulation` |  |  |  |  |  | ✓ |  |  |  |
| `DTW Template Alignment` |  |  |  |  | ✓ |  |  |  |  |
| `Dual-Device EMG Sync` |  | ✓ |  |  |  |  |  |  |  |
| `Edge Inference Runtime (ncnn)` |  |  |  |  |  |  | ✓ |  |  |
| `Edge Keyword Spotting (KWS)` |  |  |  |  | ✓ |  |  |  |  |
| `EMG & Silent-Speech Segmentation` |  |  |  |  | ✓ |  |  |  |  |
| `Eye Tracking & OST Geometry` |  |  |  | ✓ |  |  |  |  |  |
| `Hand-Eye Calibration` |  |  | ✓ |  |  |  |  |  |  |
| `IMU Orientation Fusion (VQF)` |  |  |  |  |  |  |  |  | ✓ |
| `Label QA & Segmentation` |  | ✓ |  |  |  |  |  |  |  |
| `Large-Scale Offline Waveform Indexing` |  |  |  |  |  |  |  | ✓ |  |
| `LOSO Dataset Balancing & QA Gates` |  |  |  |  |  | ✓ |  |  |  |
| `Micro-Gesture Sequence Decoding` |  |  |  |  | ✓ |  |  |  |  |
| `Multi-Camera Kalibr Calibration (igraph)` |  |  | ✓ |  |  |  |  |  |  |
| `Multi-Channel EMG Envelope` | ✓ |  |  |  |  |  |  |  |  |
| `Multi-Exposure Corner Extraction` |  |  |  | ✓ |  |  |  |  |  |
| `Multi-Sensor Timestamp Alignment` |  | ✓ |  |  |  |  |  |  |  |
| `Offline Waveform Annotation Tool` |  | ✓ |  |  |  |  |  |  |  |
| `Optical Alignment Threshold Analysis` |  |  |  |  |  | ✓ |  |  |  |
| `PPG Periodicity Detection` |  |  |  |  |  |  |  |  | ✓ |
| `Stereo AprilTag Matching` |  |  |  | ✓ |  |  |  |  |  |
| `Streaming Clip Deduplication` |  |  |  |  |  |  |  |  | ✓ |
| [`Tools/BIT.py`](../../Tools/BIT.py) |  |  |  |  |  |  |  | ✓ |  |
| [`Tools/FenwickTree.py`](../../Tools/FenwickTree.py) |  |  |  |  |  |  |  | ✓ |  |
| [`Tools/manachers.py`](../../Tools/manachers.py) |  |  |  |  |  |  |  |  | ✓ |
| [`Tools/SegmentTree.py`](../../Tools/SegmentTree.py) |  |  |  |  |  |  |  | ✓ |  |
| [`Tools/z-Algorithm.py`](../../Tools/z-Algorithm.py) |  |  |  |  |  |  |  |  | ✓ |
| `Ultra-Low-Power Edge Firmware` |  |  |  |  |  |  | ✓ |  |  |
| `VIO / SLAM Pose Graph (Kimera-VIO / Basalt)` |  |  | ✓ |  |  |  |  |  |  |
| `Wearable Gesture FSM & Hysteresis` |  |  |  |  | ✓ |  |  |  |  |
| `Wearable IMU Micro-Gesture (Sliding Twist / SWAG)` | ✓ |  |  |  |  |  |  |  |  |
| `Wearable PPG Heart-Rate Filtering` | ✓ |  |  |  |  |  |  |  |  |

## How to read the scores

The strongest matching topic tag contributes 6 points (5 for core defaults and 3 for weak tags). Distinct bilingual title or statement signals contribute 4 or 3 points respectively, Context bonuses separate bitwise and order-statistic windows from generic windows, grid traversal from graph traversal, and tree DP from general DP. Each directly anchored neighbor adds 1.25, capped at 2.5 per subpattern. The best subpattern per domain competes for primary (≥ 5) or secondary (≥ 4, at most two). Rankings combine engineering score and log-scaled likes. Domain totals include secondary mappings, so they are not additive.
