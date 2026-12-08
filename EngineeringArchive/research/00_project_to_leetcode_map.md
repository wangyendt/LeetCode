# 典型 XR / 传感 / 标定 / SLAM 工程场景 × LeetCode 算法原语全景映射图

本文将 **7 条典型端侧与感知算法研发主线** 中反复遇到的工程瓶颈（包含显式算法问题与隐式同构问题）精确映射到离线 LeetCode 题库。每道题均标注了本地仓库状态（`已刷` / `未刷` / `2023+新题`），可直接点击本地离线双语题面查阅。

---

## 总览矩阵：工程场景 × 核心算法原语

| 工程场景 | 核心工程痛点 | 对应工程域 | 最具启发性的代表题（点击直达本地题面） |
|---|---|---|---|
| **1. 穿戴 IMU 微手势实时处理**<br>Watch / Wristband IMU Pipeline | 高频 IMU 四元数实时滑窗最大净旋角 & 摆幅、SWAG 双栈聚合、防误触 | D01, D05 | [#239](../problems/algorithms/0001-0499/0239_sliding-window-maximum.md), [#1438](../problems/algorithms/1000-1499/1438_longest-continuous-subarray-with-absolute-diff-less-than-or-equal-to-limit.md), [#3097](../problems/algorithms/3000-3499/3097_shortest-subarray-with-or-at-least-k-ii.md), [#3171](../problems/algorithms/3000-3499/3171_find-subarray-with-bitwise-or-closest-to-k.md), [#3578](../problems/algorithms/3500-3999/3578_count-partitions-with-max-min-difference-at-most-k.md) |
| **2. AR 眼镜流式交互与轻量 TCN**<br>Low-Power Streaming Gesture & Audio | 镜腿前后滑/轻单击因果推理、极低端侧算力预算、日常负样本均衡、交互节拍状态机 | D01, D05, D06, D07 | [#309](../problems/algorithms/0001-0499/0309_best-time-to-buy-and-sell-stock-with-cooldown.md), [#714](../problems/algorithms/0500-0999/0714_best-time-to-buy-and-sell-stock-with-transaction-fee.md), [#382](../problems/algorithms/0001-0499/0382_linked-list-random-node.md), [#528](../problems/algorithms/0500-0999/0528_random-pick-with-weight.md), [#3165](../problems/algorithms/3000-3499/3165_maximum-sum-of-subsequence-with-non-adjacent-elements.md) |
| **3. 多通道 EMG 腕带与无声语音**<br>Multi-Channel EMG & Silent Speech | 多通道肌电包络滑窗、双设备采样率对齐、动作边界最优切分、多模式词/手势序列解码 | D01, D02, D05, D08 | [#3013](../problems/algorithms/3000-3499/3013_divide-an-array-into-subarrays-with-minimum-cost-ii.md), [#3321](../problems/algorithms/3000-3499/3321_find-x-sum-of-all-k-long-subarrays-ii.md), [#3500](../problems/algorithms/3500-3999/3500_minimum-cost-to-divide-array-into-subarrays.md), [#3292](../problems/algorithms/3000-3499/3292_minimum-number-of-valid-strings-to-form-target-ii.md), [#2977](../problems/algorithms/2500-2999/2977_minimum-cost-to-convert-string-ii.md) |
| **4. 多相机/IMU 标定与光学对齐**<br>Multi-Camera Kalibr & Binocular Alignment | `igraph` 外参传递链、闭环矛盾检测、脆弱工位识别、双目对齐阈值灵敏度、多曝光角点融合、凹包/FOV | D03, D04, D06 | [#399](../problems/algorithms/0001-0499/0399_evaluate-division.md), [#1192](../problems/algorithms/1000-1499/1192_critical-connections-in-a-network.md), [#1489](../problems/algorithms/1000-1499/1489_find-critical-and-pseudo-critical-edges-in-minimum-spanning-tree.md), [#3123](../problems/algorithms/3000-3499/3123_find-edges-in-shortest-paths.md), [#3600](../problems/algorithms/3500-3999/3600_maximize-spanning-tree-stability-with-upgrades.md), [#3454](../problems/algorithms/3000-3499/3454_separate-squares-ii.md) |
| **5. SLAM / VIO 与手眼标定**<br>Kimera-VIO / Basalt / Hand-Eye | 位姿图最短链与回环捷径坍缩、关键帧滑窗边缘化、历史状态时间戳回溯、树形层次坐标变换 | D03, D07, D08 | [#2642](../problems/algorithms/2500-2999/2642_design-graph-with-shortest-path-calculator.md), [#3244](../problems/algorithms/3000-3499/3244_shortest-distance-after-road-addition-queries-ii.md), [#3108](../problems/algorithms/3000-3499/3108_minimum-cost-walk-in-weighted-graph.md), [#981](../problems/algorithms/0500-0999/0981_time-based-key-value-store.md), [#1146](../problems/algorithms/1000-1499/1146_snapshot-array.md) |
| **6. 穿戴 PPG 心率与多设备 BLE 采集**<br>PPG Artifact Removal & BLE Streaming | 运动伪影抑制（滑窗中位数/截尾均值）、动态波峰查询、周期自相似检测、BLE 断联乱序补包修正 | D01, D02, D08, D09 | [#480](../problems/algorithms/0001-0499/0480_sliding-window-median.md), [#1825](../problems/algorithms/1500-1999/1825_finding-mk-average.md), [#2034](../problems/algorithms/2000-2499/2034_stock-price-fluctuation.md), [#3187](../problems/algorithms/3000-3499/3187_peaks-in-array.md), [#3357](../problems/algorithms/3000-3499/3357_minimize-the-maximum-adjacent-element-difference.md), [#1044](../problems/algorithms/1000-1499/1044_longest-duplicate-substring.md) |
| **7. 离线波形浏览、标注质检与时间同步**<br>Offline Annotation & Timestamp Sync | 标注区间合并/冲突消解、最大连续干净负样本段定位、多传感器时间轴同步与离线高频统计 | D02, D08 | [#56](../problems/algorithms/0001-0499/0056_merge-intervals.md), [#435](../problems/algorithms/0001-0499/0435_non-overlapping-intervals.md), [#2276](../problems/algorithms/2000-2499/2276_count-integers-in-intervals.md), [#3161](../problems/algorithms/3000-3499/3161_block-placement-queries.md), [#3414](../problems/algorithms/3000-3499/3414_maximum-score-of-non-overlapping-intervals.md), [#3440](../problems/algorithms/3000-3499/3440_reschedule-meetings-for-maximum-free-time-ii.md) |

---

## 分场景深度拆解与「隐式迁移」指引

### 1. 穿戴 IMU 微手势实时处理

典型需求是在固定帧长滑窗（如 1.5s @ 100Hz = 150 帧）内，以 $O(1)$ 均摊开销实时输出绕某轴的**无序摆幅** $\max(\theta) - \min(\theta)$ 与**有序最大单向净旋角** $\max_{l \le i < j \le r} (\theta_j - \theta_i)$。

- **从多单调队列再往前跨一步 = SWAG（Two-Stack Sliding Window Aggregation）**：
  只要聚合操作满足**结合律（半群）**，不必有逆元也不必有单调性，都可以用双栈做到严格均摊 $O(1)$ 入队/出队/查询。
  - 例如可以直接把每帧相对四元数 $\Delta q_t$（甚至 $SE(3)$ 变换矩阵或 $(min, max, best\_profit)$ 三元组）放进 SWAG 双栈里，消除长时浮点累加漂移，且无需任何逆运算去踢出窗尾。
- **推荐优先刷的未刷题**：
  - [3097. 或值至少为 K 的最短子数组 II](../problems/algorithms/3000-3499/3097_shortest-subarray-with-or-at-least-k-ii.md)（`2023+新题` `Medium`）：SWAG 双栈滑窗的教科书练手题。
  - [3171. 找到按位或最接近 K 的子数组](../problems/algorithms/3000-3499/3171_find-subarray-with-bitwise-or-closest-to-k.md)（`2023+新题` `Hard`）：SWAG + 单调逼近，演示半群窗口如何处理“最接近目标阈值”。
  - [3578. 统计极差最大为 K 的分割方式数](../problems/algorithms/3500-3999/3578_count-partitions-with-max-min-difference-at-most-k.md)（`2023+新题` `Medium`）：`minDeque/maxDeque` 极差窗口 + 滑窗 DP——直接对应“把 IMU 连续流切成若干稳定静止/动作段”。
  - [862. 和至少为 K 的最短子数组](../problems/algorithms/0500-0999/0862_shortest-subarray-with-sum-at-least-k.md)（`未刷经典` `Hard`）：带负增量信号（如角速度正反抖动）的前缀和单调队列，是有序净增量滑窗的同构对偶题。

### 2. AR 眼镜流式交互与轻量因果 TCN

端侧交互常见的三大痛点：(a) 极低算力预算下的实时因果推理与手势节拍状态机；(b) 镜腿前后滑/轻单击在边界置信度处偶发漏检、连发或反向（涉及阈值滞回与冷却期）；(c) 长时日常/走路负样本采集与正负样本均衡。

- **隐式算法映射**：
  1. **滞回触发器 + 不应期 = 股票含冷冻期/手续费状态机 DP**：
     - [309. 买卖股票的最佳时机含冷冻期](../problems/algorithms/0001-0499/0309_best-time-to-buy-and-sell-stock-with-cooldown.md)（`未刷`）与 [714. 买卖股票的最佳时机含手续费](../problems/algorithms/0500-0999/0714_best-time-to-buy-and-sell-stock-with-transaction-fee.md)（`未刷`）：把“买入→持有→卖出→冷却”翻译成“触发门限→动作进行→事件上报→防抖不应期”，手续费就是误报惩罚 $\lambda$。在离线自动标定最优检测阈值/后处理参数时可直接做全局最优解码。
  2. **无限日常流负样本均匀/分层采样 = 蓄水池采样 & 权重前缀二分**：
     - [382. 链表随机节点](../problems/algorithms/0001-0499/0382_linked-list-random-node.md)（`未刷`）：在不知道总录制时长的前提下，在线 $O(1)$ 内存维持严格无偏的日常负样本蓄水池。
     - [528. 按权重随机选择](../problems/algorithms/0500-0999/0528_random-pick-with-weight.md)（`未刷`）：按困难负样本（如走路、扶镜、说话）的权重动态构造确定性训练采样器。
  3. **单帧修正后 $O(\log N)$ 重算最优不冲突事件 = 动态 DP 线段树**：
     - [3165. 不包含相邻元素的子序列的最大和](../problems/algorithms/3000-3499/3165_maximum-sum-of-subsequence-with-non-adjacent-elements.md)（`2023+新题` `Hard`）：每个线段树节点维护 $2\times 2$ 状态转移矩阵，修改单帧打分无需全序列重跑 NMS/DP。

### 3. 多通道 EMG 腕带、手部重建与无声语音

涉及多通道高采样率波形、FFT/STFT 频域特征、跨设备采样率对齐，以及连续肌电/语音信号的动作切分与词序列解码。

- **隐式算法映射**：
  1. **滑窗 Top-K 能量通道 / 截尾鲁棒特征**：
     - [3013. 将数组分成最小总代价的子数组 II](../problems/algorithms/3000-3499/3013_divide-an-array-into-subarrays-with-minimum-cost-ii.md)（`2023+新题` `Hard`）与 [3321. 计算子数组的 x-sum II](../problems/algorithms/3000-3499/3321_find-x-sum-of-all-k-long-subarrays-ii.md)（`2023+新题` `Hard`）：双有序集合实时维护滑窗内“前 $k$ 强/前 $k$ 频”元素之和（$O(N \log W)$），适用于多通道 EMG 动态挑选主导激活通道或频谱 Top-K 能量跟踪。
     - [3505. 使 K 个子数组内元素相等的最少操作数](../problems/algorithms/3500-3999/3505_minimum-operations-to-make-elements-within-k-subarrays-equal.md)（`2023+新题` `Hard`）：把“滑窗中位数 $L_1$ 残差计算”与“分段 DP”合二为一——本质就是**将带脉冲噪声的传感器序列用 $K$ 段阶跃平台做 $L_1$ 鲁棒分段拟合**。
  2. **连续手势/无声语音的词典切分与音素编辑代价**：
     - [3292. 形成目标字符串需要的最少字符串数 II](../problems/algorithms/3000-3499/3292_minimum-number-of-valid-strings-to-form-target-ii.md)（`2023+新题` `Hard`）：AC 自动机 / KMP + 跳跃贪心，多前缀模板匹配下的最小分段解码。
     - [2977. 转换字符串的最小成本 II](../problems/algorithms/2500-2999/2977_minimum-cost-to-convert-string-ii.md)（`2023+新题` `Hard`）：Trie + Floyd 最短转换代价 + 分段 DP，对应允许子序列/音素混淆矩阵时的最优语音/手势序列对齐。

### 4. 多相机/IMU 标定与双目光学对齐

在基于 `Kalibr` / `igraph` 的多目产线标定与光学对齐流程中，详见专题报告 [03_calibration_and_slam_graphs.md](03_calibration_and_slam_graphs.md)，核心必看：

- **外参传递与闭环检验**：[#399 除法求值](../problems/algorithms/0001-0499/0399_evaluate-division.md)（`未刷`，带权并查集灵魂题，把实数乘法换成 $SE(3)$ 变换即多相机外参传递）。
- **工位升级最大化标定树瓶颈稳定性**：[#3600 升级后最大生成树稳定性](../problems/algorithms/3500-3999/3600_maximize-spanning-tree-stability-with-upgrades.md)（`2023+新题` `Hard`）。
- **定位所有位于最优外参链上的关键相机对**：[#3123 最短路径中的边](../problems/algorithms/3000-3499/3123_find-edges-in-shortest-paths.md)（`2023+新题` `Hard`）+ [#1489 MST 关键边与伪关键边](../problems/algorithms/1000-1499/1489_find-critical-and-pseudo-critical-edges-in-minimum-spanning-tree.md)（`已刷`）+ [#1192 关键连接/割边](../problems/algorithms/1000-1499/1192_critical-connections-in-a-network.md)（`已刷`）。
- **2D 视场/矩形并面积精确计算与均衡分割**：[#3454 分割正方形 II](../problems/algorithms/3000-3499/3454_separate-squares-ii.md)（`2023+新题` `Hard`，扫描线 + 线段树求 2D 覆盖并面积）。

### 5. SLAM / VIO 与手眼标定

- **回环检测后的路径捷径在线坍缩**：[#3244 新增道路查询后的最短距离 II](../problems/algorithms/3000-3499/3244_shortest-distance-after-road-addition-queries-ii.md)（`2023+新题` `Hard`，并查集/跳链在线坍缩新增回环边）。
- **动态增量图最短路径**：[#2642 设计可以求最短路径的图类](../problems/algorithms/2500-2999/2642_design-graph-with-shortest-path-calculator.md)（`已刷`）与 [#3112 访问消失节点的最少时间](../problems/algorithms/3000-3499/3112_minimum-time-to-visit-disappearing-nodes.md)（`2023+新题` `Medium`，关键帧带滑窗过期时间戳的 Dijkstra）。
- **多传感器历史位姿按时间戳精确回溯与版本快照**：[#981 基于时间的键值存储](../problems/algorithms/0500-0999/0981_time-based-key-value-store.md)（`未刷`）与 [#1146 快照数组](../problems/algorithms/1000-1499/1146_snapshot-array.md)（`已刷`）。

### 6. 穿戴 PPG 心率与多设备蓝牙采集

- **运动伪影鲁棒滤波（滑窗中位数 & 截尾均值）**：[#480 滑动窗口中位数](../problems/algorithms/0001-0499/0480_sliding-window-median.md)（`未刷`，双堆 + 懒删除标准模板）与 [#1825 求出 MK 平均值](../problems/algorithms/1500-1999/1825_finding-mk-average.md)（`已刷`，去掉最大/最小 $K$ 个运动尖峰后的实时滑窗均值）。
- **BLE 断联重连后的乱序补包与历史极值修正**：[#2034 股票价格波动](../problems/algorithms/2000-2499/2034_stock-price-fluctuation.md)（`已刷`）——允许覆盖历史时间戳并随时 $O(\log N)$ 返回最新值与全段极值。
- **传感器丢帧/饱和段缺失值插值，最小化最大相邻跳变**：[#3357 最小化相邻元素的最大差值](../problems/algorithms/3000-3499/3357_minimize-the-maximum-adjacent-element-difference.md)（`2023+新题` `Hard`）。
- **动态波峰统计（修改单点后实时查询区间波峰数）**：[#3187 数组中的峰值](../problems/algorithms/3000-3499/3187_peaks-in-array.md)（`2023+新题` `Hard`，树状数组动态维护局部极大值个数，直接对应实时 PPG/ECG 心拍检出）。

### 7. 离线数据浏览、标注质检与时间轴对齐

- **插入异常事件/脏数据点后，在线查询最长连续干净负样本段**：[#3161 物块放置查询](../problems/algorithms/3000-3499/3161_block-placement-queries.md)（`2023+新题` `Hard`，有序集 + 线段树动态维护最大无障碍区间长度）。
- **在重叠候选检测框中挑出总置信度最高的不重叠动作段**：[#3414 不重叠区间的最大得分](../problems/algorithms/3000-3499/3414_maximum-score-of-non-overlapping-intervals.md)（`2023+新题` `Hard`）与 [#435 无重叠区间](../problems/algorithms/0001-0499/0435_non-overlapping-intervals.md)（`未刷`）。
- **海量离线标注区间动态并集覆盖率统计**：[#2276 统计区间中的整数数目](../problems/algorithms/2000-2499/2276_count-integers-in-intervals.md)（`已刷`，有序区间集合）。
