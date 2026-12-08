# 2023+ 停刷后新题雷达（`#2751` ~ `#4137` 高工程 ROI 精选）

自 2023 年中（约题号 `#2750` 附近）以来，LeetCode 免费主站新增了 **1,124 道题**（其中本仓库本地未刷 **1,111 道**）。  
这三年间，LeetCode 周赛 Hard/Medium 出现了非常明显的**工程化与现代数据结构演进趋势**：
1. **SWAG 双栈半群 / LogTrick 位运算滑窗井喷**（`3097`, `3171`, `3209`, `3845`）——直接把滑窗从简单加减推向一般结合律代数结构；
2. **滑窗高阶统计与双有序集模板成熟**（`3013`, `3321`, `3505`, `3134`）——从“滑窗中位数”进化到“滑窗前 $K$ 小之和 / 频率 Top-X 和 / 滑窗 $L_1$ 拟合代价”；
3. **动态维护与半群线段树普及**（`3161`, `3165`, `3187`, `3525`, `3454`）——把“动态波峰”“动态最大无障碍段”“单点修改动态 DP”“2D 矩形并扫描线”变成了标准题型；
4. **现实约束图论升级**（`3600`, `3123`, `3112`, `3244`, `3108`）——MST 瓶颈升级、最短路关键边识别、节点过期 Dijkstra、动态加捷径坍缩。

以下从 1,111 道未刷免费新题中，按**对 XR/DSP/标定/SLAM 工程价值**筛选出 **Tier S（必刷 14 题）** 与 **Tier A（高价值 18 题）**，全部经过本地数据库实核验证。

---

## Tier S：工程回报率最高的 14 道 2023+ 新题（建议优先刷完）

| 题号 | 题目（点击打开本地双语题面） | 难度 | 工程域 | 核心原语 | 工程直接启发 |
|---:|---|---|---|---|---|
| **3097** | [或值至少为 K 的最短子数组 II](../problems/algorithms/3000-3499/3097_shortest-subarray-with-or-at-least-k-ii.md) | Medium | D01 | SWAG 双栈 / 位计数 | 不可逆运算（无减法）如何做 $O(N)$ 滑窗的入门神题 |
| **3171** | [找到按位或最接近 K 的子数组](../problems/algorithms/3000-3499/3171_find-subarray-with-bitwise-or-closest-to-k.md) | Hard | D01 | SWAG / LogTrick | 滑窗半群求最接近目标阈值，比手写多队列更通用 |
| **3209** | [子数组按位与值为 K 的数目](../problems/algorithms/3000-3499/3209_number-of-subarrays-with-and-value-of-k.md) | Hard | D01 | SWAG 三指针 / LogTrick | 双滑窗夹逼精确统计满足半群阈值的连续时间段数 |
| **3845** | [最大子数组异或值](../problems/algorithms/3500-3999/3845_maximum-subarray-xor-with-bounded-range.md) | Hard | D01 | 极差单调队列 + 01-Trie | 有界波动窗口内叠加第二重在线数据结构查询的复合范式 |
| **3578** | [统计极差最大为 K 的分割方式数](../problems/algorithms/3500-3999/3578_count-partitions-with-max-min-difference-at-most-k.md) | Medium | D01 | `min/max` 双单调队列 + DP | IMU/EMG 信号在最大波动幅值约束下的最优时间分段 |
| **3013** | [将数组分成最小总代价的子数组 II](../problems/algorithms/3000-3499/3013_divide-an-array-into-subarrays-with-minimum-cost-ii.md) | Hard | D01 | 双有序集维护滑窗 Top-K 小之和 | 滑窗中位数的直接升级版，多通道特征筛选必备模板 |
| **3321** | [计算子数组的 x-sum II](../problems/algorithms/3000-3499/3321_find-x-sum-of-all-k-long-subarrays-ii.md) | Hard | D01 | 双有序集维护滑窗高频 Top-X | 实时流中跟踪主导频率/主导类别能量和（PPG/EMG/音频） |
| **3505** | [使 K 个子数组内元素相等的最少操作数](../problems/algorithms/3500-3999/3505_minimum-operations-to-make-elements-within-k-subarrays-equal.md) | Hard | D01/D05 | 滑窗中位数 $L_1$ 残差 + 分段 DP | 带脉冲噪声时间序列的 $L_1$ 鲁棒分段阶跃拟合 |
| **3600** | [升级后最大生成树稳定性](../problems/algorithms/3500-3999/3600_maximize-spanning-tree-stability-with-upgrades.md) | Hard | D03/D06 | 二分答案 + 约束 Kruskal MST | **多相机产线标定网**：有限预算升级薄弱工位最大化系统瓶颈稳定性 |
| **3123** | [最短路径中的边](../problems/algorithms/3000-3499/3123_find-edges-in-shortest-paths.md) | Hard | D03 | 双向 Dijkstra | 识别标定/位姿图中所有处于最优外参传递链上的关键边 |
| **3161** | [物块放置查询](../problems/algorithms/3000-3499/3161_block-placement-queries.md) | Hard | D08/D02 | 有序集 + 线段树最大间隙 | 动态插入异常/动作时间戳后实时查最大连续干净静止段 |
| **3165** | [不包含相邻元素的子序列的最大和](../problems/algorithms/3000-3499/3165_maximum-sum-of-subsequence-with-non-adjacent-elements.md) | Hard | D08/D05 | 动态 DP（线段树 $2\times 2$ 矩阵） | 单帧置信度更新后 $O(\log N)$ 重算无冲突最优触发序列 |
| **3187** | [数组中的峰值](../problems/algorithms/3000-3499/3187_peaks-in-array.md) | Hard | D08/D01 | 树状数组动态波峰维护 | 实时波形局部单点修正后的 $O(\log N)$ 区间峰值统计（PPG/IMU） |
| **3454** | [分割正方形 II](../problems/algorithms/3000-3499/3454_separate-squares-ii.md) | Hard | D02/D04 | 扫描线 + 线段树面积并 | 2D 视场/矩形覆盖并面积精确计算与空间均衡分割 |

---

## Tier A：按工程域精选的 18 道高价值 2023+ 新题

### 时间序列、单调结构与在线切分（D01 / D02 / D05）
1. **[2940. 找到 Alice 和 Bob 可以相遇的建筑](../problems/algorithms/2500-2999/2940_find-building-where-alice-and-bob-can-meet.md)**（Hard）— 离线扫描 + 最小堆 / 线段树二分找右侧首个超过双阈值的位置（类似多条件触发首次过阈时刻定位）。
2. **[3134. 找出唯一性数组的中位数](../problems/algorithms/3000-3499/3134_find-the-median-of-the-uniqueness-array.md)**（Hard）— 答案二分 + 滑窗计数，求所有窗口统计量的中位数，思路可迁移至全数据集窗口分布的分位数估计。
3. **[3420. 统计 K 次操作以内得到非递减子数组的数目](../problems/algorithms/3000-3499/3420_count-non-decreasing-subarrays-after-k-operations.md)**（Hard）— 倒序单调栈 + 滑窗代价维护，在容许有限噪声修正预算下求最大单调趋势段。
4. **[3414. 不重叠区间的最大得分](../problems/algorithms/3000-3499/3414_maximum-score-of-non-overlapping-intervals.md)**（Hard）— 带权区间调度 + 字典序追踪，适合离线动作标注非极大抑制（NMS）最优解。
5. **[3440. 重新安排会议得到最多空余时间 II](../problems/algorithms/3000-3499/3440_reschedule-meetings-for-maximum-free-time-ii.md)**（Medium）— 前后缀最大空闲间隙，适合采集排期/任务调度空闲窗口最大化。
6. **[3229. 使数组等于目标数组所需的最少操作次数](../problems/algorithms/3000-3499/3229_minimum-operations-to-make-array-equal-to-target.md)**（Hard）— 差分数组 $L_1$ 能量直觉，衡量两条时间序列在区间偏置校正下的最小编辑代价。
7. **[3500. 将数组分割为子数组的最小代价](../problems/algorithms/3500-3999/3500_minimum-cost-to-divide-array-into-subarrays.md)**（Hard）— 费用提前计算技巧（消除分段数维度），用于连续动作流的全局最优分段 DP。
8. **[3292. 形成目标字符串需要的最少字符串数 II](../problems/algorithms/3000-3499/3292_minimum-number-of-valid-strings-to-form-target-ii.md)**（Hard）— AC 自动机/字符串匹配 + 区间最远跳跃覆盖，用于多模板手势/关键词流解码。
9. **[2977. 转换字符串的最小成本 II](../problems/algorithms/2500-2999/2977_minimum-cost-to-convert-string-ii.md)**（Hard）— Trie + Floyd + 分段 DP，符号混淆代价下的最优序列映射。

### 图论、位姿链、标定拓扑与树查询（D03 / D04）
10. **[3112. 访问消失节点的最少时间](../problems/algorithms/3000-3499/3112_minimum-time-to-visit-disappearing-nodes.md)**（Medium）— 带节点过期时间约束的 Dijkstra（对应滑窗关键帧 / 临时可达传感节点）。
11. **[3244. 新增道路查询后的最短距离 II](../problems/algorithms/3000-3499/3244_shortest-distance-after-road-addition-queries-ii.md)**（Hard）— 在线加回环捷径边并用并查集/跳表 $O(\alpha(N))$ 坍缩中间链路。
12. **[3108. 带权图里旅途的最小代价](../problems/algorithms/3000-3499/3108_minimum-cost-walk-in-weighted-graph.md)**（Hard）— 并查集维护连通分量半群属性（任何单调可叠加不变量都可用 DSU 一次聚合）。
13. **[2846. 边权重均等查询](../problems/algorithms/2500-2999/2846_minimum-edge-weight-equilibrium-queries-in-a-tree.md)**（Hard）— 树上倍增 LCA + 路径边权直方图，适合标定树/运动学树中任意两节点路径误差分类统计。
14. **[3342. 到达最后一个房间的最少时间 II](../problems/algorithms/3000-3499/3342_find-minimum-time-to-reach-last-room-ii.md)**（Medium）— 状态奇偶交替代价的网格 Dijkstra。

### 阈值优化、动态数据结构与端侧系统（D06 / D07 / D08）
15. **[3357. 最小化相邻元素的最大差值](../problems/algorithms/3000-3499/3357_minimize-the-maximum-adjacent-element-difference.md)**（Hard）— 缺失数据插值并极小化最大一阶差分（传感器丢帧插值边界分析）。
16. **[3049. 标记所有下标的最早秒数 II](../problems/algorithms/3000-3499/3049_earliest-second-to-mark-indices-ii.md)**（Hard）— 二分答案 + 倒序反悔贪心（最小堆），资源受限下的最优调度与门限求解。
17. **[3510. 移除最小数对使数组有序 II](../problems/algorithms/3500-3999/3510_minimum-pair-removal-to-sort-array-ii.md)**（Hard）— 双向链表 + 懒删除优先队列维护动态相邻合并，与自底向上层次聚类/邻近事件合并同构。
18. **[3525. 求出数组的 X 值 II](../problems/algorithms/3500-3999/3525_find-x-value-of-array-ii.md)**（Hard）— 线段树维护有限状态机转移表（单点更新 + 任意区间状态分布查询）。

---

## 建议的 4 周复健刷题节奏（每周 4–5 题，紧贴工程应用）

- **第 1 周（SWAG & 滑窗升级）**：`3097` → `3171` → `3209` → `3578` → `3013` → `3321`
- **第 2 周（标定/SLAM 图论复盘）**：`399`（补老经典）→ `3123` → `3600` → `3112` → `3244` → `3108`
- **第 3 周（动态维护 & 扫描线）**：`480`（补老经典）→ `3187` → `3161` → `3165` → `3454` → `3505`
- **第 4 周（隐式神题与序列解码）**：`309`/`714`（补老经典）→ `382`/`528` → `3357` → `3414` → `3500` → `3292`
