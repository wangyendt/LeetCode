# 专题深研二：多相机外参链、光学对齐与 SLAM 位姿图背后的图论抽象

> 在多相机产线标定（如 `Kalibr` + `igraph`）、双目光学对齐、手眼标定以及 VIO/SLAM（如 `Kimera-VIO`、`Basalt`）系统中，非线性优化（Ceres/BA）处理的是**连续参数精化**，而在此之前决定系统**初值是否靠谱、会不会发散、哪个工位是单点瓶颈、回环是否矛盾**的，几乎全是**离散图论原语**。

---

## 1. 六大标定 / SLAM 工程问题 × 图论算法映射

### 场景 A：多相机外参链传递与闭环一致性检验 → 带权并查集（Weighted DSU）

- **工程现实**：工位上有相机 $C_0, C_1, \dots, C_m$ 或多个标定板位姿，通过共视关系得到若干局部外参 $T_{C_i, C_j} \in SE(3)$。
  1. 任意查询 $T_{C_u, C_v}$ 能否推导出？
  2. 新加入一条标定测量 $T_{C_u, C_v}^{\text{meas}}$ 时，它与现有传递链推导出的 $T_{C_u, C_v}^{\text{chain}}$ 之间是否出现**闭环残差超限**（说明某帧角点错检或板子滑动）？
- **精准原型题**：
  - **[399. 除法求值](../problems/algorithms/0001-0499/0399_evaluate-division.md)**（`未刷` Medium）：把实数乘除法群 $(\mathbb{R}^+, \times)$ 替换成刚体变换群 $(SE(3), \cdot)$，压缩路径时同步左乘相对位姿 $T_{\text{node}, \text{root}}$，合并两棵树时即时计算闭环残差 $\Delta T = T_{u,\text{root}}^{-1} \cdot T_{u,v}^{\text{meas}} \cdot T_{v,\text{root}}$。如果 $\|\log(\Delta T)\|$ 超过阈值，说明该次标定测量是外点（Outlier）直接剔除。
  - **[3108. 带权图里旅途的最小代价](../problems/algorithms/3000-3499/3108_minimum-cost-walk-in-weighted-graph.md)**（`2023+新题` Hard）：展示了如何用并查集在连通分量级别维护聚合状态。

### 场景 B：最优外参初值链与关键链路诊断 → Dijkstra & 双向 Dijkstra

- **工程现实**：多相机标定图里，不同相机对的共视帧数、重投影误差方差、视角基线不同。用跳数最少（BFS）传外参可能经过一条低质量链路导致误差爆炸；更合理的做法是给每条边赋**对数不确定度/误差权重** $w_{ij} = -\log(\text{confidence}_{ij})$ 或方差 $\sigma_{ij}^2$，求**最小累计误差链**（Dijkstra），并进一步诊断：**哪些相机对落在最优外参传递路径上**（提高这些相机对的采集帧数收益最高）。
- **精准原型题**：
  - **[743. 网络延迟时间](../problems/algorithms/0500-0999/0743_network-delay-time.md)**（`未刷` Medium）与 **[1631. 最小体力消耗路径](../problems/algorithms/1500-1999/1631_path-with-minimum-effort.md)**（`已刷` Medium）：分别对应“**加性误差累计最小**（$\sum \sigma^2$）”与“**瓶颈误差最小**（$\max \sigma$，Minimax Path）”两种外参链目标。
  - **[3123. 最短路径中的边](../problems/algorithms/3000-3499/3123_find-edges-in-shortest-paths.md)**（`2023+新题` Hard）：从源点 $S$ 和终点 $T$ 各跑一次 Dijkstra，满足 $d_S(u) + w(u,v) + d_T(v) = d_S(T)$ 的边即为全部位于最优外参链上的边。
  - **[2642. 设计可以求最短路径的图类](../problems/algorithms/2500-2999/2642_design-graph-with-shortest-path-calculator.md)**（`已刷` Hard）：在线增量补采标定对后动态更新最短外参链。
  - **[3112. 访问消失节点的最少时间](../problems/algorithms/3000-3499/3112_minimum-time-to-visit-disappearing-nodes.md)**（`2023+新题` Medium）：当共视节点/关键帧具有存活时间窗口（如滑窗 VIO 边缘化前的可达窗口）时的带约束 Dijkstra。

### 场景 C：产线标定拓扑健壮性 & 工位升级预算 → MST + Tarjan 割点/桥

- **工程现实**：在多工位/多相机标定体系中，常见的三个拓扑核心问题：
  1. **单点故障诊断**：哪对相机之间的共视连接是“桥（Bridge）”？一旦这对相机遮挡或反光，整个外参图就会裂成两个不连通的孤岛。
  2. **冗余度评估**：在最小生成树（标定骨架）中，哪些边是**不可替代的关键边**，哪些边有等权替代链路？
  3. **产线改造 ROI**：如果预算只够改造 $K$ 个工位/增加 $K$ 组标定板摆放以提升某些相机对的标定质量，怎么选能使**整个标定生成树的瓶颈稳定性最大化**？
- **精准原型题**：
  - **[1192. 查找集群内的关键连接](../problems/algorithms/1000-1499/1192_critical-connections-in-a-network.md)**（`已刷` Hard）：Tarjan 找图的所有割边（Bridge）——结合本仓库 `Tools/graph_tarjan.py` 和 `Tools/articulation points.py` 可直接做成产线标定图体检脚本。
  - **[1489. 找到最小生成树里的关键边和伪关键边](../problems/algorithms/1000-1499/1489_find-critical-and-pseudo-critical-edges-in-minimum-spanning-tree.md)**（`已刷` Hard）：直接把标定图中的所有共视对分成三类：必须保质的“关键边”、可互为备份的“伪关键边”、以及冗余边。
  - **[3600. 升级后最大生成树稳定性](../problems/algorithms/3500-3999/3600_maximize-spanning-tree-stability-with-upgrades.md)**（`2023+新题` Hard）：**答案二分 + 约束 Kruskal MST**——验证“仅升级不超过 $K$ 条边能否让整棵生成树的最小边稳定性达到阈值 $X$”。这是产线标定资源分配的完美数学模型。

### 场景 D：VIO / SLAM 位姿图回环捷径在线坍缩 → 并查集跳链

- **工程现实**：在顺序帧链 $0 \to 1 \to 2 \to \dots \to N-1$ 中，每次回环检测（Loop Closure）新增一条跨度很长的约束边 $(u, v)$，如何 $O(\alpha(N))$ 增量维护从首帧到尾帧的最短不确定度跳数，并快速合并被捷径跨越的中间冗余段？
- **精准原型题**：
  - **[3244. 新增道路查询后的最短距离 II](../problems/algorithms/3000-3499/3244_shortest-distance-after-road-addition-queries-ii.md)**（`2023+新题` Hard）：利用区间不交叉性质，用并查集把 $[u, v-1]$ 内的点直接指向 $v$，总摊还复杂度 $O(N + Q)$。

### 场景 E：多相机/运动学树上的任意两点路径统计 → 倍增 LCA & 树上差分

- **工程现实**：在多目相机→IMU→工位构成的标定树（或人手骨骼运动学树）中，需要高频查询任意两个关节/传感器之间的公共祖先、相对深度与路径累计误差分布。
- **精准原型题**：
  - **[2846. 边权重均等查询](../problems/algorithms/2500-2999/2846_minimum-edge-weight-equilibrium-queries-in-a-tree.md)**（`2023+新题` Hard）：树上前缀直方图 + 倍增 LCA，查询树上任意路径 $(u, v)$ 边属性分布只需 $O(\log N)$。
  - **[3559. 给边赋权值的方案数 II](../problems/algorithms/3500-3999/3559_number-of-ways-to-assign-edge-weights-ii.md)**（`2023+新题` Hard）与 **[2867. 统计树中的合法路径数目](../problems/algorithms/2500-2999/2867_count-valid-paths-in-a-tree.md)**（`2023+新题` Hard）：树上连通块聚合与路径计数范式。

### 场景 F：多曝光角点关联、立体 AprilTag 匹配与事件对齐 → 二分图匹配 / 最小权匹配

- **工程现实**：在立体标定标签匹配、多曝光角点关联以及离线预测事件与真值标注对齐时，常遇到“两个点集/事件集之间的最优一对一匹配”。贪心最近邻容易陷入局部次优，而小规模可用状压 DP / 匈牙利算法 / KM 算法求全局最优。
- **精准原型题**：
  - 可用 CLI 直接检索全部匹配题：`python3 EngineeringArchive/scripts/query_archive.py --domain D03 --subpattern bipartite_matching_and_flow`

---

## 2. 多相机标定图自动体检流水线思路

结合 `#399`（带权并查集闭环残差）+ `#1192`（Tarjan 桥）+ `#3123`（双向 Dijkstra 关键边）+ `#3600`（瓶颈升级）：
1. 标定数据采集完先跑 **Tarjan 割边/割点检查**：若存在 Bridge，自动预警“某对相机共视链路为单点故障，建议补拍过渡视角”；
2. 跑 **带权并查集（权重为 $SE(3)$）**：边合并边输出每条非树边的闭环误差 $\|\log(T_{\text{loop}})\|$，在进 Ceres BA 之前把超限外点边直接定位到具体相机对与时间戳；
3. 用 **双向 Dijkstra（边权为共视重投影方差）** 生成从主基准相机出发的最优初值生成树，避免差边污染全局初值。
