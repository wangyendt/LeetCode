# D04 — 2D/3D 几何、凸包/凹包、角点聚类与空间索引

[Taxonomy index](README.md)

## Domain Engineering Rationale & Project Mapping

在点、图像和栅格上处理方向、邻近关系与连通区域，并以空间索引压缩候选集。

- `2D/3D Convex & Concave Hull`
- `Calibration Board Skew Analysis`
- `Multi-Exposure Corner Extraction`
- `Eye Tracking & OST Geometry`
- `Stereo AprilTag Matching`

## Subpattern Summary

| Subpattern | Primary | Secondary | Solved | New & unsolved |
| --- | --- | --- | --- | --- |
| `convex_hull_lines_and_computational_geometry` | 41 | 5 | 16 | 12 |
| `spatial_hashing_quadtree_and_nearest_neighbors` | 3 | 2 | 1 | 0 |
| `grid_connected_components_and_vision_floodfill` | 77 | 3 | 37 | 9 |
| `matrix_transforms_and_2d_prefix` | 145 | 43 | 88 | 57 |

## Top 25 Post-2023 Unsolved Gems

78 in this domain (front-end numeric ID > 2750).

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 3619 | [总价值可以被 K 整除的岛屿数目](../problems/algorithms/3500-3999/3619_count-islands-with-total-value-divisible-by-k.md) | Medium | `新题2023+` | 59.9% | 21 | Primary |
| 3905 | [多源图像渲染](../problems/algorithms/3500-3999/3905_multi-source-flood-fill.md) | Medium | `新题2023+` | 55.2% | 10 | Primary |
| 3286 | [穿越网格图的安全路径](../problems/algorithms/3000-3499/3286_find-a-safe-walk-through-a-grid.md) | Medium | `新题2023+` | 57.5% | 38 | Primary |
| 3568 | [清理教室的最少移动](../problems/algorithms/3500-3999/3568_minimum-moves-to-clean-the-classroom.md) | Medium | `新题2023+` | 49.3% | 26 | Primary |
| 3552 | [网格传送门旅游](../problems/algorithms/3500-3999/3552_grid-teleportation-traversal.md) | Medium | `新题2023+` | 29.3% | 11 | Primary |
| 3027 | [人员站位的方案数 II](../problems/algorithms/3000-3499/3027_find-the-number-of-ways-to-place-people-ii.md) | Hard | `新题2023+` | 64.0% | 29 | Primary |
| 3212 | [统计 X 和 Y 频数相等的子矩阵数量](../problems/algorithms/3000-3499/3212_count-submatrices-with-equal-frequency-of-x-and-y.md) | Medium | `新题2023+` | 64.8% | 34 | Primary |
| 3070 | [元素和小于等于 k 的子矩阵的数目](../problems/algorithms/3000-3499/3070_count-submatrices-with-top-left-element-and-sum-less-than-k.md) | Medium | `新题2023+` | 72.5% | 29 | Primary |
| 3643 | [垂直翻转子矩阵](../problems/algorithms/3500-3999/3643_flip-square-submatrix-vertically.md) | Easy | `新题2023+` | 76.1% | 28 | Primary |
| 3567 | [子矩阵的最小绝对差](../problems/algorithms/3500-3999/3567_minimum-absolute-difference-in-sliding-submatrix.md) | Medium | `新题2023+` | 72.5% | 18 | Primary |
| 3607 | [电网维护](../problems/algorithms/3500-3999/3607_power-grid-maintenance.md) | Medium | `新题2023+` | 52.1% | 43 | Primary |
| 3235 | [判断矩形的两个角落是否可达](../problems/algorithms/3000-3499/3235_check-if-the-rectangle-corner-is-reachable.md) | Hard | `新题2023+` | 40.2% | 51 | Primary |
| 4016 | [两个不重叠子正方形的最大面积](../problems/algorithms/4000-4499/4016_maximum-area-of-two-non-overlapping-square-submatrices.md) | Medium | `新题2023+` | 40.6% | 1 | Primary |
| 3047 | [求交集区域内的最大正方形面积](../problems/algorithms/3000-3499/3047_find-the-largest-area-of-square-inside-two-rectangles.md) | Medium | `新题2023+` | 63.1% | 31 | Primary |
| 3025 | [人员站位的方案数 I](../problems/algorithms/3000-3499/3025_find-the-number-of-ways-to-place-people-i.md) | Medium | `新题2023+` | 58.8% | 27 | Primary |
| 3382 | [用点构造面积最大的矩形 II](../problems/algorithms/3000-3499/3382_maximum-area-rectangle-with-point-constraints-ii.md) | Hard | `新题2023+` | 28.8% | 9 | Primary |
| 3380 | [用点构造面积最大的矩形 I](../problems/algorithms/3000-3499/3380_maximum-area-rectangle-with-point-constraints-i.md) | Medium | `新题2023+` | 54.0% | 3 | Primary |
| 3242 | [设计相邻元素求和服务](../problems/algorithms/3000-3499/3242_design-neighbor-sum-service.md) | Easy | `新题2023+` | 84.3% | 25 | Primary |
| 3102 | [最小化曼哈顿距离](../problems/algorithms/3000-3499/3102_minimize-manhattan-distances.md) | Hard | `新题2023+` | 53.8% | 57 | Primary |
| 3623 | [统计梯形的数目 I](../problems/algorithms/3500-3999/3623_count-number-of-trapezoids-i.md) | Medium | `新题2023+` | 44.0% | 44 | Primary |
| 3464 | [正方形上的点之间的最大距离](../problems/algorithms/3000-3499/3464_maximize-the-distance-between-points-on-a-square.md) | Hard | `新题2023+` | 57.6% | 37 | Primary |
| 3030 | [找出网格的区域平均强度](../problems/algorithms/3000-3499/3030_find-the-grid-of-region-average.md) | Medium | `新题2023+` | 45.3% | 9 | Primary |
| 3625 | [统计梯形的数目 II](../problems/algorithms/3500-3999/3625_count-number-of-trapezoids-ii.md) | Hard | `新题2023+` | 47.7% | 24 | Primary |
| 3603 | [交替方向的最小路径代价 II](../problems/algorithms/3500-3999/3603_minimum-cost-path-with-alternating-directions-ii.md) | Medium | `新题2023+` | 64.5% | 16 | Primary |
| 3933 | [矩阵中的局部最大值 II](../problems/algorithms/3500-3999/3933_largest-local-values-in-a-matrix-ii.md) | Medium | `新题2023+` | 32.0% | 4 | Secondary |

## Canonical Classics

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 200 | [岛屿数量](../problems/algorithms/0001-0499/0200_number-of-islands.md) | Medium | `已刷` | 64.2% | 3074 | Primary |
| 1905 | [统计子岛屿](../problems/algorithms/1500-1999/1905_count-sub-islands.md) | Medium | `已刷` | 69.2% | 161 | Primary |
| 3619 | [总价值可以被 K 整除的岛屿数目](../problems/algorithms/3500-3999/3619_count-islands-with-total-value-divisible-by-k.md) | Medium | `新题2023+` | 59.9% | 21 | Primary |
| 733 | [图像渲染](../problems/algorithms/0500-0999/0733_flood-fill.md) | Easy | `未刷` | 59.8% | 554 | Primary |
| 695 | [岛屿的最大面积](../problems/algorithms/0500-0999/0695_max-area-of-island.md) | Medium | `未刷` | 68.8% | 1228 | Primary |
| 463 | [岛屿的周长](../problems/algorithms/0001-0499/0463_island-perimeter.md) | Easy | `已刷` | 71.1% | 858 | Primary |
| 2258 | [逃离火灾](../problems/algorithms/2000-2499/2258_escape-the-spreading-fire.md) | Hard | `已刷` | 51.0% | 167 | Primary |
| 3905 | [多源图像渲染](../problems/algorithms/3500-3999/3905_multi-source-flood-fill.md) | Medium | `新题2023+` | 55.2% | 10 | Primary |
| 2503 | [矩阵查询可获得的最大分数](../problems/algorithms/2500-2999/2503_maximum-number-of-points-from-grid-queries.md) | Hard | `已刷` | 48.7% | 59 | Primary |
| 2658 | [网格图中鱼的最大数目](../problems/algorithms/2500-2999/2658_maximum-number-of-fish-in-a-grid.md) | Medium | `已刷` | 71.9% | 38 | Primary |
| 79 | [单词搜索](../problems/algorithms/0001-0499/0079_word-search.md) | Medium | `已刷` | 51.8% | 2258 | Primary |
| 130 | [被围绕的区域](../problems/algorithms/0001-0499/0130_surrounded-regions.md) | Medium | `已刷` | 47.8% | 1315 | Primary |
| 2812 | [找出最安全路径](../problems/algorithms/2500-2999/2812_find-the-safest-path-in-a-grid.md) | Medium | `已刷` | 43.4% | 102 | Primary |
| 2328 | [网格图中递增路径的数目](../problems/algorithms/2000-2499/2328_number-of-increasing-paths-in-a-grid.md) | Hard | `已刷` | 54.6% | 71 | Primary |
| 1568 | [使陆地分离的最少天数](../problems/algorithms/1500-1999/1568_minimum-number-of-days-to-disconnect-island.md) | Hard | `已刷` | 45.6% | 60 | Primary |
| 3286 | [穿越网格图的安全路径](../problems/algorithms/3000-3499/3286_find-a-safe-walk-through-a-grid.md) | Medium | `新题2023+` | 57.5% | 38 | Primary |
| 417 | [太平洋大西洋水流问题](../problems/algorithms/0001-0499/0417_pacific-atlantic-water-flow.md) | Medium | `未刷` | 58.0% | 810 | Primary |
| 934 | [最短的桥](../problems/algorithms/0500-0999/0934_shortest-bridge.md) | Medium | `未刷` | 53.8% | 589 | Primary |
| 827 | [最大人工岛](../problems/algorithms/0500-0999/0827_making-a-large-island.md) | Hard | `未刷` | 48.7% | 490 | Primary |
| 1091 | [二进制矩阵中的最短路径](../problems/algorithms/1000-1499/1091_shortest-path-in-binary-matrix.md) | Medium | `已刷` | 42.3% | 428 | Primary |
| 1254 | [统计封闭岛屿的数目](../problems/algorithms/1000-1499/1254_number-of-closed-islands.md) | Medium | `已刷` | 65.6% | 358 | Primary |
| 994 | [腐烂的橘子](../problems/algorithms/0500-0999/0994_rotting-oranges.md) | Medium | `未刷` | 55.8% | 1228 | Primary |
| 749 | [隔离病毒](../problems/algorithms/0500-0999/0749_contain-virus.md) | Hard | `未刷` | 67.4% | 163 | Primary |
| 1765 | [地图中的最高点](../problems/algorithms/1500-1999/1765_map-of-highest-peak.md) | Medium | `已刷` | 68.6% | 149 | Primary |
| LCR 105 | [岛屿的最大面积](../problems/cn_special/LCR/LCR_105_ZL6zAn.md) | Medium | `未刷` | 68.0% | 114 | Primary |

## Complete Problem Index

### convex_hull_lines_and_computational_geometry

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 149 | [直线上最多的点数](../problems/algorithms/0001-0499/0149_max-points-on-a-line.md) | Hard | `已刷` | 43.6% | 643 | Primary |
| 223 | [矩形面积](../problems/algorithms/0001-0499/0223_rectangle-area.md) | Medium | `已刷` | 54.8% | 279 | Primary |
| 335 | [路径交叉](../problems/algorithms/0001-0499/0335_self-crossing.md) | Hard | `已刷` | 42.7% | 187 | Primary |
| 391 | [完美矩形](../problems/algorithms/0001-0499/0391_perfect-rectangle.md) | Hard | `未刷` | 46.3% | 284 | Secondary |
| 478 | [在圆内随机生成点](../problems/algorithms/0001-0499/0478_generate-random-point-in-a-circle.md) | Medium | `未刷` | 49.0% | 179 | Secondary |
| 587 | [安装栅栏](../problems/algorithms/0500-0999/0587_erect-the-fence.md) | Hard | `未刷` | 60.0% | 243 | Primary |
| 593 | [有效的正方形](../problems/algorithms/0500-0999/0593_valid-square.md) | Medium | `未刷` | 47.5% | 192 | Primary |
| 812 | [最大三角形面积](../problems/algorithms/0500-0999/0812_largest-triangle-area.md) | Easy | `未刷` | 70.2% | 233 | Primary |
| 836 | [矩形重叠](../problems/algorithms/0500-0999/0836_rectangle-overlap.md) | Easy | `未刷` | 51.4% | 344 | Primary |
| 858 | [镜面反射](../problems/algorithms/0500-0999/0858_mirror-reflection.md) | Medium | `未刷` | 59.6% | 108 | Primary |
| 883 | [三维形体投影面积](../problems/algorithms/0500-0999/0883_projection-area-of-3d-shapes.md) | Easy | `未刷` | 77.1% | 159 | Primary |
| 892 | [三维形体的表面积](../problems/algorithms/0500-0999/0892_surface-area-of-3d-shapes.md) | Easy | `未刷` | 66.0% | 203 | Primary |
| 939 | [最小面积矩形](../problems/algorithms/0500-0999/0939_minimum-area-rectangle.md) | Medium | `未刷` | 51.4% | 176 | Primary |
| 963 | [最小面积矩形 II](../problems/algorithms/0500-0999/0963_minimum-area-rectangle-ii.md) | Medium | `未刷` | 54.1% | 77 | Primary |
| 1030 | [距离顺序排列矩阵单元格](../problems/algorithms/1000-1499/1030_matrix-cells-in-distance-order.md) | Easy | `已刷` | 71.2% | 161 | Primary |
| 1037 | [有效的回旋镖](../problems/algorithms/1000-1499/1037_valid-boomerang.md) | Easy | `已刷` | 48.5% | 119 | Primary |
| 1232 | [缀点成线](../problems/algorithms/1000-1499/1232_check-if-it-is-a-straight-line.md) | Easy | `已刷` | 43.0% | 169 | Primary |
| 1266 | [访问所有点的最小时间](../problems/algorithms/1000-1499/1266_minimum-time-visiting-all-points.md) | Easy | `已刷` | 84.9% | 134 | Primary |
| 1401 | [圆和矩形是否有重叠](../problems/algorithms/1000-1499/1401_circle-and-rectangle-overlapping.md) | Medium | `已刷` | 54.7% | 129 | Primary |
| 1453 | [圆形靶内的最大飞镖数量](../problems/algorithms/1000-1499/1453_maximum-number-of-darts-inside-of-a-circular-dartboard.md) | Hard | `已刷` | 40.6% | 46 | Primary |
| 1515 | [服务中心的最佳位置](../problems/algorithms/1500-1999/1515_best-position-for-a-service-centre.md) | Hard | `已刷` | 36.3% | 73 | Primary |
| 1610 | [可见点的最大数目](../problems/algorithms/1500-1999/1610_maximum-number-of-visible-points.md) | Hard | `已刷` | 44.5% | 145 | Secondary |
| 1828 | [统计一个圆中点的数目](../problems/algorithms/1500-1999/1828_queries-on-number-of-points-inside-a-circle.md) | Medium | `已刷` | 87.7% | 81 | Primary |
| 2101 | [引爆最多的炸弹](../problems/algorithms/2000-2499/2101_detonate-the-maximum-bombs.md) | Medium | `已刷` | 51.9% | 134 | Secondary |
| 2249 | [统计圆内格点数目](../problems/algorithms/2000-2499/2249_count-lattice-points-inside-a-circle.md) | Medium | `已刷` | 56.6% | 32 | Primary |
| 2280 | [表示一个折线图的最少线段数](../problems/algorithms/2000-2499/2280_minimum-lines-to-represent-a-line-chart.md) | Medium | `已刷` | 25.1% | 32 | Primary |
| 2481 | [分割圆的最少切割次数](../problems/algorithms/2000-2499/2481_minimum-cuts-to-divide-a-circle.md) | Easy | `已刷` | 59.4% | 61 | Primary |
| 3025 | [人员站位的方案数 I](../problems/algorithms/3000-3499/3025_find-the-number-of-ways-to-place-people-i.md) | Medium | `新题2023+` | 58.8% | 27 | Primary |
| 3027 | [人员站位的方案数 II](../problems/algorithms/3000-3499/3027_find-the-number-of-ways-to-place-people-ii.md) | Hard | `新题2023+` | 64.0% | 29 | Primary |
| 3047 | [求交集区域内的最大正方形面积](../problems/algorithms/3000-3499/3047_find-the-largest-area-of-square-inside-two-rectangles.md) | Medium | `新题2023+` | 63.1% | 31 | Primary |
| 3102 | [最小化曼哈顿距离](../problems/algorithms/3000-3499/3102_minimize-manhattan-distances.md) | Hard | `新题2023+` | 53.8% | 57 | Primary |
| 3235 | [判断矩形的两个角落是否可达](../problems/algorithms/3000-3499/3235_check-if-the-rectangle-corner-is-reachable.md) | Hard | `新题2023+` | 40.2% | 51 | Primary |
| 3380 | [用点构造面积最大的矩形 I](../problems/algorithms/3000-3499/3380_maximum-area-rectangle-with-point-constraints-i.md) | Medium | `新题2023+` | 54.0% | 3 | Primary |
| 3382 | [用点构造面积最大的矩形 II](../problems/algorithms/3000-3499/3382_maximum-area-rectangle-with-point-constraints-ii.md) | Hard | `新题2023+` | 28.8% | 9 | Primary |
| 3464 | [正方形上的点之间的最大距离](../problems/algorithms/3000-3499/3464_maximize-the-distance-between-points-on-a-square.md) | Hard | `新题2023+` | 57.6% | 37 | Primary |
| 3588 | [找到最大三角形面积](../problems/algorithms/3500-3999/3588_find-maximum-area-of-a-triangle.md) | Medium | `新题2023+` | 46.9% | 2 | Primary |
| 3623 | [统计梯形的数目 I](../problems/algorithms/3500-3999/3623_count-number-of-trapezoids-i.md) | Medium | `新题2023+` | 44.0% | 44 | Primary |
| 3625 | [统计梯形的数目 II](../problems/algorithms/3500-3999/3625_count-number-of-trapezoids-ii.md) | Hard | `新题2023+` | 47.7% | 24 | Primary |
| 3899 | [三角形的内角度数](../problems/algorithms/3500-3999/3899_angles-of-a-triangle.md) | Medium | `新题2023+` | 63.9% | 2 | Primary |
| LCP 15 | [游乐园的迷宫](../problems/cn_special/LCP/LCP_15_you-le-yuan-de-mi-gong.md) | Hard | `未刷` | 62.1% | 25 | Primary |
| LCP 16 | [游乐园的游览计划](../problems/cn_special/LCP/LCP_16_you-le-yuan-de-you-lan-ji-hua.md) | Hard | `未刷` | 38.1% | 32 | Primary |
| LCP 37 | [最小矩形面积](../problems/cn_special/LCP/LCP_37_zui-xiao-ju-xing-mian-ji.md) | Hard | `未刷` | 25.2% | 27 | Primary |
| LCP 42 | [玩具套圈](../problems/cn_special/LCP/LCP_42_vFjcfV.md) | Hard | `未刷` | 30.4% | 18 | Primary |
| 面试题 16.03 | [交点](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_16_03_intersection-lcci.md) | Hard | `未刷` | 44.8% | 90 | Primary |
| 面试题 16.13 | [平分正方形](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_16_13_bisect-squares-lcci.md) | Medium | `未刷` | 45.2% | 22 | Secondary |
| 面试题 16.14 | [最佳直线](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_16_14_best-line-lcci.md) | Medium | `未刷` | 55.5% | 33 | Primary |

### spatial_hashing_quadtree_and_nearest_neighbors

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 215 | [数组中的第K个最大元素](../problems/algorithms/0001-0499/0215_kth-largest-element-in-an-array.md) | Medium | `已刷` | 60.0% | 3105 | Secondary |
| 347 | [前 K 个高频元素](../problems/algorithms/0001-0499/0347_top-k-frequent-elements.md) | Medium | `未刷` | 66.3% | 2252 | Secondary |
| 427 | [建立四叉树](../problems/algorithms/0001-0499/0427_construct-quad-tree.md) | Medium | `未刷` | 74.3% | 269 | Primary |
| 558 | [四叉树交集](../problems/algorithms/0500-0999/0558_logical-or-of-two-binary-grids-represented-as-quad-trees.md) | Medium | `未刷` | 62.6% | 108 | Primary |
| 973 | [最接近原点的 K 个点](../problems/algorithms/0500-0999/0973_k-closest-points-to-origin.md) | Medium | `未刷` | 66.0% | 477 | Primary |

### grid_connected_components_and_vision_floodfill

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 79 | [单词搜索](../problems/algorithms/0001-0499/0079_word-search.md) | Medium | `已刷` | 51.8% | 2258 | Primary |
| 130 | [被围绕的区域](../problems/algorithms/0001-0499/0130_surrounded-regions.md) | Medium | `已刷` | 47.8% | 1315 | Primary |
| 200 | [岛屿数量](../problems/algorithms/0001-0499/0200_number-of-islands.md) | Medium | `已刷` | 64.2% | 3074 | Primary |
| 212 | [单词搜索 II](../problems/algorithms/0001-0499/0212_word-search-ii.md) | Hard | `已刷` | 43.8% | 1008 | Primary |
| 329 | [矩阵中的最长递增路径](../problems/algorithms/0001-0499/0329_longest-increasing-path-in-a-matrix.md) | Hard | `已刷` | 53.9% | 950 | Primary |
| 407 | [接雨水 II](../problems/algorithms/0001-0499/0407_trapping-rain-water-ii.md) | Hard | `未刷` | 59.4% | 846 | Primary |
| 417 | [太平洋大西洋水流问题](../problems/algorithms/0001-0499/0417_pacific-atlantic-water-flow.md) | Medium | `未刷` | 58.0% | 810 | Primary |
| 419 | [棋盘上的战舰](../problems/algorithms/0001-0499/0419_battleships-in-a-board.md) | Medium | `未刷` | 78.6% | 320 | Primary |
| 463 | [岛屿的周长](../problems/algorithms/0001-0499/0463_island-perimeter.md) | Easy | `已刷` | 71.1% | 858 | Primary |
| 529 | [扫雷游戏](../problems/algorithms/0500-0999/0529_minesweeper.md) | Medium | `未刷` | 64.6% | 434 | Primary |
| 542 | [01 矩阵](../problems/algorithms/0500-0999/0542_01-matrix.md) | Medium | `未刷` | 48.2% | 1054 | Primary |
| 675 | [为高尔夫比赛砍树](../problems/algorithms/0500-0999/0675_cut-off-trees-for-golf-event.md) | Hard | `未刷` | 50.6% | 259 | Primary |
| 695 | [岛屿的最大面积](../problems/algorithms/0500-0999/0695_max-area-of-island.md) | Medium | `未刷` | 68.8% | 1228 | Primary |
| 733 | [图像渲染](../problems/algorithms/0500-0999/0733_flood-fill.md) | Easy | `未刷` | 59.8% | 554 | Primary |
| 749 | [隔离病毒](../problems/algorithms/0500-0999/0749_contain-virus.md) | Hard | `未刷` | 67.4% | 163 | Primary |
| 773 | [滑动谜题](../problems/algorithms/0500-0999/0773_sliding-puzzle.md) | Hard | `未刷` | 71.0% | 380 | Primary |
| 778 | [水位上升的泳池中游泳](../problems/algorithms/0500-0999/0778_swim-in-rising-water.md) | Hard | `未刷` | 61.9% | 379 | Primary |
| 803 | [打砖块](../problems/algorithms/0500-0999/0803_bricks-falling-when-hit.md) | Hard | `未刷` | 47.3% | 293 | Primary |
| 827 | [最大人工岛](../problems/algorithms/0500-0999/0827_making-a-large-island.md) | Hard | `未刷` | 48.7% | 490 | Primary |
| 864 | [获取所有钥匙的最短路径](../problems/algorithms/0500-0999/0864_shortest-path-to-get-all-keys.md) | Hard | `未刷` | 58.7% | 332 | Primary |
| 909 | [蛇梯棋](../problems/algorithms/0500-0999/0909_snakes-and-ladders.md) | Medium | `未刷` | 45.6% | 243 | Primary |
| 934 | [最短的桥](../problems/algorithms/0500-0999/0934_shortest-bridge.md) | Medium | `未刷` | 53.8% | 589 | Primary |
| 959 | [由斜杠划分区域](../problems/algorithms/0500-0999/0959_regions-cut-by-slashes.md) | Medium | `未刷` | 74.3% | 401 | Primary |
| 994 | [腐烂的橘子](../problems/algorithms/0500-0999/0994_rotting-oranges.md) | Medium | `未刷` | 55.8% | 1228 | Primary |
| 1020 | [飞地的数量](../problems/algorithms/1000-1499/1020_number-of-enclaves.md) | Medium | `未刷` | 62.4% | 316 | Primary |
| 1034 | [边界着色](../problems/algorithms/1000-1499/1034_coloring-a-border.md) | Medium | `已刷` | 55.1% | 196 | Primary |
| 1036 | [逃离大迷宫](../problems/algorithms/1000-1499/1036_escape-a-large-maze.md) | Hard | `已刷` | 46.7% | 214 | Primary |
| 1091 | [二进制矩阵中的最短路径](../problems/algorithms/1000-1499/1091_shortest-path-in-binary-matrix.md) | Medium | `已刷` | 42.3% | 428 | Primary |
| 1162 | [地图分析](../problems/algorithms/1000-1499/1162_as-far-from-land-as-possible.md) | Medium | `已刷` | 47.9% | 438 | Primary |
| 1210 | [穿过迷宫的最少移动次数](../problems/algorithms/1000-1499/1210_minimum-moves-to-reach-target-with-rotations.md) | Hard | `已刷` | 63.4% | 170 | Primary |
| 1254 | [统计封闭岛屿的数目](../problems/algorithms/1000-1499/1254_number-of-closed-islands.md) | Medium | `已刷` | 65.6% | 358 | Primary |
| 1263 | [推箱子](../problems/algorithms/1000-1499/1263_minimum-moves-to-move-a-box-to-their-target-location.md) | Hard | `已刷` | 54.1% | 220 | Primary |
| 1267 | [统计参与通信的服务器](../problems/algorithms/1000-1499/1267_count-servers-that-communicate.md) | Medium | `已刷` | 71.5% | 146 | Primary |
| 1284 | [转化为全零矩阵的最少反转次数](../problems/algorithms/1000-1499/1284_minimum-number-of-flips-to-convert-binary-matrix-to-zero-matrix.md) | Hard | `已刷` | 71.4% | 85 | Primary |
| 1293 | [网格中的最短路径](../problems/algorithms/1000-1499/1293_shortest-path-in-a-grid-with-obstacles-elimination.md) | Hard | `已刷` | 41.2% | 322 | Primary |
| 1368 | [使网格图至少有一条有效路径的最小代价](../problems/algorithms/1000-1499/1368_minimum-cost-to-make-at-least-one-valid-path-in-a-grid.md) | Hard | `已刷` | 65.7% | 181 | Primary |
| 1391 | [检查网格中是否存在有效路径](../problems/algorithms/1000-1499/1391_check-if-there-is-a-valid-path-in-a-grid.md) | Medium | `已刷` | 51.8% | 132 | Primary |
| 1559 | [二维网格图中探测环](../problems/algorithms/1500-1999/1559_detect-cycles-in-2d-grid.md) | Medium | `已刷` | 52.6% | 119 | Primary |
| 1568 | [使陆地分离的最少天数](../problems/algorithms/1500-1999/1568_minimum-number-of-days-to-disconnect-island.md) | Hard | `已刷` | 45.6% | 60 | Primary |
| 1631 | [最小体力消耗路径](../problems/algorithms/1500-1999/1631_path-with-minimum-effort.md) | Medium | `已刷` | 54.5% | 589 | Primary |
| 1765 | [地图中的最高点](../problems/algorithms/1500-1999/1765_map-of-highest-peak.md) | Medium | `已刷` | 68.6% | 149 | Primary |
| 1901 | [寻找峰值 II](../problems/algorithms/1500-1999/1901_find-a-peak-element-ii.md) | Medium | `未刷` | 57.5% | 200 | Primary |
| 1905 | [统计子岛屿](../problems/algorithms/1500-1999/1905_count-sub-islands.md) | Medium | `已刷` | 69.2% | 161 | Primary |
| 1926 | [迷宫中离入口最近的出口](../problems/algorithms/1500-1999/1926_nearest-exit-from-entrance-in-maze.md) | Medium | `已刷` | 45.7% | 156 | Primary |
| 1970 | [你能穿过矩阵的最后一天](../problems/algorithms/1500-1999/1970_last-day-where-you-can-still-cross.md) | Hard | `已刷` | 64.2% | 95 | Primary |
| 1992 | [找到所有的农场组](../problems/algorithms/1500-1999/1992_find-all-groups-of-farmland.md) | Medium | `已刷` | 63.8% | 29 | Primary |
| 2146 | [价格范围内最高排名的 K 样物品](../problems/algorithms/2000-2499/2146_k-highest-ranked-items-within-a-price-range.md) | Medium | `已刷` | 45.5% | 48 | Primary |
| 2245 | [转角路径的乘积中最多能有几个尾随零](../problems/algorithms/2000-2499/2245_maximum-trailing-zeros-in-a-cornered-path.md) | Medium | `已刷` | 38.9% | 54 | Secondary |
| 2258 | [逃离火灾](../problems/algorithms/2000-2499/2258_escape-the-spreading-fire.md) | Hard | `已刷` | 51.0% | 167 | Primary |
| 2290 | [到达角落需要移除障碍物的最小数目](../problems/algorithms/2000-2499/2290_minimum-obstacle-removal-to-reach-corner.md) | Hard | `已刷` | 63.5% | 78 | Primary |
| 2328 | [网格图中递增路径的数目](../problems/algorithms/2000-2499/2328_number-of-increasing-paths-in-a-grid.md) | Hard | `已刷` | 54.6% | 71 | Primary |
| 2503 | [矩阵查询可获得的最大分数](../problems/algorithms/2500-2999/2503_maximum-number-of-points-from-grid-queries.md) | Hard | `已刷` | 48.7% | 59 | Primary |
| 2556 | [二进制矩阵中翻转最多一次使路径不连通](../problems/algorithms/2500-2999/2556_disconnect-path-in-a-binary-matrix-by-at-most-one-flip.md) | Medium | `已刷` | 32.9% | 41 | Primary |
| 2577 | [在网格图中访问一个格子的最少时间](../problems/algorithms/2500-2999/2577_minimum-time-to-visit-a-cell-in-a-grid.md) | Hard | `已刷` | 43.3% | 57 | Primary |
| 2596 | [检查骑士巡视方案](../problems/algorithms/2500-2999/2596_check-knight-tour-configuration.md) | Medium | `未刷` | 57.7% | 74 | Primary |
| 2617 | [网格图中最少访问的格子数](../problems/algorithms/2500-2999/2617_minimum-number-of-visited-cells-in-a-grid.md) | Hard | `已刷` | 37.0% | 82 | Primary |
| 2658 | [网格图中鱼的最大数目](../problems/algorithms/2500-2999/2658_maximum-number-of-fish-in-a-grid.md) | Medium | `已刷` | 71.9% | 38 | Primary |
| 2812 | [找出最安全路径](../problems/algorithms/2500-2999/2812_find-the-safest-path-in-a-grid.md) | Medium | `已刷` | 43.4% | 102 | Primary |
| 3286 | [穿越网格图的安全路径](../problems/algorithms/3000-3499/3286_find-a-safe-walk-through-a-grid.md) | Medium | `新题2023+` | 57.5% | 38 | Primary |
| 3552 | [网格传送门旅游](../problems/algorithms/3500-3999/3552_grid-teleportation-traversal.md) | Medium | `新题2023+` | 29.3% | 11 | Primary |
| 3568 | [清理教室的最少移动](../problems/algorithms/3500-3999/3568_minimum-moves-to-clean-the-classroom.md) | Medium | `新题2023+` | 49.3% | 26 | Primary |
| 3603 | [交替方向的最小路径代价 II](../problems/algorithms/3500-3999/3603_minimum-cost-path-with-alternating-directions-ii.md) | Medium | `新题2023+` | 64.5% | 16 | Primary |
| 3607 | [电网维护](../problems/algorithms/3500-3999/3607_power-grid-maintenance.md) | Medium | `新题2023+` | 52.1% | 43 | Primary |
| 3619 | [总价值可以被 K 整除的岛屿数目](../problems/algorithms/3500-3999/3619_count-islands-with-total-value-divisible-by-k.md) | Medium | `新题2023+` | 59.9% | 21 | Primary |
| 3905 | [多源图像渲染](../problems/algorithms/3500-3999/3905_multi-source-flood-fill.md) | Medium | `新题2023+` | 55.2% | 10 | Primary |
| 3933 | [矩阵中的局部最大值 II](../problems/algorithms/3500-3999/3933_largest-local-values-in-a-matrix-ii.md) | Medium | `新题2023+` | 32.0% | 4 | Secondary |
| 4003 | [交替方向的最小路径代价 III](../problems/algorithms/4000-4499/4003_minimum-cost-path-with-alternating-directions-iii.md) | Hard | `新题2023+` | 73.8% | 0 | Secondary |
| LCP 13 | [寻宝](../problems/cn_special/LCP/LCP_13_xun-bao.md) | Hard | `未刷` | 58.0% | 190 | Primary |
| LCP 31 | [变换的迷宫](../problems/cn_special/LCP/LCP_31_Db3wC1.md) | Hard | `未刷` | 31.1% | 40 | Primary |
| LCP 41 | [黑白翻转棋](../problems/cn_special/LCP/LCP_41_fHi6rV.md) | Medium | `未刷` | 68.0% | 84 | Primary |
| LCP 45 | [自行车炫技赛场](../problems/cn_special/LCP/LCP_45_kplEvH.md) | Medium | `未刷` | 33.5% | 16 | Primary |
| LCP 56 | [信物传送](../problems/cn_special/LCP/LCP_56_6UEx57.md) | Medium | `未刷` | 50.5% | 34 | Primary |
| LCP 63 | [弹珠游戏](../problems/cn_special/LCP/LCP_63_EXvqDp.md) | Medium | `未刷` | 33.0% | 22 | Primary |
| LCR 105 | [岛屿的最大面积](../problems/cn_special/LCR/LCR_105_ZL6zAn.md) | Medium | `未刷` | 68.0% | 114 | Primary |
| LCR 107 | [01 矩阵](../problems/cn_special/LCR/LCR_107_2bCMpM.md) | Medium | `未刷` | 50.1% | 70 | Primary |
| LCR 112 | [矩阵中的最长递增路径](../problems/cn_special/LCR/LCR_112_fpTFWP.md) | Hard | `未刷` | 57.8% | 60 | Primary |
| LCR 130 | [衣橱整理](../problems/cn_special/LCR/LCR_130_ji-qi-ren-de-yun-dong-fan-wei-lcof.md) | Medium | `未刷` | 53.6% | 692 | Primary |
| LCS 03 | [主题空间](../problems/cn_special/LCS/LCS_03_YesdPw.md) | Medium | `未刷` | 46.3% | 40 | Primary |
| 面试题 08.10 | [颜色填充](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_08_10_color-fill-lcci.md) | Easy | `未刷` | 56.4% | 67 | Primary |
| 面试题 16.19 | [水域大小](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_16_19_pond-sizes-lcci.md) | Medium | `未刷` | 67.9% | 176 | Primary |

### matrix_transforms_and_2d_prefix

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 36 | [有效的数独](../problems/algorithms/0001-0499/0036_valid-sudoku.md) | Medium | `已刷` | 65.0% | 1438 | Primary |
| 37 | [解数独](../problems/algorithms/0001-0499/0037_sudoku-solver.md) | Hard | `已刷` | 66.9% | 2061 | Primary |
| 48 | [旋转图像](../problems/algorithms/0001-0499/0048_rotate-image.md) | Medium | `已刷` | 79.6% | 2323 | Primary |
| 54 | [螺旋矩阵](../problems/algorithms/0001-0499/0054_spiral-matrix.md) | Medium | `已刷` | 55.9% | 2218 | Primary |
| 59 | [螺旋矩阵 II](../problems/algorithms/0001-0499/0059_spiral-matrix-ii.md) | Medium | `已刷` | 69.0% | 1580 | Primary |
| 63 | [不同路径 II](../problems/algorithms/0001-0499/0063_unique-paths-ii.md) | Medium | `已刷` | 42.7% | 1525 | Primary |
| 64 | [最小路径和](../problems/algorithms/0001-0499/0064_minimum-path-sum.md) | Medium | `已刷` | 72.5% | 1983 | Primary |
| 73 | [矩阵置零](../problems/algorithms/0001-0499/0073_set-matrix-zeroes.md) | Medium | `已刷` | 71.0% | 1435 | Primary |
| 74 | [搜索二维矩阵](../problems/algorithms/0001-0499/0074_search-a-2d-matrix.md) | Medium | `已刷` | 52.4% | 1204 | Primary |
| 85 | [最大矩形](../problems/algorithms/0001-0499/0085_maximal-rectangle.md) | Hard | `已刷` | 57.1% | 1863 | Primary |
| 174 | [地下城游戏](../problems/algorithms/0001-0499/0174_dungeon-game.md) | Hard | `已刷` | 49.1% | 976 | Primary |
| 221 | [最大正方形](../problems/algorithms/0001-0499/0221_maximal-square.md) | Medium | `已刷` | 52.2% | 1956 | Primary |
| 240 | [搜索二维矩阵 II](../problems/algorithms/0001-0499/0240_search-a-2d-matrix-ii.md) | Medium | `未刷` | 57.8% | 1888 | Primary |
| 289 | [生命游戏](../problems/algorithms/0001-0499/0289_game-of-life.md) | Medium | `未刷` | 77.2% | 728 | Primary |
| 303 | [区域和检索 - 数组不可变](../problems/algorithms/0001-0499/0303_range-sum-query-immutable.md) | Easy | `已刷` | 79.8% | 759 | Secondary |
| 304 | [二维区域和检索 - 矩阵不可变](../problems/algorithms/0001-0499/0304_range-sum-query-2d-immutable.md) | Medium | `未刷` | 64.0% | 661 | Primary |
| 363 | [矩形区域不超过 K 的最大数值和](../problems/algorithms/0001-0499/0363_max-sum-of-rectangle-no-larger-than-k.md) | Hard | `已刷` | 49.3% | 533 | Primary |
| 378 | [有序矩阵中第 K 小的元素](../problems/algorithms/0001-0499/0378_kth-smallest-element-in-a-sorted-matrix.md) | Medium | `未刷` | 65.1% | 1187 | Primary |
| 498 | [对角线遍历](../problems/algorithms/0001-0499/0498_diagonal-traverse.md) | Medium | `未刷` | 58.1% | 570 | Primary |
| 566 | [重塑矩阵](../problems/algorithms/0500-0999/0566_reshape-the-matrix.md) | Easy | `未刷` | 64.8% | 455 | Primary |
| 661 | [图片平滑器](../problems/algorithms/0500-0999/0661_image-smoother.md) | Easy | `未刷` | 67.1% | 260 | Primary |
| 741 | [摘樱桃](../problems/algorithms/0500-0999/0741_cherry-pickup.md) | Hard | `未刷` | 54.7% | 515 | Primary |
| 766 | [托普利茨矩阵](../problems/algorithms/0500-0999/0766_toeplitz-matrix.md) | Easy | `未刷` | 69.9% | 341 | Primary |
| 782 | [变为棋盘](../problems/algorithms/0500-0999/0782_transform-to-chessboard.md) | Hard | `未刷` | 62.6% | 223 | Secondary |
| 794 | [有效的井字游戏](../problems/algorithms/0500-0999/0794_valid-tic-tac-toe-state.md) | Medium | `未刷` | 38.6% | 127 | Primary |
| 807 | [保持城市天际线](../problems/algorithms/0500-0999/0807_max-increase-to-keep-city-skyline.md) | Medium | `未刷` | 88.6% | 324 | Secondary |
| 832 | [翻转图像](../problems/algorithms/0500-0999/0832_flipping-an-image.md) | Easy | `未刷` | 79.6% | 339 | Secondary |
| 835 | [图像重叠](../problems/algorithms/0500-0999/0835_image-overlap.md) | Medium | `未刷` | 66.0% | 129 | Primary |
| 840 | [矩阵中的幻方](../problems/algorithms/0500-0999/0840_magic-squares-in-grid.md) | Medium | `未刷` | 42.9% | 91 | Primary |
| 861 | [翻转矩阵后的得分](../problems/algorithms/0500-0999/0861_score-after-flipping-matrix.md) | Medium | `未刷` | 80.8% | 275 | Secondary |
| 867 | [转置矩阵](../problems/algorithms/0500-0999/0867_transpose-matrix.md) | Easy | `未刷` | 69.3% | 334 | Primary |
| 885 | [螺旋矩阵 III](../problems/algorithms/0500-0999/0885_spiral-matrix-iii.md) | Medium | `未刷` | 73.8% | 121 | Primary |
| 931 | [下降路径最小和](../problems/algorithms/0500-0999/0931_minimum-falling-path-sum.md) | Medium | `未刷` | 67.7% | 468 | Primary |
| 980 | [不同路径 III](../problems/algorithms/0500-0999/0980_unique-paths-iii.md) | Hard | `未刷` | 76.9% | 405 | Secondary |
| 999 | [可以被一步捕获的棋子数](../problems/algorithms/0500-0999/0999_available-captures-for-rook.md) | Easy | `未刷` | 72.9% | 138 | Primary |
| 1072 | [按列翻转得到最大值等行数](../problems/algorithms/1000-1499/1072_flip-columns-for-maximum-number-of-equal-rows.md) | Medium | `已刷` | 71.4% | 160 | Primary |
| 1074 | [元素和为目标值的子矩阵数量](../problems/algorithms/1000-1499/1074_number-of-submatrices-that-sum-to-target.md) | Hard | `已刷` | 68.6% | 262 | Primary |
| 1139 | [最大的以 1 为边界的正方形](../problems/algorithms/1000-1499/1139_largest-1-bordered-square.md) | Medium | `已刷` | 56.2% | 240 | Primary |
| 1219 | [黄金矿工](../problems/algorithms/1000-1499/1219_path-with-maximum-gold.md) | Medium | `已刷` | 68.6% | 278 | Primary |
| 1222 | [可以攻击国王的皇后](../problems/algorithms/1000-1499/1222_queens-that-can-attack-the-king.md) | Medium | `已刷` | 74.1% | 130 | Primary |
| 1253 | [重构 2 行二进制矩阵](../problems/algorithms/1000-1499/1253_reconstruct-a-2-row-binary-matrix.md) | Medium | `已刷` | 49.1% | 90 | Primary |
| 1260 | [二维网格迁移](../problems/algorithms/1000-1499/1260_shift-2d-grid.md) | Easy | `已刷` | 67.0% | 158 | Primary |
| 1275 | [找出井字棋的获胜者](../problems/algorithms/1000-1499/1275_find-winner-on-a-tic-tac-toe-game.md) | Easy | `已刷` | 53.6% | 166 | Primary |
| 1277 | [统计全为 1 的正方形子矩阵](../problems/algorithms/1000-1499/1277_count-square-submatrices-with-all-ones.md) | Medium | `已刷` | 76.4% | 398 | Primary |
| 1289 | [下降路径最小和  II](../problems/algorithms/1000-1499/1289_minimum-falling-path-sum-ii.md) | Hard | `已刷` | 62.7% | 239 | Primary |
| 1292 | [元素和小于等于阈值的正方形的最大边长](../problems/algorithms/1000-1499/1292_maximum-side-length-of-a-square-with-sum-less-than-or-equal-to-threshold.md) | Medium | `已刷` | 59.2% | 160 | Secondary |
| 1301 | [最大得分的路径数目](../problems/algorithms/1000-1499/1301_number-of-paths-with-max-score.md) | Hard | `已刷` | 46.6% | 120 | Primary |
| 1314 | [矩阵区域和](../problems/algorithms/1000-1499/1314_matrix-block-sum.md) | Medium | `已刷` | 72.9% | 238 | Primary |
| 1329 | [将矩阵按对角线排序](../problems/algorithms/1000-1499/1329_sort-the-matrix-diagonally.md) | Medium | `已刷` | 81.6% | 158 | Primary |
| 1337 | [矩阵中战斗力最弱的 K 行](../problems/algorithms/1000-1499/1337_the-k-weakest-rows-in-a-matrix.md) | Easy | `已刷` | 68.7% | 248 | Primary |
| 1351 | [统计有序矩阵中的负数](../problems/algorithms/1000-1499/1351_count-negative-numbers-in-a-sorted-matrix.md) | Easy | `已刷` | 75.7% | 220 | Primary |
| 1380 | [矩阵中的幸运数](../problems/algorithms/1000-1499/1380_lucky-numbers-in-a-matrix.md) | Easy | `已刷` | 76.0% | 150 | Primary |
| 1439 | [有序矩阵中的第 k 个最小数组和](../problems/algorithms/1000-1499/1439_find-the-kth-smallest-sum-of-a-matrix-with-sorted-rows.md) | Hard | `已刷` | 66.5% | 202 | Primary |
| 1444 | [切披萨的方案数](../problems/algorithms/1000-1499/1444_number-of-ways-of-cutting-a-pizza.md) | Hard | `已刷` | 61.6% | 240 | Secondary |
| 1463 | [摘樱桃 II](../problems/algorithms/1000-1499/1463_cherry-pickup-ii.md) | Hard | `已刷` | 71.9% | 150 | Primary |
| 1476 | [子矩形查询](../problems/algorithms/1000-1499/1476_subrectangle-queries.md) | Medium | `已刷` | 86.9% | 47 | Primary |
| 1504 | [统计全 1 子矩形](../problems/algorithms/1500-1999/1504_count-submatrices-with-all-ones.md) | Medium | `已刷` | 69.8% | 281 | Primary |
| 1536 | [排布二进制网格的最少交换次数](../problems/algorithms/1500-1999/1536_minimum-swaps-to-arrange-a-binary-grid.md) | Medium | `已刷` | 57.5% | 100 | Primary |
| 1572 | [矩阵对角线元素的和](../problems/algorithms/1500-1999/1572_matrix-diagonal-sum.md) | Easy | `已刷` | 81.9% | 152 | Primary |
| 1582 | [二进制矩阵中的特殊位置](../problems/algorithms/1500-1999/1582_special-positions-in-a-binary-matrix.md) | Easy | `已刷` | 70.3% | 126 | Primary |
| 1591 | [奇怪的打印机 II](../problems/algorithms/1500-1999/1591_strange-printer-ii.md) | Hard | `已刷` | 66.5% | 70 | Primary |
| 1594 | [矩阵的最大非负积](../problems/algorithms/1500-1999/1594_maximum-non-negative-product-in-a-matrix.md) | Medium | `已刷` | 45.6% | 119 | Primary |
| 1605 | [给定行和列的和求可行矩阵](../problems/algorithms/1500-1999/1605_find-valid-matrix-given-row-and-column-sums.md) | Medium | `已刷` | 81.0% | 199 | Secondary |
| 1632 | [矩阵转换后的排名](../problems/algorithms/1500-1999/1632_rank-transform-of-a-matrix.md) | Hard | `已刷` | 56.7% | 154 | Secondary |
| 1672 | [最富有客户的资产总量](../problems/algorithms/1500-1999/1672_richest-customer-wealth.md) | Easy | `已刷` | 83.7% | 255 | Primary |
| 1706 | [球会落何处](../problems/algorithms/1500-1999/1706_where-will-the-ball-fall.md) | Medium | `已刷` | 72.3% | 234 | Primary |
| 1727 | [重新排列后的最大子矩阵](../problems/algorithms/1500-1999/1727_largest-submatrix-with-rearrangements.md) | Medium | `已刷` | 70.0% | 142 | Primary |
| 1738 | [找出第 K 大的异或坐标值](../problems/algorithms/1500-1999/1738_find-kth-largest-xor-coordinate-value.md) | Medium | `已刷` | 68.8% | 138 | Secondary |
| 1861 | [旋转盒子](../problems/algorithms/1500-1999/1861_rotating-the-box.md) | Medium | `已刷` | 74.6% | 63 | Primary |
| 1878 | [矩阵中最大的三个菱形和](../problems/algorithms/1500-1999/1878_get-biggest-three-rhombus-sums-in-a-grid.md) | Medium | `已刷` | 62.4% | 55 | Secondary |
| 1886 | [判断矩阵经轮转后是否一致](../problems/algorithms/1500-1999/1886_determine-whether-matrix-can-be-obtained-by-rotation.md) | Easy | `已刷` | 66.2% | 58 | Primary |
| 1895 | [最大的幻方](../problems/algorithms/1500-1999/1895_largest-magic-square.md) | Medium | `已刷` | 69.9% | 44 | Primary |
| 1914 | [循环轮转矩阵](../problems/algorithms/1500-1999/1914_cyclically-rotating-a-grid.md) | Medium | `已刷` | 60.7% | 46 | Primary |
| 1937 | [扣分后的最大得分](../problems/algorithms/1500-1999/1937_maximum-number-of-points-with-cost.md) | Medium | `已刷` | 35.2% | 171 | Primary |
| 1958 | [检查操作是否合法](../problems/algorithms/1500-1999/1958_check-if-move-is-legal.md) | Medium | `已刷` | 57.9% | 39 | Primary |
| 1975 | [最大方阵和](../problems/algorithms/1500-1999/1975_maximum-matrix-sum.md) | Medium | `已刷` | 53.4% | 68 | Primary |
| 1981 | [最小化目标值与所选元素的差](../problems/algorithms/1500-1999/1981_minimize-the-difference-between-target-and-chosen-elements.md) | Medium | `已刷` | 39.3% | 97 | Secondary |
| 2017 | [网格游戏](../problems/algorithms/2000-2499/2017_grid-game.md) | Medium | `已刷` | 41.0% | 54 | Secondary |
| 2018 | [判断单词是否能放入填字游戏内](../problems/algorithms/2000-2499/2018_check-if-word-can-be-placed-in-crossword.md) | Medium | `已刷` | 45.0% | 20 | Primary |
| 2022 | [将一维数组转变成二维数组](../problems/algorithms/2000-2499/2022_convert-1d-array-into-2d-array.md) | Easy | `已刷` | 66.4% | 143 | Primary |
| 2033 | [获取单值网格的最小操作数](../problems/algorithms/2000-2499/2033_minimum-operations-to-make-a-uni-value-grid.md) | Medium | `已刷` | 56.8% | 72 | Primary |
| 2088 | [统计农场中肥沃金字塔的数目](../problems/algorithms/2000-2499/2088_count-fertile-pyramids-in-a-land.md) | Hard | `已刷` | 66.6% | 45 | Primary |
| 2125 | [银行中的激光束数量](../problems/algorithms/2000-2499/2125_number-of-laser-beams-in-a-bank.md) | Medium | `已刷` | 85.4% | 43 | Primary |
| 2132 | [用邮票贴满网格图](../problems/algorithms/2000-2499/2132_stamping-the-grid.md) | Hard | `已刷` | 52.1% | 178 | Secondary |
| 2133 | [检查是否每一行每一列都包含全部整数](../problems/algorithms/2000-2499/2133_check-if-every-row-and-column-contains-all-numbers.md) | Easy | `已刷` | 58.1% | 33 | Primary |
| 2257 | [统计网格图中没有被保卫的格子数](../problems/algorithms/2000-2499/2257_count-unguarded-cells-in-the-grid.md) | Medium | `已刷` | 61.7% | 47 | Primary |
| 2267 | [检查是否有合法括号字符串路径](../problems/algorithms/2000-2499/2267_check-if-there-is-a-valid-parentheses-string-path.md) | Hard | `已刷` | 47.6% | 77 | Secondary |
| 2304 | [网格中的最小路径代价](../problems/algorithms/2000-2499/2304_minimum-path-cost-in-a-grid.md) | Medium | `已刷` | 73.9% | 114 | Primary |
| 2319 | [判断矩阵是否是一个 X 矩阵](../problems/algorithms/2000-2499/2319_check-if-matrix-is-x-matrix.md) | Easy | `已刷` | 75.6% | 60 | Primary |
| 2326 | [螺旋矩阵 IV](../problems/algorithms/2000-2499/2326_spiral-matrix-iv.md) | Medium | `已刷` | 67.8% | 39 | Primary |
| 2352 | [相等行列对](../problems/algorithms/2000-2499/2352_equal-row-and-column-pairs.md) | Medium | `已刷` | 73.6% | 109 | Primary |
| 2373 | [矩阵中的局部最大值](../problems/algorithms/2000-2499/2373_largest-local-values-in-a-matrix.md) | Easy | `已刷` | 84.8% | 113 | Primary |
| 2392 | [给定条件下构造矩阵](../problems/algorithms/2000-2499/2392_build-a-matrix-with-conditions.md) | Hard | `未刷` | 60.2% | 70 | Secondary |
| 2397 | [被列覆盖的最多行数](../problems/algorithms/2000-2499/2397_maximum-rows-covered-by-columns.md) | Medium | `已刷` | 69.7% | 150 | Secondary |
| 2428 | [沙漏的最大总和](../problems/algorithms/2000-2499/2428_maximum-sum-of-an-hourglass.md) | Medium | `已刷` | 75.4% | 20 | Secondary |
| 2435 | [矩阵中和能被 K 整除的路径](../problems/algorithms/2000-2499/2435_paths-in-matrix-whose-sum-is-divisible-by-k.md) | Hard | `已刷` | 60.4% | 104 | Primary |
| 2482 | [行和列中一和零的差值](../problems/algorithms/2000-2499/2482_difference-between-ones-and-zeros-in-row-and-column.md) | Medium | `已刷` | 82.6% | 18 | Primary |
| 2500 | [删除每行中的最大值](../problems/algorithms/2500-2999/2500_delete-greatest-value-in-each-row.md) | Easy | `已刷` | 82.5% | 68 | Primary |
| 2536 | [子矩阵元素加 1](../problems/algorithms/2500-2999/2536_increment-submatrices-by-one.md) | Medium | `已刷` | 73.5% | 84 | Primary |
| 2545 | [根据第 K 场考试的分数排序](../problems/algorithms/2500-2999/2545_sort-the-students-by-their-kth-score.md) | Medium | `已刷` | 88.2% | 47 | Primary |
| 2573 | [找出对应 LCP 矩阵的字符串](../problems/algorithms/2500-2999/2573_find-the-string-with-lcp.md) | Hard | `已刷` | 49.1% | 46 | Secondary |
| 2614 | [对角线上的质数](../problems/algorithms/2500-2999/2614_prime-in-diagonal.md) | Easy | `已刷` | 45.0% | 50 | Secondary |
| 2639 | [查询网格图中每一列的宽度](../problems/algorithms/2500-2999/2639_find-the-width-of-columns-of-a-grid.md) | Easy | `已刷` | 78.5% | 34 | Primary |
| 2643 | [一最多的行](../problems/algorithms/2500-2999/2643_row-with-maximum-ones.md) | Easy | `已刷` | 83.2% | 26 | Primary |
| 2661 | [找出叠涂元素](../problems/algorithms/2500-2999/2661_first-completely-painted-row-or-column.md) | Medium | `已刷` | 60.0% | 83 | Primary |
| 2679 | [矩阵中的和](../problems/algorithms/2500-2999/2679_sum-in-a-matrix.md) | Medium | `已刷` | 77.3% | 72 | Primary |
| 2684 | [矩阵中移动的最大次数](../problems/algorithms/2500-2999/2684_maximum-number-of-moves-in-a-grid.md) | Medium | `已刷` | 50.4% | 97 | Primary |
| 2711 | [对角线上不同值的数量差](../problems/algorithms/2500-2999/2711_difference-of-number-of-distinct-values-on-diagonals.md) | Medium | `已刷` | 77.9% | 52 | Primary |
| 2713 | [矩阵中严格递增的单元格数](../problems/algorithms/2500-2999/2713_maximum-strictly-increasing-cells-in-a-matrix.md) | Hard | `已刷` | 52.1% | 88 | Primary |
| 2732 | [找到矩阵中的好子集](../problems/algorithms/2500-2999/2732_find-a-good-subset-of-the-matrix.md) | Hard | `已刷` | 71.1% | 51 | Secondary |
| 2850 | [将石头分散到网格图的最少移动次数](../problems/algorithms/2500-2999/2850_minimum-moves-to-spread-stones-over-grid.md) | Medium | `新题2023+` | 60.0% | 85 | Secondary |
| 2906 | [构造乘积矩阵](../problems/algorithms/2500-2999/2906_construct-product-matrix.md) | Medium | `新题2023+` | 47.7% | 59 | Secondary |
| 2923 | [找到冠军 I](../problems/algorithms/2500-2999/2923_find-champion-i.md) | Easy | `新题2023+` | 83.1% | 49 | Primary |
| 2931 | [购买物品的最大开销](../problems/algorithms/2500-2999/2931_maximum-spending-after-buying-items.md) | Hard | `新题2023+` | 71.8% | 37 | Primary |
| 2946 | [循环移位后的矩阵相似检查](../problems/algorithms/2500-2999/2946_matrix-similarity-after-cyclic-shifts.md) | Easy | `新题2023+` | 72.3% | 25 | Primary |
| 2965 | [找出缺失和重复的数字](../problems/algorithms/2500-2999/2965_find-missing-and-repeated-values.md) | Easy | `新题2023+` | 83.3% | 33 | Primary |
| 3030 | [找出网格的区域平均强度](../problems/algorithms/3000-3499/3030_find-the-grid-of-region-average.md) | Medium | `新题2023+` | 45.3% | 9 | Primary |
| 3033 | [修改矩阵](../problems/algorithms/3000-3499/3033_modify-the-matrix.md) | Easy | `新题2023+` | 82.7% | 30 | Primary |
| 3044 | [出现频率最高的质数](../problems/algorithms/3000-3499/3044_most-frequent-prime.md) | Medium | `新题2023+` | 57.0% | 17 | Secondary |
| 3070 | [元素和小于等于 k 的子矩阵的数目](../problems/algorithms/3000-3499/3070_count-submatrices-with-top-left-element-and-sum-less-than-k.md) | Medium | `新题2023+` | 72.5% | 29 | Primary |
| 3071 | [在矩阵上写出字母 Y 所需的最少操作次数](../problems/algorithms/3000-3499/3071_minimum-operations-to-write-the-letter-y-on-a-grid.md) | Medium | `新题2023+` | 63.5% | 8 | Primary |
| 3122 | [使矩阵满足条件的最少操作次数](../problems/algorithms/3000-3499/3122_minimum-number-of-operations-to-satisfy-conditions.md) | Medium | `新题2023+` | 49.0% | 22 | Primary |
| 3127 | [构造相同颜色的正方形](../problems/algorithms/3000-3499/3127_make-a-square-with-the-same-color.md) | Easy | `新题2023+` | 66.8% | 22 | Primary |
| 3142 | [判断矩阵是否满足条件](../problems/algorithms/3000-3499/3142_check-if-grid-satisfies-conditions.md) | Easy | `新题2023+` | 72.2% | 25 | Primary |
| 3148 | [矩阵中的最大得分](../problems/algorithms/3000-3499/3148_maximum-difference-score-in-a-grid.md) | Medium | `新题2023+` | 62.5% | 68 | Primary |
| 3195 | [包含所有 1 的最小矩形面积 I](../problems/algorithms/3000-3499/3195_find-the-minimum-area-to-cover-all-ones-i.md) | Medium | `新题2023+` | 81.2% | 27 | Primary |
| 3197 | [包含所有 1 的最小矩形面积 II](../problems/algorithms/3000-3499/3197_find-the-minimum-area-to-cover-all-ones-ii.md) | Hard | `新题2023+` | 56.7% | 36 | Primary |
| 3212 | [统计 X 和 Y 频数相等的子矩阵数量](../problems/algorithms/3000-3499/3212_count-submatrices-with-equal-frequency-of-x-and-y.md) | Medium | `新题2023+` | 64.8% | 34 | Primary |
| 3225 | [网格图操作后的最大分数](../problems/algorithms/3000-3499/3225_maximum-score-from-grid-operations.md) | Hard | `新题2023+` | 44.9% | 43 | Secondary |
| 3239 | [最少翻转次数使二进制矩阵回文 I](../problems/algorithms/3000-3499/3239_minimum-number-of-flips-to-make-binary-grid-palindromic-i.md) | Medium | `新题2023+` | 86.7% | 36 | Primary |
| 3240 | [最少翻转次数使二进制矩阵回文 II](../problems/algorithms/3000-3499/3240_minimum-number-of-flips-to-make-binary-grid-palindromic-ii.md) | Medium | `新题2023+` | 53.4% | 46 | Primary |
| 3242 | [设计相邻元素求和服务](../problems/algorithms/3000-3499/3242_design-neighbor-sum-service.md) | Easy | `新题2023+` | 84.3% | 25 | Primary |
| 3256 | [放三个车的价值之和最大 I](../problems/algorithms/3000-3499/3256_maximum-value-sum-by-placing-three-rooks-i.md) | Hard | `新题2023+` | 27.2% | 3 | Primary |
| 3257 | [放三个车的价值之和最大 II](../problems/algorithms/3000-3499/3257_maximum-value-sum-by-placing-three-rooks-ii.md) | Hard | `新题2023+` | 34.5% | 19 | Primary |
| 3276 | [选择矩阵中单元格的最大得分](../problems/algorithms/3000-3499/3276_select-cells-in-grid-with-maximum-score.md) | Hard | `新题2023+` | 28.5% | 21 | Secondary |
| 3311 | [构造符合图结构的二维矩阵](../problems/algorithms/3000-3499/3311_construct-2d-grid-matching-graph-layout.md) | Hard | `新题2023+` | 38.4% | 17 | Secondary |
| 3332 | [旅客可以得到的最多点数](../problems/algorithms/3000-3499/3332_maximum-points-tourist-can-earn.md) | Medium | `新题2023+` | 56.9% | 9 | Primary |
| 3341 | [到达最后一个房间的最少时间 I](../problems/algorithms/3000-3499/3341_find-minimum-time-to-reach-last-room-i.md) | Medium | `新题2023+` | 50.3% | 66 | Secondary |
| 3342 | [到达最后一个房间的最少时间 II](../problems/algorithms/3000-3499/3342_find-minimum-time-to-reach-last-room-ii.md) | Medium | `新题2023+` | 59.6% | 53 | Secondary |
| 3363 | [最多可收集的水果数目](../problems/algorithms/3000-3499/3363_find-the-maximum-number-of-fruits-collected.md) | Hard | `新题2023+` | 61.5% | 38 | Primary |
| 3393 | [统计异或值为给定值的路径数目](../problems/algorithms/3000-3499/3393_count-paths-with-the-given-xor-value.md) | Medium | `新题2023+` | 58.0% | 34 | Secondary |
| 3402 | [使每一列严格递增的最少操作次数](../problems/algorithms/3000-3499/3402_minimum-operations-to-make-columns-strictly-increasing.md) | Easy | `新题2023+` | 73.9% | 6 | Primary |
| 3417 | [跳过交替单元格的之字形遍历](../problems/algorithms/3000-3499/3417_zigzag-grid-traversal-with-skip.md) | Easy | `新题2023+` | 75.7% | 2 | Primary |
| 3418 | [机器人可以获得的最大金币数](../problems/algorithms/3000-3499/3418_maximum-amount-of-money-robot-can-earn.md) | Medium | `新题2023+` | 50.4% | 45 | Primary |
| 3446 | [按对角线进行矩阵排序](../problems/algorithms/3000-3499/3446_sort-matrix-by-diagonals.md) | Medium | `新题2023+` | 85.2% | 41 | Primary |
| 3459 | [最长 V 形对角线段的长度](../problems/algorithms/3000-3499/3459_length-of-longest-v-shaped-diagonal-segment.md) | Hard | `新题2023+` | 53.7% | 25 | Primary |
| 3462 | [提取至多 K 个元素的最大总和](../problems/algorithms/3000-3499/3462_maximum-sum-with-at-most-k-elements.md) | Medium | `新题2023+` | 60.6% | 14 | Primary |
| 3484 | [设计电子表格](../problems/algorithms/3000-3499/3484_design-spreadsheet.md) | Medium | `新题2023+` | 68.7% | 20 | Primary |
| 3529 | [统计水平子串和垂直子串重叠格子的数目](../problems/algorithms/3500-3999/3529_count-cells-in-overlapping-horizontal-and-vertical-substrings.md) | Medium | `新题2023+` | 43.0% | 6 | Secondary |
| 3537 | [填充特殊网格](../problems/algorithms/3500-3999/3537_fill-a-special-grid.md) | Medium | `新题2023+` | 75.2% | 14 | Primary |
| 3546 | [等和矩阵分割 I](../problems/algorithms/3500-3999/3546_equal-sum-grid-partition-i.md) | Medium | `新题2023+` | 54.3% | 27 | Secondary |
| 3548 | [等和矩阵分割 II](../problems/algorithms/3500-3999/3548_equal-sum-grid-partition-ii.md) | Hard | `新题2023+` | 40.8% | 28 | Secondary |
| 3567 | [子矩阵的最小绝对差](../problems/algorithms/3500-3999/3567_minimum-absolute-difference-in-sliding-submatrix.md) | Medium | `新题2023+` | 72.5% | 18 | Primary |
| 3643 | [垂直翻转子矩阵](../problems/algorithms/3500-3999/3643_flip-square-submatrix-vertically.md) | Easy | `新题2023+` | 76.1% | 28 | Primary |
| 3651 | [带传送的最小路径成本](../problems/algorithms/3500-3999/3651_minimum-cost-path-with-teleportations.md) | Hard | `新题2023+` | 53.4% | 29 | Primary |
| 3665 | [统计镜子反射路径数目](../problems/algorithms/3500-3999/3665_twisted-mirror-path-count.md) | Medium | `新题2023+` | 67.5% | 17 | Primary |
| 3725 | [统计每一行选择互质整数的方案数](../problems/algorithms/3500-3999/3725_count-ways-to-choose-coprime-integers-from-rows.md) | Hard | `新题2023+` | 58.0% | 5 | Secondary |
| 3742 | [网格中得分最大的路径](../problems/algorithms/3500-3999/3742_maximum-path-score-in-a-grid.md) | Medium | `新题2023+` | 54.7% | 31 | Primary |
| 3797 | [统计在矩形格子里移动的路径数目](../problems/algorithms/3500-3999/3797_count-routes-to-climb-a-rectangular-grid.md) | Hard | `新题2023+` | 57.3% | 2 | Secondary |
| 3882 | [网格图中最小异或路径](../problems/algorithms/3500-3999/3882_minimum-xor-path-in-a-grid.md) | Medium | `新题2023+` | 61.6% | 19 | Secondary |
| 3898 | [统计每个顶点的度](../problems/algorithms/3500-3999/3898_find-the-degree-of-each-vertex.md) | Easy | `新题2023+` | 88.8% | 4 | Secondary |
| 3938 | [矩阵中最大共享路径和](../problems/algorithms/3500-3999/3938_maximum-path-intersection-sum-in-a-grid.md) | Medium | `新题2023+` | 37.5% | 5 | Secondary |
| 3988 | [创建一个恰好有 K 条路径的网格图 I](../problems/algorithms/3500-3999/3988_create-grid-with-exactly-k-paths-i.md) | Medium | `新题2023+` | 43.1% | 6 | Secondary |
| 3989 | [网格中保持一致的最大列数](../problems/algorithms/3500-3999/3989_maximum-consistent-columns-in-a-grid.md) | Hard | `新题2023+` | 78.1% | 2 | Primary |
| 4016 | [两个不重叠子正方形的最大面积](../problems/algorithms/4000-4499/4016_maximum-area-of-two-non-overlapping-square-submatrices.md) | Medium | `新题2023+` | 40.6% | 1 | Primary |
| 4046 | [至多 K 次转向的最小路径代价](../problems/algorithms/4000-4499/4046_minimum-cost-path-with-at-most-k-turns.md) | Hard | `新题2023+` | 59.4% | 4 | Secondary |
| 4052 | [行列循环移位](../problems/algorithms/4000-4499/4052_cyclically-shift-rows-and-columns.md) | Easy | `新题2023+` | 77.7% | 1 | Primary |
| LCP 38 | [守卫城堡](../problems/cn_special/LCP/LCP_38_7rLGCR.md) | Hard | `未刷` | 58.1% | 14 | Primary |
| LCP 39 | [无人机方阵](../problems/cn_special/LCP/LCP_39_0jQkd0.md) | Easy | `未刷` | 57.2% | 16 | Primary |
| LCP 57 | [打地鼠](../problems/cn_special/LCP/LCP_57_ZbAuEH.md) | Hard | `未刷` | 29.9% | 14 | Primary |
| LCP 58 | [积木拼接](../problems/cn_special/LCP/LCP_58_De4qBB.md) | Hard | `未刷` | 39.2% | 5 | Primary |
| LCP 71 | [集水器](../problems/cn_special/LCP/LCP_71_kskhHQ.md) | Hard | `未刷` | 56.1% | 9 | Secondary |
| LCR 013 | [二维区域和检索 - 矩阵不可变](../problems/cn_special/LCR/LCR_013_O4NDxx.md) | Medium | `未刷` | 69.0% | 98 | Primary |
| LCR 040 | [最大矩形](../problems/cn_special/LCR/LCR_040_PLYXKQ.md) | Hard | `未刷` | 59.2% | 104 | Primary |
| LCR 099 | [最小路径和](../problems/cn_special/LCR/LCR_099_0i0mDW.md) | Medium | `未刷` | 72.3% | 84 | Primary |
| LCR 121 | [寻找目标值 - 二维数组](../problems/cn_special/LCR/LCR_121_er-wei-shu-zu-zhong-de-cha-zhao-lcof.md) | Medium | `未刷` | 39.5% | 1042 | Primary |
| LCR 129 | [字母迷宫](../problems/cn_special/LCR/LCR_129_ju-zhen-zhong-de-lu-jing-lcof.md) | Medium | `未刷` | 45.8% | 848 | Primary |
| LCR 146 | [螺旋遍历二维数组](../problems/cn_special/LCR/LCR_146_shun-shi-zhen-da-yin-ju-zhen-lcof.md) | Easy | `未刷` | 41.6% | 621 | Primary |
| LCR 166 | [珠宝的最高价值](../problems/cn_special/LCR/LCR_166_li-wu-de-zui-da-jie-zhi-lcof.md) | Medium | `未刷` | 69.4% | 567 | Primary |
| 面试题 01.07 | [旋转矩阵](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_01_07_rotate-matrix-lcci.md) | Medium | `未刷` | 71.7% | 309 | Primary |
| 面试题 01.08 | [零矩阵](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_01_08_zero-matrix-lcci.md) | Medium | `未刷` | 62.9% | 182 | Primary |
| 面试题 08.02 | [迷路的机器人](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_08_02_robot-in-a-grid-lcci.md) | Medium | `未刷` | 35.7% | 134 | Primary |
| 面试题 10.09 | [排序矩阵查找](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_10_09_sorted-matrix-search-lcci.md) | Medium | `未刷` | 44.4% | 70 | Primary |
| 面试题 16.04 | [井字游戏](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_16_04_tic-tac-toe-lcci.md) | Medium | `未刷` | 48.4% | 46 | Primary |
| 面试题 16.22 | [兰顿蚂蚁](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_16_22_langtons-ant-lcci.md) | Medium | `未刷` | 58.7% | 36 | Primary |
| 面试题 17.23 | [最大黑方阵](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_17_23_max-black-square-lcci.md) | Medium | `未刷` | 39.1% | 60 | Primary |
| 面试题 17.24 | [最大子矩阵](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_17_24_max-submatrix-lcci.md) | Hard | `未刷` | 54.1% | 230 | Primary |
| 面试题 17.25 | [单词矩阵](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_17_25_word-rectangle-lcci.md) | Hard | `未刷` | 50.7% | 51 | Secondary |
