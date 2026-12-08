# D03 — 多相机外参链、位姿图、标定拓扑与 SLAM 图论

[Taxonomy index](README.md)

## Domain Engineering Rationale & Project Mapping

用图表达传感器连接和相对约束；路径、连通性和冗余边分别用于组合变换、检查拓扑和发现回环。

- `Multi-Camera Kalibr Calibration (igraph)`
- `Binocular Optical Alignment`
- `VIO / SLAM Pose Graph (Kimera-VIO / Basalt)`
- `Hand-Eye Calibration`

## Subpattern Summary

| Subpattern | Primary | Secondary | Solved | New & unsolved |
| --- | --- | --- | --- | --- |
| `shortest_path_and_extrinsic_chain` | 22 | 16 | 14 | 17 |
| `weighted_union_find_and_loop_consistency` | 28 | 44 | 34 | 15 |
| `mst_bridges_articulation_and_topology` | 142 | 35 | 76 | 35 |
| `bipartite_matching_and_flow` | 2 | 5 | 6 | 0 |
| `tree_hierarchy_lca_and_graph_dp` | 238 | 11 | 96 | 42 |

## Top 25 Post-2023 Unsolved Gems

109 in this domain (front-end numeric ID > 2750).

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 2925 | [在树上执行操作以后得到的最大分数](../problems/algorithms/2500-2999/2925_maximum-score-after-applying-operations-on-a-tree.md) | Medium | `新题2023+` | 49.9% | 32 | Primary |
| 3241 | [标记所有节点需要的时间](../problems/algorithms/3000-3499/3241_time-taken-to-mark-all-nodes.md) | Hard | `新题2023+` | 37.7% | 11 | Primary |
| 2973 | [树中每个节点放置的金币数目](../problems/algorithms/2500-2999/2973_find-number-of-coins-to-place-in-tree-nodes.md) | Hard | `新题2023+` | 47.3% | 9 | Primary |
| 2867 | [统计树中的合法路径数目](../problems/algorithms/2500-2999/2867_count-valid-paths-in-a-tree.md) | Hard | `新题2023+` | 50.0% | 84 | Primary |
| 2846 | [边权重均等查询](../problems/algorithms/2500-2999/2846_minimum-edge-weight-equilibrium-queries-in-a-tree.md) | Hard | `新题2023+` | 61.2% | 70 | Primary |
| 2920 | [收集所有金币可获得的最大积分](../problems/algorithms/2500-2999/2920_maximum-points-after-collecting-coins-from-all-nodes.md) | Hard | `新题2023+` | 54.0% | 46 | Primary |
| 3367 | [移除边之后的权重最大和](../problems/algorithms/3000-3499/3367_maximize-sum-of-weights-after-edge-removals.md) | Hard | `新题2023+` | 31.4% | 5 | Primary |
| 3562 | [折扣价交易股票的最大利润](../problems/algorithms/3500-3999/3562_maximum-profit-from-trading-stocks-with-discounts.md) | Hard | `新题2023+` | 59.2% | 41 | Primary |
| 3559 | [给边赋权值的方案数 II](../problems/algorithms/3500-3999/3559_number-of-ways-to-assign-edge-weights-ii.md) | Hard | `新题2023+` | 69.5% | 22 | Primary |
| 3553 | [包含要求路径的最小带权子图 II](../problems/algorithms/3500-3999/3553_minimum-weighted-subgraph-with-the-required-paths-ii.md) | Hard | `新题2023+` | 58.5% | 11 | Primary |
| 3593 | [使叶子路径成本相等的最小增量](../problems/algorithms/3500-3999/3593_minimum-increments-to-equalize-leaf-paths.md) | Medium | `新题2023+` | 47.5% | 11 | Primary |
| 3544 | [子树反转和](../problems/algorithms/3500-3999/3544_subtree-inversion-sum.md) | Hard | `新题2023+` | 49.0% | 6 | Primary |
| 3585 | [树中找到带权中位节点](../problems/algorithms/3500-3999/3585_find-weighted-median-node-in-tree.md) | Hard | `新题2023+` | 44.5% | 5 | Primary |
| 3772 | [树中子图的最大得分](../problems/algorithms/3500-3999/3772_maximum-subgraph-score-in-a-tree.md) | Hard | `新题2023+` | 74.7% | 5 | Primary |
| 3965 | [任务完成时间 I](../problems/algorithms/3500-3999/3965_finish-time-of-tasks-i.md) | Medium | `新题2023+` | 64.8% | 5 | Primary |
| 3575 | [最大好子树分数](../problems/algorithms/3500-3999/3575_maximum-good-subtree-score.md) | Hard | `新题2023+` | 54.5% | 4 | Primary |
| 4108 | [使红色节点连通的最小代价](../problems/algorithms/4000-4499/4108_minimum-cost-to-make-red-nodes-connected.md) | Medium | `新题2023+` | 59.5% | 3 | Primary |
| 3939 | [统计有根树中不相邻子集的数目](../problems/algorithms/3500-3999/3939_count-non-adjacent-subsets-in-a-rooted-tree.md) | Hard | `新题2023+` | 63.3% | 1 | Primary |
| 4100 | [平衡异或路径的最小开销](../problems/algorithms/4000-4499/4100_minimum-cost-path-with-even-xor-parity.md) | Hard | `新题2023+` | 64.8% | 1 | Primary |
| 3068 | [最大节点价值之和](../problems/algorithms/3000-3499/3068_find-the-maximum-sum-of-node-values.md) | Hard | `新题2023+` | 65.9% | 62 | Primary |
| 3530 | [有向无环图中合法拓扑排序的最大利润](../problems/algorithms/3500-3999/3530_maximum-profit-from-valid-topological-order-in-dag.md) | Hard | `新题2023+` | 43.7% | 7 | Primary |
| 3203 | [合并两棵树后的最小直径](../problems/algorithms/3000-3499/3203_find-minimum-diameter-after-merging-two-trees.md) | Hard | `新题2023+` | 38.2% | 29 | Primary |
| 3425 | [最长特殊路径](../problems/algorithms/3000-3499/3425_longest-special-path.md) | Hard | `新题2023+` | 39.2% | 13 | Primary |
| 3123 | [最短路径中的边](../problems/algorithms/3000-3499/3123_find-edges-in-shortest-paths.md) | Hard | `新题2023+` | 49.9% | 29 | Primary |
| 3970 | [最多 K 个连续相同字符的最短路径](../problems/algorithms/3500-3999/3970_shortest-path-with-at-most-k-consecutive-identical-characters.md) | Medium | `新题2023+` | 59.7% | 17 | Primary |

## Canonical Classics

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 543 | [二叉树的直径](../problems/algorithms/0500-0999/0543_diameter-of-binary-tree.md) | Easy | `已刷` | 64.5% | 1998 | Primary |
| 1123 | [最深叶节点的最近公共祖先](../problems/algorithms/1000-1499/1123_lowest-common-ancestor-of-deepest-leaves.md) | Medium | `已刷` | 79.3% | 370 | Primary |
| 124 | [二叉树中的最大路径和](../problems/algorithms/0001-0499/0124_binary-tree-maximum-path-sum.md) | Hard | `已刷` | 48.6% | 2646 | Primary |
| 687 | [最长同值路径](../problems/algorithms/0500-0999/0687_longest-univalue-path.md) | Medium | `未刷` | 49.3% | 862 | Primary |
| 979 | [在二叉树中分配硬币](../problems/algorithms/0500-0999/0979_distribute-coins-in-binary-tree.md) | Medium | `未刷` | 77.2% | 591 | Primary |
| 834 | [树中距离之和](../problems/algorithms/0500-0999/0834_sum-of-distances-in-tree.md) | Hard | `未刷` | 62.2% | 555 | Primary |
| 2049 | [统计最高分的节点数目](../problems/algorithms/2000-2499/2049_count-nodes-with-the-highest-score.md) | Medium | `已刷` | 52.0% | 173 | Primary |
| 236 | [二叉树的最近公共祖先](../problems/algorithms/0001-0499/0236_lowest-common-ancestor-of-a-binary-tree.md) | Medium | `未刷` | 75.6% | 3320 | Primary |
| 2925 | [在树上执行操作以后得到的最大分数](../problems/algorithms/2500-2999/2925_maximum-score-after-applying-operations-on-a-tree.md) | Medium | `新题2023+` | 49.9% | 32 | Primary |
| 3241 | [标记所有节点需要的时间](../problems/algorithms/3000-3499/3241_time-taken-to-mark-all-nodes.md) | Hard | `新题2023+` | 37.7% | 11 | Primary |
| 968 | [监控二叉树](../problems/algorithms/0500-0999/0968_binary-tree-cameras.md) | Hard | `未刷` | 53.3% | 833 | Primary |
| 1483 | [树节点的第 K 个祖先](../problems/algorithms/1000-1499/1483_kth-ancestor-of-a-tree-node.md) | Hard | `已刷` | 50.1% | 296 | Primary |
| 508 | [出现次数最多的子树元素和](../problems/algorithms/0500-0999/0508_most-frequent-subtree-sum.md) | Medium | `未刷` | 76.6% | 279 | Primary |
| 207 | [课程表](../problems/algorithms/0001-0499/0207_course-schedule.md) | Medium | `已刷` | 57.8% | 2455 | Primary |
| 2538 | [最大价值和与最小价值和的差值](../problems/algorithms/2500-2999/2538_difference-between-maximum-and-minimum-price-sum.md) | Hard | `已刷` | 49.1% | 60 | Primary |
| 210 | [课程表 II](../problems/algorithms/0001-0499/0210_course-schedule-ii.md) | Medium | `已刷` | 59.8% | 1116 | Primary |
| 235 | [二叉搜索树的最近公共祖先](../problems/algorithms/0001-0499/0235_lowest-common-ancestor-of-a-binary-search-tree.md) | Medium | `已刷` | 72.8% | 1377 | Primary |
| 337 | [打家劫舍 III](../problems/algorithms/0001-0499/0337_house-robber-iii.md) | Medium | `未刷` | 62.7% | 2214 | Primary |
| 2973 | [树中每个节点放置的金币数目](../problems/algorithms/2500-2999/2973_find-number-of-coins-to-place-in-tree-nodes.md) | Hard | `新题2023+` | 47.3% | 9 | Primary |
| 563 | [二叉树的坡度](../problems/algorithms/0500-0999/0563_binary-tree-tilt.md) | Easy | `未刷` | 68.1% | 344 | Primary |
| 865 | [具有所有最深节点的最小子树](../problems/algorithms/0500-0999/0865_smallest-subtree-with-all-the-deepest-nodes.md) | Medium | `未刷` | 76.7% | 295 | Primary |
| 1373 | [二叉搜索子树的最大键值和](../problems/algorithms/1000-1499/1373_maximum-sum-bst-in-binary-tree.md) | Hard | `已刷` | 50.2% | 238 | Primary |
| 1372 | [二叉树中的最长交错路径](../problems/algorithms/1000-1499/1372_longest-zigzag-path-in-a-binary-tree.md) | Medium | `已刷` | 61.2% | 234 | Primary |
| 2867 | [统计树中的合法路径数目](../problems/algorithms/2500-2999/2867_count-valid-paths-in-a-tree.md) | Hard | `新题2023+` | 50.0% | 84 | Primary |
| 2846 | [边权重均等查询](../problems/algorithms/2500-2999/2846_minimum-edge-weight-equilibrium-queries-in-a-tree.md) | Hard | `新题2023+` | 61.2% | 70 | Primary |

## Complete Problem Index

### shortest_path_and_extrinsic_chain

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 743 | [网络延迟时间](../problems/algorithms/0500-0999/0743_network-delay-time.md) | Medium | `未刷` | 59.7% | 949 | Primary |
| 773 | [滑动谜题](../problems/algorithms/0500-0999/0773_sliding-puzzle.md) | Hard | `未刷` | 71.0% | 380 | Secondary |
| 778 | [水位上升的泳池中游泳](../problems/algorithms/0500-0999/0778_swim-in-rising-water.md) | Hard | `未刷` | 61.9% | 379 | Secondary |
| 818 | [赛车](../problems/algorithms/0500-0999/0818_race-car.md) | Hard | `未刷` | 46.9% | 187 | Primary |
| 864 | [获取所有钥匙的最短路径](../problems/algorithms/0500-0999/0864_shortest-path-to-get-all-keys.md) | Hard | `未刷` | 58.7% | 332 | Secondary |
| 1091 | [二进制矩阵中的最短路径](../problems/algorithms/1000-1499/1091_shortest-path-in-binary-matrix.md) | Medium | `已刷` | 42.3% | 428 | Secondary |
| 1293 | [网格中的最短路径](../problems/algorithms/1000-1499/1293_shortest-path-in-a-grid-with-obstacles-elimination.md) | Hard | `已刷` | 41.2% | 322 | Secondary |
| 1368 | [使网格图至少有一条有效路径的最小代价](../problems/algorithms/1000-1499/1368_minimum-cost-to-make-at-least-one-valid-path-in-a-grid.md) | Hard | `已刷` | 65.7% | 181 | Secondary |
| 1575 | [统计所有可行路径](../problems/algorithms/1500-1999/1575_count-all-possible-routes.md) | Hard | `已刷` | 57.3% | 132 | Secondary |
| 1631 | [最小体力消耗路径](../problems/algorithms/1500-1999/1631_path-with-minimum-effort.md) | Medium | `已刷` | 54.5% | 589 | Secondary |
| 1786 | [从第一个节点出发到最后一个节点的受限路径数](../problems/algorithms/1500-1999/1786_number-of-restricted-paths-from-first-to-last-node.md) | Medium | `已刷` | 39.6% | 123 | Primary |
| 1926 | [迷宫中离入口最近的出口](../problems/algorithms/1500-1999/1926_nearest-exit-from-entrance-in-maze.md) | Medium | `已刷` | 45.7% | 156 | Secondary |
| 1928 | [规定时间内到达终点的最小花费](../problems/algorithms/1500-1999/1928_minimum-cost-to-reach-destination-in-time.md) | Hard | `已刷` | 54.8% | 100 | Primary |
| 2146 | [价格范围内最高排名的 K 样物品](../problems/algorithms/2000-2499/2146_k-highest-ranked-items-within-a-price-range.md) | Medium | `已刷` | 45.5% | 48 | Secondary |
| 2203 | [包含要求路径的最小带权子图](../problems/algorithms/2000-2499/2203_minimum-weighted-subgraph-with-the-required-paths.md) | Hard | `已刷` | 42.3% | 78 | Primary |
| 2290 | [到达角落需要移除障碍物的最小数目](../problems/algorithms/2000-2499/2290_minimum-obstacle-removal-to-reach-corner.md) | Hard | `已刷` | 63.5% | 78 | Secondary |
| 2577 | [在网格图中访问一个格子的最少时间](../problems/algorithms/2500-2999/2577_minimum-time-to-visit-a-cell-in-a-grid.md) | Hard | `已刷` | 43.3% | 57 | Secondary |
| 2642 | [设计可以求最短路径的图类](../problems/algorithms/2500-2999/2642_design-graph-with-shortest-path-calculator.md) | Hard | `已刷` | 67.1% | 75 | Primary |
| 2699 | [修改图中的边权](../problems/algorithms/2500-2999/2699_modify-graph-edge-weights.md) | Hard | `已刷` | 51.3% | 124 | Primary |
| 2959 | [关闭分部的可行集合数目](../problems/algorithms/2500-2999/2959_number-of-possible-sets-of-closing-branches.md) | Hard | `新题2023+` | 72.1% | 41 | Primary |
| 2976 | [转换字符串的最小成本 I](../problems/algorithms/2500-2999/2976_minimum-cost-to-convert-string-i.md) | Medium | `新题2023+` | 61.1% | 52 | Primary |
| 2977 | [转换字符串的最小成本 II](../problems/algorithms/2500-2999/2977_minimum-cost-to-convert-string-ii.md) | Hard | `新题2023+` | 49.1% | 43 | Secondary |
| 3112 | [访问消失节点的最少时间](../problems/algorithms/3000-3499/3112_minimum-time-to-visit-disappearing-nodes.md) | Medium | `新题2023+` | 49.6% | 60 | Primary |
| 3123 | [最短路径中的边](../problems/algorithms/3000-3499/3123_find-edges-in-shortest-paths.md) | Hard | `新题2023+` | 49.9% | 29 | Primary |
| 3286 | [穿越网格图的安全路径](../problems/algorithms/3000-3499/3286_find-a-safe-walk-through-a-grid.md) | Medium | `新题2023+` | 57.5% | 38 | Secondary |
| 3341 | [到达最后一个房间的最少时间 I](../problems/algorithms/3000-3499/3341_find-minimum-time-to-reach-last-room-i.md) | Medium | `新题2023+` | 50.3% | 66 | Primary |
| 3342 | [到达最后一个房间的最少时间 II](../problems/algorithms/3000-3499/3342_find-minimum-time-to-reach-last-room-ii.md) | Medium | `新题2023+` | 59.6% | 53 | Primary |
| 3377 | [使两个整数相等的数位操作](../problems/algorithms/3000-3499/3377_digit-operations-to-make-two-integers-equal.md) | Medium | `新题2023+` | 40.0% | 12 | Secondary |
| 3594 | [所有人渡河所需的最短时间](../problems/algorithms/3500-3999/3594_minimum-time-to-transport-all-individuals.md) | Hard | `新题2023+` | 41.4% | 6 | Primary |
| 3604 | [有向图中到达终点的最少时间](../problems/algorithms/3500-3999/3604_minimum-time-to-reach-destination-in-directed-graph.md) | Medium | `新题2023+` | 48.9% | 10 | Primary |
| 3650 | [边反转的最小路径总成本](../problems/algorithms/3500-3999/3650_minimum-cost-path-with-edge-reversals.md) | Medium | `新题2023+` | 58.6% | 29 | Primary |
| 3928 | [购买苹果的最低成本 II](../problems/algorithms/3500-3999/3928_minimum-cost-to-buy-apples-ii.md) | Hard | `新题2023+` | 48.4% | 4 | Primary |
| 3970 | [最多 K 个连续相同字符的最短路径](../problems/algorithms/3500-3999/3970_shortest-path-with-at-most-k-consecutive-identical-characters.md) | Medium | `新题2023+` | 59.7% | 17 | Primary |
| 3977 | [有限电量到达目标节点的最少时间](../problems/algorithms/3500-3999/3977_minimum-time-to-reach-target-with-limited-power.md) | Hard | `新题2023+` | 53.7% | 3 | Primary |
| 4003 | [交替方向的最小路径代价 III](../problems/algorithms/4000-4499/4003_minimum-cost-path-with-alternating-directions-iii.md) | Hard | `新题2023+` | 73.8% | 0 | Primary |
| 4046 | [至多 K 次转向的最小路径代价](../problems/algorithms/4000-4499/4046_minimum-cost-path-with-at-most-k-turns.md) | Hard | `新题2023+` | 59.4% | 4 | Primary |
| LCP 35 | [电动车游城市](../problems/cn_special/LCP/LCP_35_DFPeFJ.md) | Hard | `未刷` | 57.1% | 55 | Primary |
| LCP 56 | [信物传送](../problems/cn_special/LCP/LCP_56_6UEx57.md) | Medium | `未刷` | 50.5% | 34 | Secondary |

### weighted_union_find_and_loop_consistency

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 29 | [两数相除](../problems/algorithms/0001-0499/0029_divide-two-integers.md) | Medium | `已刷` | 22.6% | 1360 | Secondary |
| 128 | [最长连续序列](../problems/algorithms/0001-0499/0128_longest-consecutive-sequence.md) | Medium | `已刷` | 48.6% | 3035 | Primary |
| 130 | [被围绕的区域](../problems/algorithms/0001-0499/0130_surrounded-regions.md) | Medium | `已刷` | 47.8% | 1315 | Secondary |
| 150 | [逆波兰表达式求值](../problems/algorithms/0001-0499/0150_evaluate-reverse-polish-notation.md) | Medium | `已刷` | 57.4% | 1125 | Primary |
| 200 | [岛屿数量](../problems/algorithms/0001-0499/0200_number-of-islands.md) | Medium | `已刷` | 64.2% | 3074 | Secondary |
| 227 | [基本计算器 II](../problems/algorithms/0001-0499/0227_basic-calculator-ii.md) | Medium | `已刷` | 46.5% | 902 | Primary |
| 238 | [除了自身以外数组的乘积](../problems/algorithms/0001-0499/0238_product-of-array-except-self.md) | Medium | `未刷` | 77.6% | 2346 | Secondary |
| 352 | [将数据流变为多个不相交区间](../problems/algorithms/0001-0499/0352_data-stream-as-disjoint-intervals.md) | Hard | `已刷` | 66.5% | 210 | Secondary |
| 399 | [除法求值](../problems/algorithms/0001-0499/0399_evaluate-division.md) | Medium | `未刷` | 59.8% | 1296 | Primary |
| 553 | [最优除法](../problems/algorithms/0500-0999/0553_optimal-division.md) | Medium | `未刷` | 64.9% | 242 | Primary |
| 679 | [24 点游戏](../problems/algorithms/0500-0999/0679_24-game.md) | Hard | `未刷` | 56.5% | 527 | Primary |
| 695 | [岛屿的最大面积](../problems/algorithms/0500-0999/0695_max-area-of-island.md) | Medium | `未刷` | 68.8% | 1228 | Secondary |
| 799 | [香槟塔](../problems/algorithms/0500-0999/0799_champagne-tower.md) | Medium | `未刷` | 56.5% | 341 | Primary |
| 803 | [打砖块](../problems/algorithms/0500-0999/0803_bricks-falling-when-hit.md) | Hard | `未刷` | 47.3% | 293 | Secondary |
| 827 | [最大人工岛](../problems/algorithms/0500-0999/0827_making-a-large-island.md) | Hard | `未刷` | 48.7% | 490 | Secondary |
| 857 | [雇佣 K 名工人的最低成本](../problems/algorithms/0500-0999/0857_minimum-cost-to-hire-k-workers.md) | Hard | `未刷` | 65.8% | 380 | Primary |
| 952 | [按公因数计算最大组件大小](../problems/algorithms/0500-0999/0952_largest-component-size-by-common-factor.md) | Hard | `未刷` | 52.3% | 225 | Secondary |
| 959 | [由斜杠划分区域](../problems/algorithms/0500-0999/0959_regions-cut-by-slashes.md) | Medium | `未刷` | 74.3% | 401 | Secondary |
| 964 | [表示数字的最少运算符](../problems/algorithms/0500-0999/0964_least-operators-to-express-number.md) | Hard | `未刷` | 48.4% | 72 | Primary |
| 1006 | [笨阶乘](../problems/algorithms/1000-1499/1006_clumsy-factorial.md) | Medium | `未刷` | 64.2% | 206 | Secondary |
| 1020 | [飞地的数量](../problems/algorithms/1000-1499/1020_number-of-enclaves.md) | Medium | `未刷` | 62.4% | 316 | Secondary |
| 1039 | [多边形三角剖分的最低得分](../problems/algorithms/1000-1499/1039_minimum-score-triangulation-of-polygon.md) | Medium | `已刷` | 69.8% | 385 | Primary |
| 1061 | [按字典序排列最小的等效字符串](../problems/algorithms/1000-1499/1061_lexicographically-smallest-equivalent-string.md) | Medium | `未刷` | 74.3% | 87 | Primary |
| 1254 | [统计封闭岛屿的数目](../problems/algorithms/1000-1499/1254_number-of-closed-islands.md) | Medium | `已刷` | 65.6% | 358 | Secondary |
| 1267 | [统计参与通信的服务器](../problems/algorithms/1000-1499/1267_count-servers-that-communicate.md) | Medium | `已刷` | 71.5% | 146 | Secondary |
| 1283 | [使结果不超过阈值的最小除数](../problems/algorithms/1000-1499/1283_find-the-smallest-divisor-given-a-threshold.md) | Medium | `已刷` | 58.1% | 166 | Primary |
| 1391 | [检查网格中是否存在有效路径](../problems/algorithms/1000-1499/1391_check-if-there-is-a-valid-path-in-a-grid.md) | Medium | `已刷` | 51.8% | 132 | Secondary |
| 1559 | [二维网格图中探测环](../problems/algorithms/1500-1999/1559_detect-cycles-in-2d-grid.md) | Medium | `已刷` | 52.6% | 119 | Secondary |
| 1627 | [带阈值的图连通性](../problems/algorithms/1500-1999/1627_graph-connectivity-with-threshold.md) | Hard | `已刷` | 47.2% | 50 | Secondary |
| 1792 | [最大平均通过率](../problems/algorithms/1500-1999/1792_maximum-average-pass-ratio.md) | Medium | `已刷` | 61.7% | 203 | Primary |
| 1862 | [向下取整数对和](../problems/algorithms/1500-1999/1862_sum-of-floored-pairs.md) | Hard | `已刷` | 37.5% | 55 | Secondary |
| 1905 | [统计子岛屿](../problems/algorithms/1500-1999/1905_count-sub-islands.md) | Medium | `已刷` | 69.2% | 161 | Secondary |
| 1970 | [你能穿过矩阵的最后一天](../problems/algorithms/1500-1999/1970_last-day-where-you-can-still-cross.md) | Hard | `已刷` | 64.2% | 95 | Secondary |
| 1998 | [数组的最大公因数排序](../problems/algorithms/1500-1999/1998_gcd-sort-of-an-array.md) | Hard | `已刷` | 49.6% | 58 | Secondary |
| 2001 | [可互换矩形的组数](../problems/algorithms/2000-2499/2001_number-of-pairs-of-interchangeable-rectangles.md) | Medium | `已刷` | 53.3% | 53 | Secondary |
| 2090 | [半径为 k 的子数组平均值](../problems/algorithms/2000-2499/2090_k-radius-subarray-averages.md) | Medium | `已刷` | 46.3% | 147 | Secondary |
| 2147 | [分隔长廊的方案数](../problems/algorithms/2000-2499/2147_number-of-ways-to-divide-a-long-corridor.md) | Hard | `已刷` | 52.1% | 53 | Secondary |
| 2155 | [分组得分最高的所有下标](../problems/algorithms/2000-2499/2155_all-divisions-with-the-highest-score-of-a-binary-array.md) | Medium | `已刷` | 65.7% | 28 | Primary |
| 2157 | [字符串分组](../problems/algorithms/2000-2499/2157_groups-of-strings.md) | Hard | `已刷` | 33.1% | 54 | Secondary |
| 2256 | [最小平均差](../problems/algorithms/2000-2499/2256_minimum-average-difference.md) | Medium | `已刷` | 43.2% | 39 | Secondary |
| 2334 | [元素值大于变化阈值的子数组](../problems/algorithms/2000-2499/2334_subarray-with-elements-greater-than-varying-threshold.md) | Hard | `已刷` | 49.7% | 48 | Secondary |
| 2382 | [删除操作后的最大子段和](../problems/algorithms/2000-2499/2382_maximum-segment-sum-after-removals.md) | Hard | `已刷` | 57.9% | 43 | Secondary |
| 2424 | [最长上传前缀](../problems/algorithms/2000-2499/2424_longest-uploaded-prefix.md) | Medium | `已刷` | 58.5% | 26 | Secondary |
| 2503 | [矩阵查询可获得的最大分数](../problems/algorithms/2500-2999/2503_maximum-number-of-points-from-grid-queries.md) | Hard | `已刷` | 48.7% | 59 | Secondary |
| 2573 | [找出对应 LCP 矩阵的字符串](../problems/algorithms/2500-2999/2573_find-the-string-with-lcp.md) | Hard | `已刷` | 49.1% | 46 | Primary |
| 2617 | [网格图中最少访问的格子数](../problems/algorithms/2500-2999/2617_minimum-number-of-visited-cells-in-a-grid.md) | Hard | `已刷` | 37.0% | 82 | Secondary |
| 2658 | [网格图中鱼的最大数目](../problems/algorithms/2500-2999/2658_maximum-number-of-fish-in-a-grid.md) | Medium | `已刷` | 71.9% | 38 | Secondary |
| 2709 | [最大公约数遍历](../problems/algorithms/2500-2999/2709_greatest-common-divisor-traversal.md) | Hard | `已刷` | 29.8% | 43 | Secondary |
| 2812 | [找出最安全路径](../problems/algorithms/2500-2999/2812_find-the-safest-path-in-a-grid.md) | Medium | `已刷` | 43.4% | 102 | Secondary |
| 2948 | [交换得到字典序最小的数组](../problems/algorithms/2500-2999/2948_make-lexicographically-smallest-array-by-swapping-elements.md) | Medium | `新题2023+` | 59.8% | 60 | Primary |
| 2966 | [划分数组并满足最大差限制](../problems/algorithms/2500-2999/2966_divide-array-into-arrays-with-max-difference.md) | Medium | `新题2023+` | 81.4% | 20 | Primary |
| 3013 | [将数组分成最小总代价的子数组 II](../problems/algorithms/3000-3499/3013_divide-an-array-into-subarrays-with-minimum-cost-ii.md) | Hard | `新题2023+` | 53.1% | 38 | Secondary |
| 3378 | [统计最小公倍数图中的连通块数目](../problems/algorithms/3000-3499/3378_count-connected-components-in-lcm-graph.md) | Hard | `新题2023+` | 42.0% | 10 | Secondary |
| 3619 | [总价值可以被 K 整除的岛屿数目](../problems/algorithms/3500-3999/3619_count-islands-with-total-value-divisible-by-k.md) | Medium | `新题2023+` | 59.9% | 21 | Secondary |
| 3695 | [交换元素后的最大交替和](../problems/algorithms/3500-3999/3695_maximize-alternating-sum-using-swaps.md) | Hard | `新题2023+` | 72.2% | 4 | Primary |
| 3850 | [统计结果等于 K 的序列数目](../problems/algorithms/3500-3999/3850_count-sequences-to-k.md) | Hard | `新题2023+` | 53.1% | 6 | Secondary |
| 3873 | [添加一个点后可激活的最大点数](../problems/algorithms/3500-3999/3873_maximum-points-activated-with-one-addition.md) | Hard | `新题2023+` | 57.6% | 1 | Primary |
| 3976 | [乘以系数后最大子数组和](../problems/algorithms/3500-3999/3976_maximum-subarray-sum-after-multiplier.md) | Medium | `新题2023+` | 35.2% | 7 | Primary |
| 4011 | [按奇偶比统计子数组 I](../problems/algorithms/4000-4499/4011_count-subarrays-with-even-odd-ratio-i.md) | Medium | `新题2023+` | 77.9% | 1 | Secondary |
| 4013 | [按奇偶比统计子数组 II](../problems/algorithms/4000-4499/4013_count-subarrays-with-even-odd-ratio-ii.md) | Hard | `新题2023+` | 67.7% | 2 | Secondary |
| 4039 | [解码值之和](../problems/algorithms/4000-4499/4039_sum-of-decoded-numbers.md) | Medium | `新题2023+` | 49.2% | 1 | Primary |
| 4040 | [构造子集和的最少操作次数 I](../problems/algorithms/4000-4499/4040_minimum-operations-to-form-subset-sum-i.md) | Medium | `新题2023+` | 64.5% | 3 | Primary |
| 4041 | [构造子集和的最少操作次数 II](../problems/algorithms/4000-4499/4041_minimum-operations-to-form-subset-sum-ii.md) | Hard | `新题2023+` | 65.9% | 1 | Primary |
| 4092 | [二进制位得分](../problems/algorithms/4000-4499/4092_binary-digit-score.md) | Easy | `新题2023+` | 78.7% | 2 | Primary |
| LCP 49 | [环形闯关游戏](../problems/cn_special/LCP/LCP_49_K8GULz.md) | Hard | `未刷` | 40.4% | 14 | Secondary |
| LCP 71 | [集水器](../problems/cn_special/LCP/LCP_71_kskhHQ.md) | Hard | `未刷` | 56.1% | 9 | Primary |
| LCR 105 | [岛屿的最大面积](../problems/cn_special/LCR/LCR_105_ZL6zAn.md) | Medium | `未刷` | 68.0% | 114 | Secondary |
| LCR 111 | [除法求值](../problems/cn_special/LCR/LCR_111_vlzXQL.md) | Medium | `未刷` | 64.9% | 54 | Primary |
| LCR 119 | [最长连续序列](../problems/cn_special/LCR/LCR_119_WhsWhI.md) | Medium | `未刷` | 48.3% | 95 | Primary |
| LCS 03 | [主题空间](../problems/cn_special/LCS/LCS_03_YesdPw.md) | Medium | `未刷` | 46.3% | 40 | Secondary |
| 面试题 16.19 | [水域大小](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_16_19_pond-sizes-lcci.md) | Medium | `未刷` | 67.9% | 176 | Secondary |
| 面试题 16.26 | [计算器](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_16_26_calculator-lcci.md) | Medium | `未刷` | 41.0% | 120 | Primary |

### mst_bridges_articulation_and_topology

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 127 | [单词接龙](../problems/algorithms/0001-0499/0127_word-ladder.md) | Hard | `已刷` | 50.7% | 1552 | Primary |
| 133 | [克隆图](../problems/algorithms/0001-0499/0133_clone-graph.md) | Medium | `已刷` | 74.3% | 830 | Primary |
| 207 | [课程表](../problems/algorithms/0001-0499/0207_course-schedule.md) | Medium | `已刷` | 57.8% | 2455 | Primary |
| 210 | [课程表 II](../problems/algorithms/0001-0499/0210_course-schedule-ii.md) | Medium | `已刷` | 59.8% | 1116 | Primary |
| 211 | [添加与搜索单词 - 数据结构设计](../problems/algorithms/0001-0499/0211_design-add-and-search-words-data-structure.md) | Medium | `已刷` | 52.0% | 652 | Secondary |
| 279 | [完全平方数](../problems/algorithms/0001-0499/0279_perfect-squares.md) | Medium | `已刷` | 68.2% | 2410 | Secondary |
| 310 | [最小高度树](../problems/algorithms/0001-0499/0310_minimum-height-trees.md) | Medium | `未刷` | 44.1% | 1010 | Primary |
| 322 | [零钱兑换](../problems/algorithms/0001-0499/0322_coin-change.md) | Medium | `未刷` | 53.7% | 3325 | Secondary |
| 329 | [矩阵中的最长递增路径](../problems/algorithms/0001-0499/0329_longest-increasing-path-in-a-matrix.md) | Hard | `已刷` | 53.9% | 950 | Secondary |
| 332 | [重新安排行程](../problems/algorithms/0001-0499/0332_reconstruct-itinerary.md) | Hard | `已刷` | 42.4% | 1017 | Primary |
| 365 | [水壶问题](../problems/algorithms/0001-0499/0365_water-and-jug-problem.md) | Medium | `未刷` | 45.7% | 582 | Secondary |
| 385 | [迷你语法分析器](../problems/algorithms/0001-0499/0385_mini-parser.md) | Medium | `未刷` | 55.3% | 225 | Secondary |
| 386 | [字典序排数](../problems/algorithms/0001-0499/0386_lexicographical-numbers.md) | Medium | `未刷` | 75.2% | 555 | Secondary |
| 388 | [文件的最长绝对路径](../problems/algorithms/0001-0499/0388_longest-absolute-file-path.md) | Medium | `未刷` | 64.0% | 304 | Primary |
| 430 | [扁平化多级双向链表](../problems/algorithms/0001-0499/0430_flatten-a-multilevel-doubly-linked-list.md) | Medium | `未刷` | 60.1% | 465 | Primary |
| 433 | [最小基因变化](../problems/algorithms/0001-0499/0433_minimum-genetic-mutation.md) | Medium | `未刷` | 55.3% | 373 | Primary |
| 472 | [连接词](../problems/algorithms/0001-0499/0472_concatenated-words.md) | Hard | `未刷` | 52.5% | 351 | Secondary |
| 488 | [祖玛游戏](../problems/algorithms/0001-0499/0488_zuma-game.md) | Hard | `未刷` | 47.0% | 299 | Primary |
| 514 | [自由之路](../problems/algorithms/0500-0999/0514_freedom-trail.md) | Hard | `未刷` | 54.7% | 355 | Primary |
| 547 | [省份数量](../problems/algorithms/0500-0999/0547_number-of-provinces.md) | Medium | `未刷` | 62.9% | 1304 | Primary |
| 565 | [数组嵌套](../problems/algorithms/0500-0999/0565_array-nesting.md) | Medium | `未刷` | 62.5% | 350 | Primary |
| 630 | [课程表 III](../problems/algorithms/0500-0999/0630_course-schedule-iii.md) | Hard | `未刷` | 49.2% | 658 | Secondary |
| 672 | [灯泡开关 Ⅱ](../problems/algorithms/0500-0999/0672_bulb-switcher-ii.md) | Medium | `未刷` | 60.4% | 251 | Secondary |
| 676 | [实现一个魔法字典](../problems/algorithms/0500-0999/0676_implement-magic-dictionary.md) | Medium | `未刷` | 67.1% | 269 | Secondary |
| 684 | [冗余连接](../problems/algorithms/0500-0999/0684_redundant-connection.md) | Medium | `未刷` | 68.9% | 749 | Primary |
| 685 | [冗余连接 II](../problems/algorithms/0500-0999/0685_redundant-connection-ii.md) | Hard | `未刷` | 44.7% | 489 | Primary |
| 721 | [账户合并](../problems/algorithms/0500-0999/0721_accounts-merge.md) | Medium | `未刷` | 52.6% | 600 | Primary |
| 752 | [打开转盘锁](../problems/algorithms/0500-0999/0752_open-the-lock.md) | Medium | `未刷` | 53.4% | 714 | Primary |
| 753 | [破解保险箱](../problems/algorithms/0500-0999/0753_cracking-the-safe.md) | Hard | `未刷` | 73.2% | 266 | Primary |
| 765 | [情侣牵手](../problems/algorithms/0500-0999/0765_couples-holding-hands.md) | Hard | `未刷` | 66.9% | 603 | Primary |
| 787 | [K 站中转内最便宜的航班](../problems/algorithms/0500-0999/0787_cheapest-flights-within-k-stops.md) | Medium | `未刷` | 41.4% | 744 | Primary |
| 797 | [所有可能的路径](../problems/algorithms/0500-0999/0797_all-paths-from-source-to-target.md) | Medium | `未刷` | 78.9% | 582 | Primary |
| 802 | [找到最终的安全状态](../problems/algorithms/0500-0999/0802_find-eventual-safe-states.md) | Medium | `未刷` | 60.5% | 515 | Primary |
| 815 | [公交路线](../problems/algorithms/0500-0999/0815_bus-routes.md) | Hard | `未刷` | 47.4% | 467 | Primary |
| 839 | [相似字符串组](../problems/algorithms/0500-0999/0839_similar-string-groups.md) | Hard | `未刷` | 61.0% | 223 | Primary |
| 841 | [钥匙和房间](../problems/algorithms/0500-0999/0841_keys-and-rooms.md) | Medium | `未刷` | 71.7% | 441 | Primary |
| 847 | [访问所有节点的最短路径](../problems/algorithms/0500-0999/0847_shortest-path-visiting-all-nodes.md) | Hard | `已刷` | 67.7% | 442 | Secondary |
| 851 | [喧闹和富有](../problems/algorithms/0500-0999/0851_loud-and-rich.md) | Medium | `未刷` | 64.7% | 280 | Primary |
| 854 | [相似度为 K 的字符串](../problems/algorithms/0500-0999/0854_k-similar-strings.md) | Hard | `未刷` | 46.8% | 303 | Primary |
| 882 | [细分图中的可到达节点](../problems/algorithms/0500-0999/0882_reachable-nodes-in-subdivided-graph.md) | Hard | `未刷` | 63.6% | 177 | Primary |
| 886 | [可能的二分法](../problems/algorithms/0500-0999/0886_possible-bipartition.md) | Medium | `未刷` | 53.7% | 446 | Primary |
| 913 | [猫和老鼠](../problems/algorithms/0500-0999/0913_cat-and-mouse.md) | Hard | `未刷` | 49.2% | 369 | Primary |
| 924 | [尽量减少恶意软件的传播](../problems/algorithms/0500-0999/0924_minimize-malware-spread.md) | Hard | `未刷` | 41.9% | 169 | Primary |
| 928 | [尽量减少恶意软件的传播 II](../problems/algorithms/0500-0999/0928_minimize-malware-spread-ii.md) | Hard | `未刷` | 52.9% | 116 | Primary |
| 947 | [移除最多的同行或同列石头](../problems/algorithms/0500-0999/0947_most-stones-removed-with-same-row-or-column.md) | Medium | `未刷` | 62.5% | 397 | Primary |
| 990 | [等式方程的可满足性](../problems/algorithms/0500-0999/0990_satisfiability-of-equality-equations.md) | Medium | `未刷` | 54.7% | 369 | Primary |
| 997 | [找到小镇的法官](../problems/algorithms/0500-0999/0997_find-the-town-judge.md) | Easy | `未刷` | 52.5% | 395 | Primary |
| 1042 | [不邻接植花](../problems/algorithms/1000-1499/1042_flower-planting-with-no-adjacent.md) | Medium | `已刷` | 61.9% | 251 | Primary |
| 1129 | [颜色交替的最短路径](../problems/algorithms/1000-1499/1129_shortest-path-with-alternating-colors.md) | Medium | `已刷` | 47.7% | 358 | Primary |
| 1192 | [查找集群内的关键连接](../problems/algorithms/1000-1499/1192_critical-connections-in-a-network.md) | Hard | `已刷` | 58.5% | 321 | Primary |
| 1202 | [交换字符串中的元素](../problems/algorithms/1000-1499/1202_smallest-string-with-swaps.md) | Medium | `已刷` | 55.8% | 372 | Primary |
| 1203 | [项目管理](../problems/algorithms/1000-1499/1203_sort-items-by-groups-respecting-dependencies.md) | Hard | `已刷` | 63.1% | 268 | Primary |
| 1233 | [删除子文件夹](../problems/algorithms/1000-1499/1233_remove-sub-folders-from-the-filesystem.md) | Medium | `已刷` | 65.0% | 198 | Secondary |
| 1298 | [你能从盒子里获得的最大糖果数](../problems/algorithms/1000-1499/1298_maximum-candies-you-can-get-from-boxes.md) | Hard | `已刷` | 63.4% | 81 | Primary |
| 1306 | [跳跃游戏 III](../problems/algorithms/1000-1499/1306_jump-game-iii.md) | Medium | `已刷` | 62.6% | 225 | Primary |
| 1311 | [获取你好友已观看的视频](../problems/algorithms/1000-1499/1311_get-watched-videos-by-your-friends.md) | Medium | `已刷` | 47.9% | 78 | Primary |
| 1319 | [连通网络的操作次数](../problems/algorithms/1000-1499/1319_number-of-operations-to-make-network-connected.md) | Medium | `已刷` | 63.9% | 290 | Primary |
| 1334 | [阈值距离内邻居最少的城市](../problems/algorithms/1000-1499/1334_find-the-city-with-the-smallest-number-of-neighbors-at-a-threshold-distance.md) | Medium | `已刷` | 64.2% | 242 | Primary |
| 1345 | [跳跃游戏 IV](../problems/algorithms/1000-1499/1345_jump-game-iv.md) | Hard | `已刷` | 47.8% | 305 | Primary |
| 1461 | [检查一个字符串是否包含所有长度为 K 的二进制子串](../problems/algorithms/1000-1499/1461_check-if-a-string-contains-all-binary-codes-of-size-k.md) | Medium | `已刷` | 62.7% | 131 | Primary |
| 1462 | [课程表 IV](../problems/algorithms/1000-1499/1462_course-schedule-iv.md) | Medium | `已刷` | 52.7% | 228 | Primary |
| 1466 | [重新规划路线](../problems/algorithms/1000-1499/1466_reorder-routes-to-make-all-paths-lead-to-the-city-zero.md) | Medium | `已刷` | 61.3% | 273 | Primary |
| 1489 | [找到最小生成树里的关键边和伪关键边](../problems/algorithms/1000-1499/1489_find-critical-and-pseudo-critical-edges-in-minimum-spanning-tree.md) | Hard | `已刷` | 65.5% | 174 | Primary |
| 1494 | [并行课程 II](../problems/algorithms/1000-1499/1494_parallel-courses-ii.md) | Hard | `已刷` | 51.7% | 234 | Secondary |
| 1514 | [概率最大的路径](../problems/algorithms/1500-1999/1514_path-with-maximum-probability.md) | Medium | `已刷` | 44.8% | 201 | Primary |
| 1557 | [可以到达所有点的最少点数目](../problems/algorithms/1500-1999/1557_minimum-number-of-vertices-to-reach-all-nodes.md) | Medium | `已刷` | 83.3% | 121 | Primary |
| 1568 | [使陆地分离的最少天数](../problems/algorithms/1500-1999/1568_minimum-number-of-days-to-disconnect-island.md) | Hard | `已刷` | 45.6% | 60 | Secondary |
| 1579 | [保证图可完全遍历](../problems/algorithms/1500-1999/1579_remove-max-number-of-edges-to-keep-graph-fully-traversable.md) | Hard | `已刷` | 62.5% | 196 | Primary |
| 1584 | [连接所有点的最小费用](../problems/algorithms/1500-1999/1584_min-cost-to-connect-all-points.md) | Medium | `已刷` | 67.2% | 381 | Primary |
| 1591 | [奇怪的打印机 II](../problems/algorithms/1500-1999/1591_strange-printer-ii.md) | Hard | `已刷` | 66.5% | 70 | Secondary |
| 1615 | [最大网络秩](../problems/algorithms/1500-1999/1615_maximal-network-rank.md) | Medium | `已刷` | 61.4% | 139 | Primary |
| 1625 | [执行操作后字典序最小的字符串](../problems/algorithms/1500-1999/1625_lexicographically-smallest-string-after-applying-operations.md) | Medium | `已刷` | 69.3% | 150 | Primary |
| 1632 | [矩阵转换后的排名](../problems/algorithms/1500-1999/1632_rank-transform-of-a-matrix.md) | Hard | `已刷` | 56.7% | 154 | Primary |
| 1654 | [到家的最少跳跃次数](../problems/algorithms/1500-1999/1654_minimum-jumps-to-reach-home.md) | Medium | `已刷` | 37.2% | 241 | Primary |
| 1697 | [检查边长度限制的路径是否存在](../problems/algorithms/1500-1999/1697_checking-existence-of-edge-length-limited-paths.md) | Hard | `已刷` | 64.4% | 206 | Primary |
| 1719 | [重构一棵树的方案数](../problems/algorithms/1500-1999/1719_number-of-ways-to-reconstruct-a-tree.md) | Hard | `已刷` | 67.7% | 163 | Primary |
| 1722 | [执行交换操作后的最小汉明距离](../problems/algorithms/1500-1999/1722_minimize-hamming-distance-after-swap-operations.md) | Medium | `已刷` | 62.1% | 105 | Secondary |
| 1728 | [猫和老鼠 II](../problems/algorithms/1500-1999/1728_cat-and-mouse-ii.md) | Hard | `已刷` | 65.7% | 200 | Primary |
| 1743 | [从相邻元素对还原数组](../problems/algorithms/1500-1999/1743_restore-the-array-from-adjacent-pairs.md) | Medium | `已刷` | 69.9% | 136 | Primary |
| 1761 | [一个图中连通三元组的最小度数](../problems/algorithms/1500-1999/1761_minimum-degree-of-a-connected-trio-in-a-graph.md) | Hard | `已刷` | 55.9% | 106 | Primary |
| 1782 | [统计点对的数目](../problems/algorithms/1500-1999/1782_count-pairs-of-nodes.md) | Hard | `已刷` | 55.1% | 181 | Primary |
| 1791 | [找出星型图的中心节点](../problems/algorithms/1500-1999/1791_find-center-of-star-graph.md) | Easy | `已刷` | 81.9% | 96 | Primary |
| 1857 | [有向图中最大颜色值](../problems/algorithms/1500-1999/1857_largest-color-value-in-a-directed-graph.md) | Hard | `已刷` | 59.1% | 112 | Primary |
| 1938 | [查询最大基因差](../problems/algorithms/1500-1999/1938_maximum-genetic-difference-query.md) | Hard | `已刷` | 46.1% | 55 | Secondary |
| 1948 | [删除系统中的重复文件夹](../problems/algorithms/1500-1999/1948_delete-duplicate-folders-in-system.md) | Hard | `已刷` | 71.6% | 51 | Secondary |
| 1971 | [寻找图中是否存在路径](../problems/algorithms/1500-1999/1971_find-if-path-exists-in-graph.md) | Easy | `未刷` | 53.0% | 268 | Primary |
| 1976 | [到达目的地的方案数](../problems/algorithms/1500-1999/1976_number-of-ways-to-arrive-at-destination.md) | Medium | `已刷` | 45.6% | 166 | Primary |
| 2039 | [网络空闲的时刻](../problems/algorithms/2000-2499/2039_the-time-when-the-network-becomes-idle.md) | Medium | `已刷` | 56.5% | 136 | Primary |
| 2045 | [到达目的地的第二短时间](../problems/algorithms/2000-2499/2045_second-minimum-time-to-reach-destination.md) | Hard | `已刷` | 53.6% | 164 | Primary |
| 2050 | [并行课程 III](../problems/algorithms/2000-2499/2050_parallel-courses-iii.md) | Hard | `已刷` | 65.4% | 140 | Primary |
| 2059 | [转化数字的最小运算数](../problems/algorithms/2000-2499/2059_minimum-operations-to-convert-number.md) | Medium | `已刷` | 51.3% | 61 | Primary |
| 2065 | [最大化一张图中的路径价值](../problems/algorithms/2000-2499/2065_maximum-path-quality-of-a-graph.md) | Hard | `已刷` | 68.5% | 66 | Primary |
| 2076 | [处理含限制条件的好友请求](../problems/algorithms/2000-2499/2076_process-restricted-friend-requests.md) | Hard | `已刷` | 65.0% | 54 | Primary |
| 2092 | [找出知晓秘密的所有专家](../problems/algorithms/2000-2499/2092_find-all-people-with-secret.md) | Hard | `已刷` | 41.1% | 112 | Primary |
| 2097 | [合法重新排列数对](../problems/algorithms/2000-2499/2097_valid-arrangement-of-pairs.md) | Hard | `已刷` | 51.3% | 72 | Primary |
| 2101 | [引爆最多的炸弹](../problems/algorithms/2000-2499/2101_detonate-the-maximum-bombs.md) | Medium | `已刷` | 51.9% | 134 | Primary |
| 2115 | [从给定原材料中找到所有可以做出的菜](../problems/algorithms/2000-2499/2115_find-all-possible-recipes-from-given-supplies.md) | Medium | `已刷` | 53.2% | 82 | Primary |
| 2127 | [参加会议的最多员工数](../problems/algorithms/2000-2499/2127_maximum-employees-to-be-invited-to-a-meeting.md) | Hard | `已刷` | 54.2% | 259 | Primary |
| 2192 | [有向无环图中一个节点的所有祖先](../problems/algorithms/2000-2499/2192_all-ancestors-of-a-node-in-a-directed-acyclic-graph.md) | Medium | `已刷` | 57.9% | 103 | Primary |
| 2242 | [节点序列的最大得分](../problems/algorithms/2000-2499/2242_maximum-score-of-a-node-sequence.md) | Hard | `已刷` | 38.2% | 47 | Primary |
| 2285 | [道路的最大总重要性](../problems/algorithms/2000-2499/2285_maximum-total-importance-of-roads.md) | Medium | `已刷` | 59.6% | 30 | Primary |
| 2316 | [统计无向图中无法互相到达点对数](../problems/algorithms/2000-2499/2316_count-unreachable-pairs-of-nodes-in-an-undirected-graph.md) | Medium | `已刷` | 49.8% | 162 | Primary |
| 2328 | [网格图中递增路径的数目](../problems/algorithms/2000-2499/2328_number-of-increasing-paths-in-a-grid.md) | Hard | `已刷` | 54.6% | 71 | Secondary |
| 2359 | [找到离给定两个节点最近的节点](../problems/algorithms/2000-2499/2359_find-closest-node-to-given-two-nodes.md) | Medium | `已刷` | 41.8% | 56 | Primary |
| 2360 | [图中的最长环](../problems/algorithms/2000-2499/2360_longest-cycle-in-a-graph.md) | Hard | `已刷` | 47.8% | 85 | Primary |
| 2374 | [边积分最高的节点](../problems/algorithms/2000-2499/2374_node-with-highest-edge-score.md) | Medium | `已刷` | 51.1% | 36 | Primary |
| 2392 | [给定条件下构造矩阵](../problems/algorithms/2000-2499/2392_build-a-matrix-with-conditions.md) | Hard | `未刷` | 60.2% | 70 | Primary |
| 2421 | [好路径的数目](../problems/algorithms/2000-2499/2421_number-of-good-paths.md) | Hard | `已刷` | 48.5% | 124 | Primary |
| 2492 | [两个城市间路径的最小分数](../problems/algorithms/2000-2499/2492_minimum-score-of-a-path-between-two-cities.md) | Medium | `已刷` | 53.3% | 66 | Primary |
| 2493 | [将节点分成尽可能多的组](../problems/algorithms/2000-2499/2493_divide-nodes-into-the-maximum-number-of-groups.md) | Hard | `已刷` | 47.1% | 37 | Primary |
| 2497 | [图中最大星和](../problems/algorithms/2000-2499/2497_maximum-star-sum-of-a-graph.md) | Medium | `已刷` | 40.6% | 15 | Primary |
| 2508 | [添加边使所有节点度数都为偶数](../problems/algorithms/2500-2999/2508_add-edges-to-make-degrees-of-all-nodes-even.md) | Hard | `已刷` | 33.3% | 29 | Primary |
| 2608 | [图中的最短环](../problems/algorithms/2500-2999/2608_shortest-cycle-in-a-graph.md) | Hard | `已刷` | 47.5% | 45 | Primary |
| 2612 | [最少翻转操作数](../problems/algorithms/2500-2999/2612_minimum-reverse-operations.md) | Hard | `已刷` | 36.9% | 72 | Primary |
| 2662 | [前往目标的最小代价](../problems/algorithms/2500-2999/2662_minimum-cost-of-a-path-with-special-roads.md) | Medium | `已刷` | 44.1% | 59 | Primary |
| 2685 | [统计完全连通分量的数量](../problems/algorithms/2500-2999/2685_count-the-number-of-complete-components.md) | Medium | `已刷` | 76.6% | 65 | Primary |
| 2858 | [可以到达每一个节点的最少边反转次数](../problems/algorithms/2500-2999/2858_minimum-edge-reversals-so-every-node-is-reachable.md) | Hard | `新题2023+` | 68.1% | 23 | Primary |
| 2876 | [有向图访问计数](../problems/algorithms/2500-2999/2876_count-visited-nodes-in-a-directed-graph.md) | Hard | `新题2023+` | 47.9% | 30 | Primary |
| 2924 | [找到冠军 II](../problems/algorithms/2500-2999/2924_find-champion-ii.md) | Medium | `新题2023+` | 67.9% | 32 | Primary |
| 2998 | [使 X 和 Y 相等的最少操作次数](../problems/algorithms/2500-2999/2998_minimum-number-of-operations-to-make-x-and-y-equal.md) | Medium | `新题2023+` | 51.4% | 16 | Secondary |
| 3015 | [按距离统计房屋对数目 I](../problems/algorithms/3000-3499/3015_count-the-number-of-houses-at-a-certain-distance-i.md) | Medium | `新题2023+` | 49.9% | 15 | Primary |
| 3017 | [按距离统计房屋对数目 II](../problems/algorithms/3000-3499/3017_count-the-number-of-houses-at-a-certain-distance-ii.md) | Hard | `新题2023+` | 28.6% | 11 | Secondary |
| 3108 | [带权图里旅途的最小代价](../problems/algorithms/3000-3499/3108_minimum-cost-walk-in-weighted-graph.md) | Hard | `新题2023+` | 52.4% | 20 | Secondary |
| 3196 | [最大化子数组的总成本](../problems/algorithms/3000-3499/3196_maximize-total-cost-of-alternating-subarrays.md) | Medium | `新题2023+` | 40.4% | 29 | Primary |
| 3235 | [判断矩形的两个角落是否可达](../problems/algorithms/3000-3499/3235_check-if-the-rectangle-corner-is-reachable.md) | Hard | `新题2023+` | 40.2% | 51 | Secondary |
| 3243 | [新增道路查询后的最短距离 I](../problems/algorithms/3000-3499/3243_shortest-distance-after-road-addition-queries-i.md) | Medium | `新题2023+` | 57.1% | 83 | Primary |
| 3244 | [新增道路查询后的最短距离 II](../problems/algorithms/3000-3499/3244_shortest-distance-after-road-addition-queries-ii.md) | Hard | `新题2023+` | 47.5% | 52 | Primary |
| 3283 | [吃掉所有兵需要的最多移动次数](../problems/algorithms/3000-3499/3283_maximum-number-of-moves-to-kill-all-pawns.md) | Hard | `新题2023+` | 53.9% | 18 | Secondary |
| 3310 | [移除可疑的方法](../problems/algorithms/3000-3499/3310_remove-methods-from-project.md) | Medium | `新题2023+` | 58.2% | 37 | Primary |
| 3311 | [构造符合图结构的二维矩阵](../problems/algorithms/3000-3499/3311_construct-2d-grid-matching-graph-layout.md) | Hard | `新题2023+` | 38.4% | 17 | Primary |
| 3387 | [两天自由外汇交易后的最大货币数](../problems/algorithms/3000-3499/3387_maximize-amount-after-two-days-of-conversions.md) | Medium | `新题2023+` | 68.6% | 14 | Primary |
| 3419 | [图的最大边权的最小值](../problems/algorithms/3000-3499/3419_minimize-the-maximum-edge-weight-of-graph.md) | Medium | `新题2023+` | 52.5% | 11 | Primary |
| 3435 | [最短公共超序列的字母出现频率](../problems/algorithms/3000-3499/3435_frequencies-of-shortest-supersequences.md) | Hard | `新题2023+` | 40.2% | 10 | Primary |
| 3493 | [属性图](../problems/algorithms/3000-3499/3493_properties-graph.md) | Medium | `新题2023+` | 56.3% | 25 | Primary |
| 3528 | [单位转换 I](../problems/algorithms/3500-3999/3528_unit-conversion-i.md) | Medium | `新题2023+` | 48.9% | 9 | Primary |
| 3530 | [有向无环图中合法拓扑排序的最大利润](../problems/algorithms/3500-3999/3530_maximum-profit-from-valid-topological-order-in-dag.md) | Hard | `新题2023+` | 43.7% | 7 | Primary |
| 3532 | [针对图的路径存在性查询 I](../problems/algorithms/3500-3999/3532_path-existence-queries-in-a-graph-i.md) | Medium | `新题2023+` | 64.9% | 35 | Primary |
| 3534 | [针对图的路径存在性查询 II](../problems/algorithms/3500-3999/3534_path-existence-queries-in-a-graph-ii.md) | Hard | `新题2023+` | 59.3% | 29 | Secondary |
| 3543 | [K 条边路径的最大边权和](../problems/algorithms/3500-3999/3543_maximum-weighted-k-edge-path.md) | Medium | `新题2023+` | 30.8% | 11 | Primary |
| 3547 | [图中边值的最大和](../problems/algorithms/3500-3999/3547_maximum-sum-of-edge-values-in-a-graph.md) | Hard | `新题2023+` | 49.7% | 1 | Primary |
| 3600 | [升级后最大生成树稳定性](../problems/algorithms/3500-3999/3600_maximize-spanning-tree-stability-with-upgrades.md) | Hard | `新题2023+` | 61.1% | 33 | Primary |
| 3607 | [电网维护](../problems/algorithms/3500-3999/3607_power-grid-maintenance.md) | Medium | `新题2023+` | 52.1% | 43 | Secondary |
| 3608 | [包含 K 个连通分量需要的最小时间](../problems/algorithms/3500-3999/3608_minimum-time-for-k-connected-components.md) | Medium | `新题2023+` | 55.2% | 11 | Primary |
| 3613 | [最小化连通分量的最大成本](../problems/algorithms/3500-3999/3613_minimize-maximum-component-cost.md) | Medium | `新题2023+` | 48.7% | 15 | Primary |
| 3615 | [图中的最长回文路径](../problems/algorithms/3500-3999/3615_longest-palindromic-path-in-graph.md) | Hard | `新题2023+` | 40.9% | 7 | Secondary |
| 3620 | [恢复网络路径](../problems/algorithms/3500-3999/3620_network-recovery-pathways.md) | Hard | `新题2023+` | 51.2% | 24 | Primary |
| 3629 | [通过质数传送到达终点的最少跳跃次数](../problems/algorithms/3500-3999/3629_minimum-jumps-to-reach-end-via-prime-teleportation.md) | Medium | `新题2023+` | 38.4% | 28 | Secondary |
| 3666 | [使二进制字符串全为 1 的最少操作次数](../problems/algorithms/3500-3999/3666_minimum-operations-to-equalize-binary-string.md) | Hard | `新题2023+` | 44.7% | 28 | Primary |
| 3710 | [最大划分因子](../problems/algorithms/3500-3999/3710_maximum-partition-factor.md) | Hard | `新题2023+` | 48.6% | 6 | Primary |
| 3898 | [统计每个顶点的度](../problems/algorithms/3500-3999/3898_find-the-degree-of-each-vertex.md) | Easy | `新题2023+` | 88.8% | 4 | Primary |
| 3910 | [统计节点和为偶数的连通子图](../problems/algorithms/3500-3999/3910_count-connected-subgraphs-with-even-node-sum.md) | Hard | `新题2023+` | 65.7% | 1 | Primary |
| LCP 04 | [覆盖](../problems/cn_special/LCP/LCP_04_broken-board-dominoes.md) | Hard | `未刷` | 43.9% | 84 | Secondary |
| LCP 07 | [传递信息](../problems/cn_special/LCP/LCP_07_chuan-di-xin-xi.md) | Easy | `未刷` | 75.2% | 304 | Primary |
| LCP 09 | [最小跳跃次数](../problems/cn_special/LCP/LCP_09_zui-xiao-tiao-yue-ci-shu.md) | Hard | `未刷` | 32.9% | 104 | Secondary |
| LCP 16 | [游乐园的游览计划](../problems/cn_special/LCP/LCP_16_you-le-yuan-de-you-lan-ji-hua.md) | Hard | `未刷` | 38.1% | 32 | Secondary |
| LCP 21 | [追逐游戏](../problems/cn_special/LCP/LCP_21_Za25hA.md) | Hard | `未刷` | 41.6% | 33 | Primary |
| LCP 46 | [志愿者调配](../problems/cn_special/LCP/LCP_46_05ZEDJ.md) | Medium | `未刷` | 48.3% | 13 | Primary |
| LCP 54 | [夺回据点](../problems/cn_special/LCP/LCP_54_s5kipK.md) | Hard | `未刷` | 45.8% | 14 | Primary |
| LCP 62 | [交通枢纽](../problems/cn_special/LCP/LCP_62_D9PW8w.md) | Medium | `未刷` | 63.9% | 12 | Primary |
| LCP 63 | [弹珠游戏](../problems/cn_special/LCP/LCP_63_EXvqDp.md) | Medium | `未刷` | 33.0% | 22 | Secondary |
| LCR 028 | [扁平化多级双向链表](../problems/cn_special/LCR/LCR_028_Qv1Da2.md) | Medium | `未刷` | 60.7% | 90 | Primary |
| LCR 064 | [实现一个魔法字典](../problems/cn_special/LCR/LCR_064_US1pGT.md) | Medium | `未刷` | 61.4% | 55 | Secondary |
| LCR 086 | [分割回文串](../problems/cn_special/LCR/LCR_086_M99OJA.md) | Medium | `未刷` | 75.0% | 86 | Primary |
| LCR 103 | [零钱兑换](../problems/cn_special/LCR/LCR_103_gaM7Ch.md) | Medium | `未刷` | 53.8% | 114 | Primary |
| LCR 106 | [判断二分图](../problems/cn_special/LCR/LCR_106_vEAB3K.md) | Medium | `未刷` | 56.4% | 66 | Primary |
| LCR 108 | [单词接龙](../problems/cn_special/LCR/LCR_108_om3reC.md) | Hard | `未刷` | 58.8% | 46 | Primary |
| LCR 109 | [打开转盘锁](../problems/cn_special/LCR/LCR_109_zlDJc7.md) | Medium | `未刷` | 57.6% | 50 | Primary |
| LCR 110 | [所有可能的路径](../problems/cn_special/LCR/LCR_110_bP4bmD.md) | Medium | `未刷` | 80.7% | 70 | Primary |
| LCR 112 | [矩阵中的最长递增路径](../problems/cn_special/LCR/LCR_112_fpTFWP.md) | Hard | `未刷` | 57.8% | 60 | Secondary |
| LCR 113 | [课程表 II](../problems/cn_special/LCR/LCR_113_QA2IGt.md) | Medium | `未刷` | 57.1% | 65 | Primary |
| LCR 114 | [火星词典](../problems/cn_special/LCR/LCR_114_Jf1JuT.md) | Hard | `未刷` | 49.0% | 192 | Primary |
| LCR 115 | [序列重建](../problems/cn_special/LCR/LCR_115_ur2n8P.md) | Medium | `未刷` | 51.9% | 148 | Primary |
| LCR 116 | [省份数量](../problems/cn_special/LCR/LCR_116_bLyHh0.md) | Medium | `未刷` | 66.8% | 69 | Primary |
| LCR 117 | [相似字符串组](../problems/cn_special/LCR/LCR_117_H6lPxb.md) | Hard | `未刷` | 61.7% | 39 | Primary |
| LCR 118 | [冗余连接](../problems/cn_special/LCR/LCR_118_7LpjUW.md) | Medium | `未刷` | 69.9% | 65 | Primary |
| 面试题 04.01 | [节点间通路](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_04_01_route-between-nodes-lcci.md) | Medium | `未刷` | 52.8% | 99 | Primary |
| 面试题 17.07 | [婴儿名字](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_17_07_baby-names-lcci.md) | Medium | `未刷` | 43.0% | 79 | Primary |

### bipartite_matching_and_flow

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 785 | [判断二分图](../problems/algorithms/0500-0999/0785_is-graph-bipartite.md) | Medium | `未刷` | 56.5% | 605 | Primary |
| 1349 | [参加考试的最大学生数](../problems/algorithms/1000-1499/1349_maximum-students-taking-exam.md) | Hard | `已刷` | 63.6% | 251 | Secondary |
| 1434 | [每个人戴不同帽子的方案数](../problems/algorithms/1000-1499/1434_number-of-ways-to-wear-different-hats-to-each-other.md) | Hard | `已刷` | 55.6% | 131 | Secondary |
| 1595 | [连通两组点的最小成本](../problems/algorithms/1500-1999/1595_minimum-cost-to-connect-two-groups-of-points.md) | Hard | `已刷` | 65.5% | 161 | Secondary |
| 1605 | [给定行和列的和求可行矩阵](../problems/algorithms/1500-1999/1605_find-valid-matrix-given-row-and-column-sums.md) | Medium | `已刷` | 81.0% | 199 | Primary |
| 1879 | [两个数组最小的异或值之和](../problems/algorithms/1500-1999/1879_minimum-xor-sum-of-two-arrays.md) | Hard | `已刷` | 58.9% | 63 | Secondary |
| 1947 | [最大兼容性评分和](../problems/algorithms/1500-1999/1947_maximum-compatibility-score-sum.md) | Medium | `已刷` | 64.3% | 60 | Secondary |

### tree_hierarchy_lca_and_graph_dp

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 94 | [二叉树的中序遍历](../problems/algorithms/0001-0499/0094_binary-tree-inorder-traversal.md) | Easy | `已刷` | 78.3% | 2507 | Primary |
| 95 | [不同的二叉搜索树 II](../problems/algorithms/0001-0499/0095_unique-binary-search-trees-ii.md) | Medium | `已刷` | 74.7% | 1674 | Primary |
| 96 | [不同的二叉搜索树](../problems/algorithms/0001-0499/0096_unique-binary-search-trees.md) | Medium | `已刷` | 71.4% | 2755 | Primary |
| 98 | [验证二叉搜索树](../problems/algorithms/0001-0499/0098_validate-binary-search-tree.md) | Medium | `已刷` | 41.7% | 2846 | Primary |
| 99 | [恢复二叉搜索树](../problems/algorithms/0001-0499/0099_recover-binary-search-tree.md) | Medium | `已刷` | 61.9% | 1066 | Primary |
| 100 | [相同的树](../problems/algorithms/0001-0499/0100_same-tree.md) | Easy | `已刷` | 64.3% | 1324 | Primary |
| 101 | [对称二叉树](../problems/algorithms/0001-0499/0101_symmetric-tree.md) | Easy | `已刷` | 64.1% | 3217 | Primary |
| 102 | [二叉树的层序遍历](../problems/algorithms/0001-0499/0102_binary-tree-level-order-traversal.md) | Medium | `已刷` | 70.9% | 2370 | Primary |
| 103 | [二叉树的锯齿形层序遍历](../problems/algorithms/0001-0499/0103_binary-tree-zigzag-level-order-traversal.md) | Medium | `已刷` | 61.2% | 1039 | Primary |
| 104 | [二叉树的最大深度](../problems/algorithms/0001-0499/0104_maximum-depth-of-binary-tree.md) | Easy | `已刷` | 79.1% | 2174 | Primary |
| 105 | [从前序与中序遍历序列构造二叉树](../problems/algorithms/0001-0499/0105_construct-binary-tree-from-preorder-and-inorder-traversal.md) | Medium | `已刷` | 73.3% | 2836 | Primary |
| 106 | [从中序与后序遍历序列构造二叉树](../problems/algorithms/0001-0499/0106_construct-binary-tree-from-inorder-and-postorder-traversal.md) | Medium | `已刷` | 73.1% | 1427 | Primary |
| 107 | [二叉树的层序遍历 II](../problems/algorithms/0001-0499/0107_binary-tree-level-order-traversal-ii.md) | Medium | `已刷` | 75.6% | 868 | Primary |
| 108 | [将有序数组转换为二叉搜索树](../problems/algorithms/0001-0499/0108_convert-sorted-array-to-binary-search-tree.md) | Easy | `已刷` | 80.6% | 1856 | Primary |
| 109 | [有序链表转换二叉搜索树](../problems/algorithms/0001-0499/0109_convert-sorted-list-to-binary-search-tree.md) | Medium | `已刷` | 77.2% | 985 | Primary |
| 110 | [平衡二叉树](../problems/algorithms/0001-0499/0110_balanced-binary-tree.md) | Easy | `已刷` | 60.3% | 1736 | Primary |
| 111 | [二叉树的最小深度](../problems/algorithms/0001-0499/0111_minimum-depth-of-binary-tree.md) | Easy | `已刷` | 57.1% | 1359 | Primary |
| 112 | [路径总和](../problems/algorithms/0001-0499/0112_path-sum.md) | Easy | `已刷` | 56.2% | 1564 | Primary |
| 113 | [路径总和 II](../problems/algorithms/0001-0499/0113_path-sum-ii.md) | Medium | `已刷` | 64.4% | 1257 | Primary |
| 114 | [二叉树展开为链表](../problems/algorithms/0001-0499/0114_flatten-binary-tree-to-linked-list.md) | Medium | `已刷` | 76.2% | 2075 | Primary |
| 116 | [填充每个节点的下一个右侧节点指针](../problems/algorithms/0001-0499/0116_populating-next-right-pointers-in-each-node.md) | Medium | `已刷` | 74.9% | 1244 | Primary |
| 117 | [填充每个节点的下一个右侧节点指针 II](../problems/algorithms/0001-0499/0117_populating-next-right-pointers-in-each-node-ii.md) | Medium | `已刷` | 73.1% | 972 | Primary |
| 124 | [二叉树中的最大路径和](../problems/algorithms/0001-0499/0124_binary-tree-maximum-path-sum.md) | Hard | `已刷` | 48.6% | 2646 | Primary |
| 129 | [求根节点到叶节点数字之和](../problems/algorithms/0001-0499/0129_sum-root-to-leaf-numbers.md) | Medium | `已刷` | 72.0% | 876 | Primary |
| 144 | [二叉树的前序遍历](../problems/algorithms/0001-0499/0144_binary-tree-preorder-traversal.md) | Easy | `已刷` | 73.5% | 1424 | Primary |
| 145 | [二叉树的后序遍历](../problems/algorithms/0001-0499/0145_binary-tree-postorder-traversal.md) | Easy | `已刷` | 77.9% | 1296 | Primary |
| 173 | [二叉搜索树迭代器](../problems/algorithms/0001-0499/0173_binary-search-tree-iterator.md) | Medium | `已刷` | 83.0% | 864 | Primary |
| 199 | [二叉树的右视图](../problems/algorithms/0001-0499/0199_binary-tree-right-side-view.md) | Medium | `已刷` | 74.1% | 1384 | Primary |
| 222 | [完全二叉树的节点个数](../problems/algorithms/0001-0499/0222_count-complete-tree-nodes.md) | Medium | `已刷` | 81.4% | 1340 | Secondary |
| 226 | [翻转二叉树](../problems/algorithms/0001-0499/0226_invert-binary-tree.md) | Easy | `已刷` | 82.6% | 2140 | Primary |
| 230 | [二叉搜索树中第 K 小的元素](../problems/algorithms/0001-0499/0230_kth-smallest-element-in-a-bst.md) | Medium | `未刷` | 79.8% | 1149 | Primary |
| 235 | [二叉搜索树的最近公共祖先](../problems/algorithms/0001-0499/0235_lowest-common-ancestor-of-a-binary-search-tree.md) | Medium | `已刷` | 72.8% | 1377 | Primary |
| 236 | [二叉树的最近公共祖先](../problems/algorithms/0001-0499/0236_lowest-common-ancestor-of-a-binary-tree.md) | Medium | `未刷` | 75.6% | 3320 | Primary |
| 257 | [二叉树的所有路径](../problems/algorithms/0001-0499/0257_binary-tree-paths.md) | Easy | `已刷` | 71.6% | 1325 | Primary |
| 297 | [二叉树的序列化与反序列化](../problems/algorithms/0001-0499/0297_serialize-and-deserialize-binary-tree.md) | Hard | `已刷` | 60.0% | 1342 | Primary |
| 331 | [验证二叉树的前序序列化](../problems/algorithms/0001-0499/0331_verify-preorder-serialization-of-a-binary-tree.md) | Medium | `未刷` | 50.3% | 556 | Secondary |
| 337 | [打家劫舍 III](../problems/algorithms/0001-0499/0337_house-robber-iii.md) | Medium | `未刷` | 62.7% | 2214 | Primary |
| 341 | [扁平化嵌套列表迭代器](../problems/algorithms/0001-0499/0341_flatten-nested-list-iterator.md) | Medium | `未刷` | 72.9% | 586 | Primary |
| 404 | [左叶子之和](../problems/algorithms/0001-0499/0404_sum-of-left-leaves.md) | Easy | `已刷` | 64.2% | 821 | Primary |
| 427 | [建立四叉树](../problems/algorithms/0001-0499/0427_construct-quad-tree.md) | Medium | `未刷` | 74.3% | 269 | Secondary |
| 429 | [N 叉树的层序遍历](../problems/algorithms/0001-0499/0429_n-ary-tree-level-order-traversal.md) | Medium | `已刷` | 74.3% | 529 | Primary |
| 437 | [路径总和 III](../problems/algorithms/0001-0499/0437_path-sum-iii.md) | Medium | `已刷` | 49.6% | 2398 | Primary |
| 449 | [序列化和反序列化二叉搜索树](../problems/algorithms/0001-0499/0449_serialize-and-deserialize-bst.md) | Medium | `未刷` | 62.5% | 577 | Primary |
| 450 | [删除二叉搜索树中的节点](../problems/algorithms/0001-0499/0450_delete-node-in-a-bst.md) | Medium | `未刷` | 53.3% | 1524 | Primary |
| 501 | [二叉搜索树中的众数](../problems/algorithms/0500-0999/0501_find-mode-in-binary-search-tree.md) | Easy | `已刷` | 56.7% | 844 | Primary |
| 508 | [出现次数最多的子树元素和](../problems/algorithms/0500-0999/0508_most-frequent-subtree-sum.md) | Medium | `未刷` | 76.6% | 279 | Primary |
| 513 | [找树左下角的值](../problems/algorithms/0500-0999/0513_find-bottom-left-tree-value.md) | Medium | `未刷` | 73.9% | 666 | Primary |
| 515 | [在每个树行中找最大值](../problems/algorithms/0500-0999/0515_find-largest-value-in-each-tree-row.md) | Medium | `未刷` | 66.7% | 419 | Primary |
| 530 | [二叉搜索树的最小绝对差](../problems/algorithms/0500-0999/0530_minimum-absolute-difference-in-bst.md) | Easy | `已刷` | 63.0% | 682 | Primary |
| 538 | [把二叉搜索树转换为累加树](../problems/algorithms/0500-0999/0538_convert-bst-to-greater-tree.md) | Medium | `已刷` | 78.8% | 1119 | Primary |
| 543 | [二叉树的直径](../problems/algorithms/0500-0999/0543_diameter-of-binary-tree.md) | Easy | `已刷` | 64.5% | 1998 | Primary |
| 558 | [四叉树交集](../problems/algorithms/0500-0999/0558_logical-or-of-two-binary-grids-represented-as-quad-trees.md) | Medium | `未刷` | 62.6% | 108 | Secondary |
| 559 | [N 叉树的最大深度](../problems/algorithms/0500-0999/0559_maximum-depth-of-n-ary-tree.md) | Easy | `未刷` | 75.6% | 418 | Primary |
| 563 | [二叉树的坡度](../problems/algorithms/0500-0999/0563_binary-tree-tilt.md) | Easy | `未刷` | 68.1% | 344 | Primary |
| 572 | [另一棵树的子树](../problems/algorithms/0500-0999/0572_subtree-of-another-tree.md) | Easy | `未刷` | 49.5% | 1203 | Primary |
| 589 | [N 叉树的前序遍历](../problems/algorithms/0500-0999/0589_n-ary-tree-preorder-traversal.md) | Easy | `未刷` | 76.3% | 432 | Primary |
| 590 | [N 叉树的后序遍历](../problems/algorithms/0500-0999/0590_n-ary-tree-postorder-traversal.md) | Easy | `未刷` | 80.0% | 348 | Primary |
| 606 | [根据二叉树创建字符串](../problems/algorithms/0500-0999/0606_construct-string-from-binary-tree.md) | Medium | `未刷` | 62.1% | 427 | Primary |
| 617 | [合并二叉树](../problems/algorithms/0500-0999/0617_merge-two-binary-trees.md) | Easy | `未刷` | 79.6% | 1527 | Primary |
| 623 | [在二叉树中增加一行](../problems/algorithms/0500-0999/0623_add-one-row-to-tree.md) | Medium | `未刷` | 60.4% | 250 | Primary |
| 637 | [二叉树的层平均值](../problems/algorithms/0500-0999/0637_average-of-levels-in-binary-tree.md) | Easy | `未刷` | 72.1% | 572 | Primary |
| 652 | [寻找重复的子树](../problems/algorithms/0500-0999/0652_find-duplicate-subtrees.md) | Medium | `未刷` | 61.8% | 799 | Primary |
| 653 | [两数之和 IV - 输入二叉搜索树](../problems/algorithms/0500-0999/0653_two-sum-iv-input-is-a-bst.md) | Easy | `未刷` | 63.9% | 547 | Primary |
| 654 | [最大二叉树](../problems/algorithms/0500-0999/0654_maximum-binary-tree.md) | Medium | `未刷` | 82.2% | 909 | Secondary |
| 655 | [输出二叉树](../problems/algorithms/0500-0999/0655_print-binary-tree.md) | Medium | `未刷` | 70.0% | 229 | Primary |
| 662 | [二叉树最大宽度](../problems/algorithms/0500-0999/0662_maximum-width-of-binary-tree.md) | Medium | `未刷` | 46.0% | 744 | Primary |
| 669 | [修剪二叉搜索树](../problems/algorithms/0500-0999/0669_trim-a-binary-search-tree.md) | Medium | `未刷` | 67.3% | 1049 | Primary |
| 671 | [二叉树中第二小的节点](../problems/algorithms/0500-0999/0671_second-minimum-node-in-a-binary-tree.md) | Easy | `未刷` | 48.6% | 340 | Primary |
| 687 | [最长同值路径](../problems/algorithms/0500-0999/0687_longest-univalue-path.md) | Medium | `未刷` | 49.3% | 862 | Primary |
| 690 | [员工的重要性](../problems/algorithms/0500-0999/0690_employee-importance.md) | Medium | `未刷` | 69.5% | 350 | Primary |
| 700 | [二叉搜索树中的搜索](../problems/algorithms/0500-0999/0700_search-in-a-binary-search-tree.md) | Easy | `未刷` | 79.2% | 535 | Primary |
| 701 | [二叉搜索树中的插入操作](../problems/algorithms/0500-0999/0701_insert-into-a-binary-search-tree.md) | Medium | `未刷` | 69.5% | 642 | Primary |
| 703 | [数据流中的第 K 大元素](../problems/algorithms/0500-0999/0703_kth-largest-element-in-a-stream.md) | Easy | `未刷` | 53.7% | 542 | Secondary |
| 783 | [二叉搜索树节点最小距离](../problems/algorithms/0500-0999/0783_minimum-distance-between-bst-nodes.md) | Easy | `未刷` | 61.0% | 310 | Primary |
| 814 | [二叉树剪枝](../problems/algorithms/0500-0999/0814_binary-tree-pruning.md) | Medium | `未刷` | 71.4% | 411 | Primary |
| 834 | [树中距离之和](../problems/algorithms/0500-0999/0834_sum-of-distances-in-tree.md) | Hard | `未刷` | 62.2% | 555 | Primary |
| 863 | [二叉树中所有距离为 K 的结点](../problems/algorithms/0500-0999/0863_all-nodes-distance-k-in-binary-tree.md) | Medium | `未刷` | 62.2% | 761 | Primary |
| 865 | [具有所有最深节点的最小子树](../problems/algorithms/0500-0999/0865_smallest-subtree-with-all-the-deepest-nodes.md) | Medium | `未刷` | 76.7% | 295 | Primary |
| 872 | [叶子相似的树](../problems/algorithms/0500-0999/0872_leaf-similar-trees.md) | Easy | `未刷` | 65.6% | 274 | Primary |
| 889 | [从前序与后序遍历序列构造二叉树](../problems/algorithms/0500-0999/0889_construct-binary-tree-from-preorder-and-postorder-traversal.md) | Medium | `未刷` | 70.8% | 440 | Primary |
| 894 | [所有可能的真二叉树](../problems/algorithms/0500-0999/0894_all-possible-full-binary-trees.md) | Medium | `未刷` | 80.4% | 435 | Primary |
| 897 | [递增顺序搜索树](../problems/algorithms/0500-0999/0897_increasing-order-search-tree.md) | Easy | `未刷` | 73.8% | 376 | Primary |
| 919 | [完全二叉树插入器](../problems/algorithms/0500-0999/0919_complete-binary-tree-inserter.md) | Medium | `未刷` | 67.7% | 186 | Primary |
| 938 | [二叉搜索树的范围和](../problems/algorithms/0500-0999/0938_range-sum-of-bst.md) | Easy | `未刷` | 83.4% | 415 | Primary |
| 951 | [翻转等价二叉树](../problems/algorithms/0500-0999/0951_flip-equivalent-binary-trees.md) | Medium | `未刷` | 66.2% | 205 | Primary |
| 958 | [二叉树的完全性检验](../problems/algorithms/0500-0999/0958_check-completeness-of-a-binary-tree.md) | Medium | `未刷` | 56.4% | 338 | Primary |
| 965 | [单值二叉树](../problems/algorithms/0500-0999/0965_univalued-binary-tree.md) | Easy | `未刷` | 70.5% | 233 | Primary |
| 968 | [监控二叉树](../problems/algorithms/0500-0999/0968_binary-tree-cameras.md) | Hard | `未刷` | 53.3% | 833 | Primary |
| 971 | [翻转二叉树以匹配先序遍历](../problems/algorithms/0500-0999/0971_flip-binary-tree-to-match-preorder-traversal.md) | Medium | `未刷` | 50.3% | 137 | Primary |
| 979 | [在二叉树中分配硬币](../problems/algorithms/0500-0999/0979_distribute-coins-in-binary-tree.md) | Medium | `未刷` | 77.2% | 591 | Primary |
| 987 | [二叉树的垂序遍历](../problems/algorithms/0500-0999/0987_vertical-order-traversal-of-a-binary-tree.md) | Hard | `未刷` | 58.7% | 346 | Primary |
| 988 | [从叶结点开始的最小字符串](../problems/algorithms/0500-0999/0988_smallest-string-starting-from-leaf.md) | Medium | `未刷` | 56.1% | 151 | Primary |
| 993 | [二叉树的堂兄弟节点](../problems/algorithms/0500-0999/0993_cousins-in-binary-tree.md) | Easy | `未刷` | 60.0% | 370 | Primary |
| 998 | [最大二叉树 II](../problems/algorithms/0500-0999/0998_maximum-binary-tree-ii.md) | Medium | `未刷` | 70.5% | 158 | Primary |
| 1008 | [前序遍历构造二叉搜索树](../problems/algorithms/1000-1499/1008_construct-binary-search-tree-from-preorder-traversal.md) | Medium | `未刷` | 72.3% | 331 | Secondary |
| 1022 | [从根到叶的二进制数之和](../problems/algorithms/1000-1499/1022_sum-of-root-to-leaf-binary-numbers.md) | Easy | `未刷` | 76.1% | 290 | Primary |
| 1026 | [节点与其祖先之间的最大差值](../problems/algorithms/1000-1499/1026_maximum-difference-between-node-and-ancestor.md) | Medium | `未刷` | 78.5% | 316 | Primary |
| 1028 | [从先序遍历还原二叉树](../problems/algorithms/1000-1499/1028_recover-a-tree-from-preorder-traversal.md) | Hard | `未刷` | 73.3% | 278 | Primary |
| 1038 | [从二叉搜索树到更大和树](../problems/algorithms/1000-1499/1038_binary-search-tree-to-greater-sum-tree.md) | Medium | `已刷` | 83.9% | 311 | Primary |
| 1080 | [根到叶路径上的不足节点](../problems/algorithms/1000-1499/1080_insufficient-nodes-in-root-to-leaf-paths.md) | Medium | `已刷` | 64.2% | 211 | Primary |
| 1104 | [二叉树寻路](../problems/algorithms/1000-1499/1104_path-in-zigzag-labelled-binary-tree.md) | Medium | `已刷` | 75.9% | 234 | Primary |
| 1110 | [删点成林](../problems/algorithms/1000-1499/1110_delete-nodes-and-return-forest.md) | Medium | `已刷` | 70.0% | 388 | Primary |
| 1123 | [最深叶节点的最近公共祖先](../problems/algorithms/1000-1499/1123_lowest-common-ancestor-of-deepest-leaves.md) | Medium | `已刷` | 79.3% | 370 | Primary |
| 1145 | [二叉树着色游戏](../problems/algorithms/1000-1499/1145_binary-tree-coloring-game.md) | Medium | `已刷` | 55.6% | 240 | Primary |
| 1161 | [最大层内元素和](../problems/algorithms/1000-1499/1161_maximum-level-sum-of-a-binary-tree.md) | Medium | `已刷` | 67.7% | 176 | Primary |
| 1261 | [在受污染的二叉树中查找元素](../problems/algorithms/1000-1499/1261_find-elements-in-a-contaminated-binary-tree.md) | Medium | `已刷` | 79.5% | 87 | Primary |
| 1302 | [层数最深叶子节点的和](../problems/algorithms/1000-1499/1302_deepest-leaves-sum.md) | Medium | `已刷` | 85.7% | 189 | Primary |
| 1305 | [两棵二叉搜索树中的所有元素](../problems/algorithms/1000-1499/1305_all-elements-in-two-binary-search-trees.md) | Medium | `已刷` | 78.2% | 198 | Primary |
| 1315 | [祖父节点值为偶数的节点和](../problems/algorithms/1000-1499/1315_sum-of-nodes-with-even-valued-grandparent.md) | Medium | `已刷` | 82.9% | 122 | Primary |
| 1325 | [删除给定值的叶子节点](../problems/algorithms/1000-1499/1325_delete-leaves-with-a-given-value.md) | Medium | `已刷` | 74.6% | 153 | Primary |
| 1339 | [分裂二叉树的最大乘积](../problems/algorithms/1000-1499/1339_maximum-product-of-splitted-binary-tree.md) | Medium | `已刷` | 49.9% | 148 | Primary |
| 1361 | [验证二叉树](../problems/algorithms/1000-1499/1361_validate-binary-tree-nodes.md) | Medium | `已刷` | 41.0% | 143 | Primary |
| 1367 | [二叉树中的链表](../problems/algorithms/1000-1499/1367_linked-list-in-binary-tree.md) | Medium | `已刷` | 47.8% | 241 | Primary |
| 1372 | [二叉树中的最长交错路径](../problems/algorithms/1000-1499/1372_longest-zigzag-path-in-a-binary-tree.md) | Medium | `已刷` | 61.2% | 234 | Primary |
| 1373 | [二叉搜索子树的最大键值和](../problems/algorithms/1000-1499/1373_maximum-sum-bst-in-binary-tree.md) | Hard | `已刷` | 50.2% | 238 | Primary |
| 1376 | [通知所有员工所需的时间](../problems/algorithms/1000-1499/1376_time-needed-to-inform-all-employees.md) | Medium | `已刷` | 60.3% | 241 | Primary |
| 1377 | [T 秒后青蛙的位置](../problems/algorithms/1000-1499/1377_frog-position-after-t-seconds.md) | Hard | `已刷` | 43.1% | 136 | Primary |
| 1379 | [找出克隆二叉树中的相同节点](../problems/algorithms/1000-1499/1379_find-a-corresponding-node-of-a-binary-tree-in-a-clone-of-that-tree.md) | Easy | `未刷` | 85.4% | 111 | Primary |
| 1382 | [将二叉搜索树变平衡](../problems/algorithms/1000-1499/1382_balance-a-binary-search-tree.md) | Medium | `已刷` | 77.9% | 269 | Primary |
| 1443 | [收集树上所有苹果的最少时间](../problems/algorithms/1000-1499/1443_minimum-time-to-collect-all-apples-in-a-tree.md) | Medium | `已刷` | 47.6% | 116 | Primary |
| 1448 | [统计二叉树中好节点的数目](../problems/algorithms/1000-1499/1448_count-good-nodes-in-binary-tree.md) | Medium | `已刷` | 73.4% | 222 | Primary |
| 1457 | [二叉树中的伪回文路径](../problems/algorithms/1000-1499/1457_pseudo-palindromic-paths-in-a-binary-tree.md) | Medium | `已刷` | 68.8% | 161 | Primary |
| 1483 | [树节点的第 K 个祖先](../problems/algorithms/1000-1499/1483_kth-ancestor-of-a-tree-node.md) | Hard | `已刷` | 50.1% | 296 | Primary |
| 1519 | [子树中标签相同的节点数](../problems/algorithms/1500-1999/1519_number-of-nodes-in-the-sub-tree-with-the-same-label.md) | Medium | `已刷` | 37.2% | 88 | Primary |
| 1530 | [好叶子节点对的数量](../problems/algorithms/1500-1999/1530_number-of-good-leaf-nodes-pairs.md) | Medium | `已刷` | 62.5% | 174 | Primary |
| 1569 | [将子数组重新排列得到同一个二叉搜索树的方案数](../problems/algorithms/1500-1999/1569_number-of-ways-to-reorder-array-to-get-same-bst.md) | Hard | `已刷` | 61.3% | 93 | Primary |
| 1600 | [王位继承顺序](../problems/algorithms/1500-1999/1600_throne-inheritance.md) | Medium | `已刷` | 69.4% | 110 | Primary |
| 1609 | [奇偶树](../problems/algorithms/1500-1999/1609_even-odd-tree.md) | Medium | `已刷` | 59.7% | 122 | Primary |
| 1617 | [统计子树中城市之间最大距离](../problems/algorithms/1500-1999/1617_count-subtrees-with-max-distance-between-cities.md) | Hard | `已刷` | 77.6% | 187 | Primary |
| 1766 | [互质树](../problems/algorithms/1500-1999/1766_tree-of-coprimes.md) | Hard | `已刷` | 51.1% | 76 | Secondary |
| 1916 | [统计为蚁群构筑房间的不同顺序](../problems/algorithms/1500-1999/1916_count-ways-to-build-rooms-in-an-ant-colony.md) | Hard | `已刷` | 60.8% | 52 | Primary |
| 1932 | [合并多棵二叉搜索树](../problems/algorithms/1500-1999/1932_merge-bsts-to-create-single-bst.md) | Hard | `已刷` | 36.3% | 41 | Primary |
| 1993 | [树上的操作](../problems/algorithms/1500-1999/1993_operations-on-tree.md) | Medium | `已刷` | 53.5% | 87 | Primary |
| 2003 | [每棵子树内缺失的最小基因值](../problems/algorithms/2000-2499/2003_smallest-missing-genetic-value-in-each-subtree.md) | Hard | `已刷` | 59.3% | 175 | Primary |
| 2049 | [统计最高分的节点数目](../problems/algorithms/2000-2499/2049_count-nodes-with-the-highest-score.md) | Medium | `已刷` | 52.0% | 173 | Primary |
| 2096 | [从二叉树一个节点到另一个节点每一步的方向](../problems/algorithms/2000-2499/2096_step-by-step-directions-from-a-binary-tree-node-to-another.md) | Medium | `已刷` | 49.6% | 121 | Primary |
| 2196 | [根据描述创建二叉树](../problems/algorithms/2000-2499/2196_create-binary-tree-from-descriptions.md) | Medium | `已刷` | 77.8% | 75 | Primary |
| 2236 | [判断根结点是否等于子结点之和](../problems/algorithms/2000-2499/2236_root-equals-sum-of-children.md) | Easy | `未刷` | 78.2% | 154 | Primary |
| 2246 | [相邻字符不同的最长路径](../problems/algorithms/2000-2499/2246_longest-path-with-different-adjacent-characters.md) | Hard | `已刷` | 53.2% | 121 | Primary |
| 2265 | [统计值等于子树平均值的节点数](../problems/algorithms/2000-2499/2265_count-nodes-equal-to-average-of-subtree.md) | Medium | `已刷` | 85.3% | 73 | Primary |
| 2322 | [从树中删除边的最小分数](../problems/algorithms/2000-2499/2322_minimum-score-after-removals-on-a-tree.md) | Hard | `已刷` | 69.8% | 85 | Primary |
| 2331 | [计算布尔二叉树的值](../problems/algorithms/2000-2499/2331_evaluate-boolean-binary-tree.md) | Easy | `已刷` | 82.2% | 127 | Primary |
| 2368 | [受限条件下可到达节点的数目](../problems/algorithms/2000-2499/2368_reachable-nodes-with-restrictions.md) | Medium | `已刷` | 58.4% | 78 | Primary |
| 2385 | [感染二叉树需要的总时间](../problems/algorithms/2000-2499/2385_amount-of-time-for-binary-tree-to-be-infected.md) | Medium | `未刷` | 52.1% | 128 | Primary |
| 2415 | [反转二叉树的奇数层](../problems/algorithms/2000-2499/2415_reverse-odd-levels-of-binary-tree.md) | Medium | `已刷` | 79.9% | 96 | Primary |
| 2440 | [创建价值相同的连通块](../problems/algorithms/2000-2499/2440_create-components-with-same-value.md) | Hard | `已刷` | 62.4% | 42 | Primary |
| 2458 | [移除子树后的二叉树高度](../problems/algorithms/2000-2499/2458_height-of-binary-tree-after-subtree-removal-queries.md) | Hard | `已刷` | 45.6% | 59 | Primary |
| 2467 | [树上最大得分和路径](../problems/algorithms/2000-2499/2467_most-profitable-path-in-a-tree.md) | Medium | `已刷` | 53.3% | 46 | Primary |
| 2471 | [逐层排序二叉树所需的最少操作数目](../problems/algorithms/2000-2499/2471_minimum-number-of-operations-to-sort-a-binary-tree-by-level.md) | Medium | `已刷` | 60.7% | 54 | Primary |
| 2476 | [二叉搜索树最近节点查询](../problems/algorithms/2000-2499/2476_closest-nodes-queries-in-a-binary-search-tree.md) | Medium | `已刷` | 52.8% | 104 | Primary |
| 2477 | [到达首都的最少油耗](../problems/algorithms/2000-2499/2477_minimum-fuel-cost-to-report-to-the-capital.md) | Medium | `已刷` | 64.1% | 185 | Primary |
| 2509 | [查询树中环的长度](../problems/algorithms/2500-2999/2509_cycle-length-queries-in-a-tree.md) | Hard | `已刷` | 67.3% | 36 | Primary |
| 2538 | [最大价值和与最小价值和的差值](../problems/algorithms/2500-2999/2538_difference-between-maximum-and-minimum-price-sum.md) | Hard | `已刷` | 49.1% | 60 | Primary |
| 2581 | [统计可能的树根数目](../problems/algorithms/2500-2999/2581_count-number-of-possible-root-nodes.md) | Hard | `未刷` | 63.7% | 96 | Primary |
| 2583 | [二叉树中的第 K 大层和](../problems/algorithms/2500-2999/2583_kth-largest-sum-in-a-binary-tree.md) | Medium | `未刷` | 54.4% | 48 | Primary |
| 2603 | [收集树中金币](../problems/algorithms/2500-2999/2603_collect-coins-in-a-tree.md) | Hard | `已刷` | 58.2% | 155 | Primary |
| 2641 | [二叉树的堂兄弟节点 II](../problems/algorithms/2500-2999/2641_cousins-in-binary-tree-ii.md) | Medium | `已刷` | 76.9% | 81 | Primary |
| 2646 | [最小化旅行的价格总和](../problems/algorithms/2500-2999/2646_minimize-the-total-price-of-the-trips.md) | Hard | `已刷` | 69.8% | 134 | Primary |
| 2673 | [使二叉树所有路径值相等的最小代价](../problems/algorithms/2500-2999/2673_make-costs-of-paths-equal-in-a-binary-tree.md) | Medium | `已刷` | 71.1% | 96 | Primary |
| 2791 | [树中可以形成回文的路径数](../problems/algorithms/2500-2999/2791_count-paths-that-can-form-a-palindrome-in-a-tree.md) | Hard | `新题2023+` | 55.3% | 54 | Primary |
| 2846 | [边权重均等查询](../problems/algorithms/2500-2999/2846_minimum-edge-weight-equilibrium-queries-in-a-tree.md) | Hard | `新题2023+` | 61.2% | 70 | Primary |
| 2867 | [统计树中的合法路径数目](../problems/algorithms/2500-2999/2867_count-valid-paths-in-a-tree.md) | Hard | `新题2023+` | 50.0% | 84 | Primary |
| 2872 | [可以被 K 整除连通块的最大数目](../problems/algorithms/2500-2999/2872_maximum-number-of-k-divisible-components.md) | Hard | `新题2023+` | 73.4% | 34 | Primary |
| 2920 | [收集所有金币可获得的最大积分](../problems/algorithms/2500-2999/2920_maximum-points-after-collecting-coins-from-all-nodes.md) | Hard | `新题2023+` | 54.0% | 46 | Primary |
| 2925 | [在树上执行操作以后得到的最大分数](../problems/algorithms/2500-2999/2925_maximum-score-after-applying-operations-on-a-tree.md) | Medium | `新题2023+` | 49.9% | 32 | Primary |
| 2973 | [树中每个节点放置的金币数目](../problems/algorithms/2500-2999/2973_find-number-of-coins-to-place-in-tree-nodes.md) | Hard | `新题2023+` | 47.3% | 9 | Primary |
| 3067 | [在带权树网络中统计可连接服务器对数目](../problems/algorithms/3000-3499/3067_count-pairs-of-connectable-servers-in-a-weighted-tree-network.md) | Medium | `新题2023+` | 73.5% | 62 | Primary |
| 3068 | [最大节点价值之和](../problems/algorithms/3000-3499/3068_find-the-maximum-sum-of-node-values.md) | Hard | `新题2023+` | 65.9% | 62 | Primary |
| 3203 | [合并两棵树后的最小直径](../problems/algorithms/3000-3499/3203_find-minimum-diameter-after-merging-two-trees.md) | Hard | `新题2023+` | 38.2% | 29 | Primary |
| 3241 | [标记所有节点需要的时间](../problems/algorithms/3000-3499/3241_time-taken-to-mark-all-nodes.md) | Hard | `新题2023+` | 37.7% | 11 | Primary |
| 3249 | [统计好节点的数目](../problems/algorithms/3000-3499/3249_count-the-number-of-good-nodes.md) | Medium | `新题2023+` | 59.3% | 57 | Primary |
| 3319 | [第 K 大的完美二叉子树的大小](../problems/algorithms/3000-3499/3319_k-th-largest-perfect-subtree-size-in-binary-tree.md) | Medium | `新题2023+` | 64.5% | 18 | Primary |
| 3327 | [判断 DFS 字符串是否是回文串](../problems/algorithms/3000-3499/3327_check-if-dfs-strings-are-palindromes.md) | Hard | `新题2023+` | 30.5% | 20 | Primary |
| 3331 | [修改后子树的大小](../problems/algorithms/3000-3499/3331_find-subtree-sizes-after-changes.md) | Medium | `新题2023+` | 57.6% | 17 | Primary |
| 3367 | [移除边之后的权重最大和](../problems/algorithms/3000-3499/3367_maximize-sum-of-weights-after-edge-removals.md) | Hard | `新题2023+` | 31.4% | 5 | Primary |
| 3372 | [连接两棵树后最大目标节点数目 I](../problems/algorithms/3000-3499/3372_maximize-the-number-of-target-nodes-after-connecting-trees-i.md) | Medium | `新题2023+` | 65.1% | 46 | Primary |
| 3373 | [连接两棵树后最大目标节点数目 II](../problems/algorithms/3000-3499/3373_maximize-the-number-of-target-nodes-after-connecting-trees-ii.md) | Hard | `新题2023+` | 64.8% | 32 | Primary |
| 3425 | [最长特殊路径](../problems/algorithms/3000-3499/3425_longest-special-path.md) | Hard | `新题2023+` | 39.2% | 13 | Primary |
| 3486 | [最长特殊路径 II](../problems/algorithms/3000-3499/3486_longest-special-path-ii.md) | Hard | `新题2023+` | 40.5% | 11 | Primary |
| 3515 | [带权树中的最短路径](../problems/algorithms/3500-3999/3515_shortest-path-in-a-weighted-tree.md) | Hard | `新题2023+` | 52.1% | 14 | Primary |
| 3544 | [子树反转和](../problems/algorithms/3500-3999/3544_subtree-inversion-sum.md) | Hard | `新题2023+` | 49.0% | 6 | Primary |
| 3553 | [包含要求路径的最小带权子图 II](../problems/algorithms/3500-3999/3553_minimum-weighted-subgraph-with-the-required-paths-ii.md) | Hard | `新题2023+` | 58.5% | 11 | Primary |
| 3558 | [给边赋权值的方案数 I](../problems/algorithms/3500-3999/3558_number-of-ways-to-assign-edge-weights-i.md) | Medium | `新题2023+` | 58.7% | 31 | Primary |
| 3559 | [给边赋权值的方案数 II](../problems/algorithms/3500-3999/3559_number-of-ways-to-assign-edge-weights-ii.md) | Hard | `新题2023+` | 69.5% | 22 | Primary |
| 3562 | [折扣价交易股票的最大利润](../problems/algorithms/3500-3999/3562_maximum-profit-from-trading-stocks-with-discounts.md) | Hard | `新题2023+` | 59.2% | 41 | Primary |
| 3575 | [最大好子树分数](../problems/algorithms/3500-3999/3575_maximum-good-subtree-score.md) | Hard | `新题2023+` | 54.5% | 4 | Primary |
| 3585 | [树中找到带权中位节点](../problems/algorithms/3500-3999/3585_find-weighted-median-node-in-tree.md) | Hard | `新题2023+` | 44.5% | 5 | Primary |
| 3590 | [第 K 小的路径异或和](../problems/algorithms/3500-3999/3590_kth-smallest-path-xor-sum.md) | Hard | `新题2023+` | 55.5% | 4 | Primary |
| 3593 | [使叶子路径成本相等的最小增量](../problems/algorithms/3500-3999/3593_minimum-increments-to-equalize-leaf-paths.md) | Medium | `新题2023+` | 47.5% | 11 | Primary |
| 3715 | [完全平方数的祖先个数总和](../problems/algorithms/3500-3999/3715_sum-of-perfect-square-ancestors.md) | Hard | `新题2023+` | 54.1% | 15 | Primary |
| 3772 | [树中子图的最大得分](../problems/algorithms/3500-3999/3772_maximum-subgraph-score-in-a-tree.md) | Hard | `新题2023+` | 74.7% | 5 | Primary |
| 3786 | [树组的交互代价总和](../problems/algorithms/3500-3999/3786_total-sum-of-interaction-cost-in-tree-groups.md) | Hard | `新题2023+` | 54.7% | 8 | Primary |
| 3812 | [翻转树上最少边](../problems/algorithms/3500-3999/3812_minimum-edge-toggles-on-a-tree.md) | Hard | `新题2023+` | 70.1% | 3 | Primary |
| 3820 | [树上的勾股距离节点](../problems/algorithms/3500-3999/3820_pythagorean-distance-nodes-in-a-tree.md) | Medium | `新题2023+` | 61.7% | 8 | Primary |
| 3841 | [查询树上回文路径](../problems/algorithms/3500-3999/3841_palindromic-path-queries-in-a-tree.md) | Hard | `新题2023+` | 70.7% | 22 | Primary |
| 3939 | [统计有根树中不相邻子集的数目](../problems/algorithms/3500-3999/3939_count-non-adjacent-subsets-in-a-rooted-tree.md) | Hard | `新题2023+` | 63.3% | 1 | Primary |
| 3965 | [任务完成时间 I](../problems/algorithms/3500-3999/3965_finish-time-of-tasks-i.md) | Medium | `新题2023+` | 64.8% | 5 | Primary |
| 3997 | [统计二叉树中支配节点的数量](../problems/algorithms/3500-3999/3997_count-dominant-nodes-in-a-binary-tree.md) | Medium | `新题2023+` | 80.1% | 3 | Primary |
| 4015 | [树的加权和](../problems/algorithms/4000-4499/4015_weighted-sum-of-a-tree.md) | Medium | `新题2023+` | 47.8% | 4 | Primary |
| 4100 | [平衡异或路径的最小开销](../problems/algorithms/4000-4499/4100_minimum-cost-path-with-even-xor-parity.md) | Hard | `新题2023+` | 64.8% | 1 | Primary |
| 4108 | [使红色节点连通的最小代价](../problems/algorithms/4000-4499/4108_minimum-cost-to-make-red-nodes-connected.md) | Medium | `新题2023+` | 59.5% | 3 | Primary |
| LCP 10 | [二叉树任务调度](../problems/cn_special/LCP/LCP_10_er-cha-shu-ren-wu-diao-du.md) | Hard | `未刷` | 63.3% | 85 | Primary |
| LCP 26 | [导航装置](../problems/cn_special/LCP/LCP_26_hSRGyL.md) | Hard | `未刷` | 38.4% | 22 | Primary |
| LCP 34 | [二叉树染色](../problems/cn_special/LCP/LCP_34_er-cha-shu-ran-se-UGC.md) | Medium | `未刷` | 58.1% | 121 | Primary |
| LCP 44 | [开幕式焰火](../problems/cn_special/LCP/LCP_44_sZ59z6.md) | Easy | `未刷` | 81.5% | 52 | Primary |
| LCP 52 | [二叉搜索树染色](../problems/cn_special/LCP/LCP_52_QO5KpG.md) | Medium | `未刷` | 31.9% | 35 | Secondary |
| LCP 60 | [力扣泡泡龙](../problems/cn_special/LCP/LCP_60_WInSav.md) | Hard | `未刷` | 21.6% | 16 | Primary |
| LCP 64 | [二叉树灯饰](../problems/cn_special/LCP/LCP_64_U7WvvU.md) | Medium | `未刷` | 39.5% | 29 | Primary |
| LCP 67 | [装饰树](../problems/cn_special/LCP/LCP_67_KnLfVT.md) | Medium | `未刷` | 86.3% | 15 | Primary |
| LCR 043 | [完全二叉树插入器](../problems/cn_special/LCR/LCR_043_NaqhDT.md) | Medium | `未刷` | 63.6% | 69 | Primary |
| LCR 044 | [在每个树行中找最大值](../problems/cn_special/LCR/LCR_044_hPov7L.md) | Medium | `未刷` | 65.7% | 58 | Primary |
| LCR 045 | [找树左下角的值](../problems/cn_special/LCR/LCR_045_LwUNpT.md) | Medium | `未刷` | 78.7% | 58 | Primary |
| LCR 046 | [二叉树的右视图](../problems/cn_special/LCR/LCR_046_WNC0Lk.md) | Medium | `未刷` | 70.2% | 59 | Primary |
| LCR 047 | [二叉树剪枝](../problems/cn_special/LCR/LCR_047_pOCWxh.md) | Medium | `未刷` | 67.4% | 95 | Primary |
| LCR 048 | [二叉树的序列化与反序列化](../problems/cn_special/LCR/LCR_048_h54YBf.md) | Hard | `未刷` | 67.0% | 91 | Primary |
| LCR 049 | [求根节点到叶节点数字之和](../problems/cn_special/LCR/LCR_049_3Etpl5.md) | Medium | `未刷` | 73.3% | 71 | Primary |
| LCR 050 | [路径总和 III](../problems/cn_special/LCR/LCR_050_6eUYwP.md) | Medium | `未刷` | 48.8% | 118 | Primary |
| LCR 051 | [二叉树中的最大路径和](../problems/cn_special/LCR/LCR_051_jC7MId.md) | Hard | `未刷` | 48.7% | 116 | Primary |
| LCR 052 | [递增顺序搜索树](../problems/cn_special/LCR/LCR_052_NYBBNL.md) | Easy | `未刷` | 73.7% | 86 | Primary |
| LCR 053 | [二叉搜索树中的中序后继](../problems/cn_special/LCR/LCR_053_P5rCT8.md) | Medium | `未刷` | 62.7% | 101 | Primary |
| LCR 054 | [把二叉搜索树转换为累加树](../problems/cn_special/LCR/LCR_054_w6cpku.md) | Medium | `未刷` | 84.6% | 78 | Primary |
| LCR 055 | [二叉搜索树迭代器](../problems/cn_special/LCR/LCR_055_kTOapQ.md) | Medium | `未刷` | 85.0% | 60 | Primary |
| LCR 059 | [数据流中的第 K 大元素](../problems/cn_special/LCR/LCR_059_jBjn9C.md) | Easy | `未刷` | 62.3% | 65 | Secondary |
| LCR 124 | [推理二叉树](../problems/cn_special/LCR/LCR_124_zhong-jian-er-cha-shu-lcof.md) | Medium | `未刷` | 70.0% | 1153 | Primary |
| LCR 143 | [子结构判断](../problems/cn_special/LCR/LCR_143_shu-de-zi-jie-gou-lcof.md) | Medium | `未刷` | 46.4% | 848 | Primary |
| LCR 144 | [翻转二叉树](../problems/cn_special/LCR/LCR_144_er-cha-shu-de-jing-xiang-lcof.md) | Easy | `未刷` | 79.0% | 401 | Primary |
| LCR 145 | [判断对称二叉树](../problems/cn_special/LCR/LCR_145_dui-cheng-de-er-cha-shu-lcof.md) | Easy | `未刷` | 57.6% | 488 | Primary |
| LCR 149 | [彩灯装饰记录 I](../problems/cn_special/LCR/LCR_149_cong-shang-dao-xia-da-yin-er-cha-shu-lcof.md) | Medium | `未刷` | 63.0% | 319 | Primary |
| LCR 150 | [彩灯装饰记录 II](../problems/cn_special/LCR/LCR_150_cong-shang-dao-xia-da-yin-er-cha-shu-ii-lcof.md) | Easy | `未刷` | 68.7% | 326 | Primary |
| LCR 151 | [彩灯装饰记录 III](../problems/cn_special/LCR/LCR_151_cong-shang-dao-xia-da-yin-er-cha-shu-iii-lcof.md) | Medium | `未刷` | 58.3% | 319 | Primary |
| LCR 152 | [验证二叉搜索树的后序遍历序列](../problems/cn_special/LCR/LCR_152_er-cha-sou-suo-shu-de-hou-xu-bian-li-xu-lie-lcof.md) | Medium | `未刷` | 57.1% | 794 | Secondary |
| LCR 153 | [二叉树中和为目标值的路径](../problems/cn_special/LCR/LCR_153_er-cha-shu-zhong-he-wei-mou-yi-zhi-de-lu-jing-lcof.md) | Medium | `未刷` | 59.3% | 470 | Primary |
| LCR 155 | [将二叉搜索树转化为排序的双向链表](../problems/cn_special/LCR/LCR_155_er-cha-sou-suo-shu-yu-shuang-xiang-lian-biao-lcof.md) | Medium | `未刷` | 65.6% | 768 | Primary |
| LCR 156 | [序列化与反序列化二叉树](../problems/cn_special/LCR/LCR_156_xu-lie-hua-er-cha-shu-lcof.md) | Hard | `未刷` | 57.5% | 446 | Primary |
| LCR 174 | [寻找二叉搜索树中的目标节点](../problems/cn_special/LCR/LCR_174_er-cha-sou-suo-shu-de-di-kda-jie-dian-lcof.md) | Easy | `未刷` | 76.5% | 428 | Primary |
| LCR 175 | [计算二叉树的深度](../problems/cn_special/LCR/LCR_175_er-cha-shu-de-shen-du-lcof.md) | Easy | `未刷` | 79.1% | 282 | Primary |
| LCR 176 | [判断是否为平衡二叉树](../problems/cn_special/LCR/LCR_176_ping-heng-er-cha-shu-lcof.md) | Easy | `未刷` | 59.5% | 407 | Primary |
| LCR 193 | [二叉搜索树的最近公共祖先](../problems/cn_special/LCR/LCR_193_er-cha-sou-suo-shu-de-zui-jin-gong-gong-zu-xian-lcof.md) | Easy | `未刷` | 69.2% | 353 | Primary |
| LCR 194 | [二叉树的最近公共祖先](../problems/cn_special/LCR/LCR_194_er-cha-shu-de-zui-jin-gong-gong-zu-xian-lcof.md) | Easy | `未刷` | 69.8% | 622 | Primary |
| 面试题 04.02 | [最小高度树](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_04_02_minimum-height-tree-lcci.md) | Easy | `未刷` | 79.4% | 165 | Primary |
| 面试题 04.03 | [特定深度节点链表](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_04_03_list-of-depth-lcci.md) | Medium | `未刷` | 81.1% | 106 | Primary |
| 面试题 04.04 | [检查平衡性](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_04_04_check-balance-lcci.md) | Easy | `未刷` | 60.5% | 115 | Primary |
| 面试题 04.05 | [合法二叉搜索树](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_04_05_legal-binary-search-tree-lcci.md) | Medium | `未刷` | 36.5% | 114 | Primary |
| 面试题 04.06 | [后继者](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_04_06_successor-lcci.md) | Medium | `未刷` | 62.8% | 244 | Primary |
| 面试题 04.08 | [首个共同祖先](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_04_08_first-common-ancestor-lcci.md) | Medium | `未刷` | 72.3% | 109 | Primary |
| 面试题 04.09 | [二叉搜索树序列](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_04_09_bst-sequences-lcci.md) | Hard | `未刷` | 50.1% | 130 | Primary |
| 面试题 04.10 | [检查子树](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_04_10_check-subtree-lcci.md) | Medium | `未刷` | 64.1% | 94 | Primary |
| 面试题 04.12 | [求和路径](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_04_12_paths-with-sum-lcci.md) | Medium | `未刷` | 49.6% | 150 | Primary |
| 面试题 17.12 | [BiNode](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_17_12_binode-lcci.md) | Easy | `未刷` | 64.2% | 155 | Primary |
