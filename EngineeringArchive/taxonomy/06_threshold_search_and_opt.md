# D06 — 阈值二分、参数灵敏度优化、数据切分与统计采样

[Taxonomy index](README.md)

## Domain Engineering Rationale & Project Mapping

先寻找可行性的单调性，再搜索阈值；把资源分配、最坏情况与采样误差分开建模。

- `Optical Alignment Threshold Analysis`
- `Calibration Sensitivity Simulation`
- `LOSO Dataset Balancing & QA Gates`

## Subpattern Summary

| Subpattern | Primary | Secondary | Solved | New & unsolved |
| --- | --- | --- | --- | --- |
| `binary_search_on_answer_and_thresholds` | 122 | 181 | 137 | 95 |
| `greedy_allocation_and_load_balancing` | 237 | 157 | 193 | 126 |
| `minimax_and_convex_optimization_tricks` | 14 | 9 | 11 | 6 |
| `probability_expectation_and_weighted_sampling` | 20 | 2 | 3 | 0 |

## Top 25 Post-2023 Unsolved Gems

227 in this domain (front-end numeric ID > 2750).

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 2895 | [最小处理时间](../problems/algorithms/2500-2999/2895_minimum-processing-time.md) | Medium | `新题2023+` | 77.3% | 18 | Primary |
| 3074 | [重新分装苹果](../problems/algorithms/3000-3499/3074_apple-redistribution-into-boxes.md) | Easy | `新题2023+` | 76.2% | 45 | Primary |
| 4026 | [工位的最大间隔](../problems/algorithms/4000-4499/4026_maximum-gap-between-stations.md) | Medium | `新题2023+` | 51.4% | 3 | Primary |
| 3449 | [最大化游戏分数的最小值](../problems/algorithms/3000-3499/3449_maximize-the-minimum-game-score.md) | Hard | `新题2023+` | 35.2% | 14 | Primary |
| 3419 | [图的最大边权的最小值](../problems/algorithms/3000-3499/3419_minimize-the-maximum-edge-weight-of-graph.md) | Medium | `新题2023+` | 52.5% | 11 | Secondary |
| 3500 | [将数组分割为子数组的最小代价](../problems/algorithms/3500-3999/3500_minimum-cost-to-divide-array-into-subarrays.md) | Hard | `新题2023+` | 45.6% | 10 | Secondary |
| 3357 | [最小化相邻元素的最大差值](../problems/algorithms/3000-3499/3357_minimize-the-maximum-adjacent-element-difference.md) | Hard | `新题2023+` | 25.7% | 8 | Primary |
| 3861 | [容量最小的箱子](../problems/algorithms/3500-3999/3861_minimum-capacity-box.md) | Easy | `新题2023+` | 70.9% | 3 | Primary |
| 2779 | [数组的最大美丽值](../problems/algorithms/2500-2999/2779_maximum-beauty-of-an-array-after-applying-operation.md) | Medium | `新题2023+` | 59.7% | 171 | Secondary |
| 2831 | [找出最长等值子数组](../problems/algorithms/2500-2999/2831_find-the-longest-equal-subarray.md) | Medium | `新题2023+` | 49.4% | 164 | Secondary |
| 4025 | [交通灯的最大等待时间](../problems/algorithms/4000-4499/4025_minimize-the-maximum-waiting-time-at-synchronized-traffic-lights.md) | Medium | `新题2023+` | 72.6% | 2 | Secondary |
| 2952 | [需要添加的硬币的最小数量](../problems/algorithms/2500-2999/2952_minimum-number-of-coins-to-be-added.md) | Medium | `新题2023+` | 64.7% | 109 | Primary |
| 3186 | [施咒的最大总伤害](../problems/algorithms/3000-3499/3186_maximum-total-damage-with-spell-casting.md) | Medium | `新题2023+` | 42.7% | 109 | Secondary |
| 4098 | [最小化 GCD 连通数组的最大值](../problems/algorithms/4000-4499/4098_minimize-the-maximum-value-of-gcd-connected-array.md) | Medium | `新题2023+` | 24.8% | 1 | Secondary |
| 2861 | [最大合金数](../problems/algorithms/2500-2999/2861_maximum-number-of-alloys.md) | Medium | `新题2023+` | 48.6% | 106 | Primary |
| 3439 | [重新安排会议得到最多空余时间 I](../problems/algorithms/3000-3499/3439_reschedule-meetings-for-maximum-free-time-i.md) | Medium | `新题2023+` | 60.1% | 106 | Secondary |
| 2789 | [合并后数组中的最大元素](../problems/algorithms/2500-2999/2789_largest-element-in-an-array-after-merge-operations.md) | Medium | `新题2023+` | 57.7% | 96 | Primary |
| 2824 | [统计和小于目标的下标对数目](../problems/algorithms/2500-2999/2824_count-pairs-whose-sum-is-less-than-target.md) | Easy | `新题2023+` | 80.8% | 95 | Primary |
| 3152 | [特殊数组 II](../problems/algorithms/3000-3499/3152_special-array-ii.md) | Medium | `新题2023+` | 46.2% | 87 | Secondary |
| 3542 | [将所有元素变为 0 的最少操作次数](../problems/algorithms/3500-3999/3542_minimum-operations-to-convert-all-elements-to-zero.md) | Medium | `新题2023+` | 57.0% | 72 | Secondary |
| 3261 | [统计满足 K 约束的子字符串数量 II](../problems/algorithms/3000-3499/3261_count-substrings-that-satisfy-k-constraint-ii.md) | Hard | `新题2023+` | 51.2% | 71 | Secondary |
| 3296 | [移山所需的最少秒数](../problems/algorithms/3000-3499/3296_minimum-number-of-seconds-to-make-mountain-height-zero.md) | Medium | `新题2023+` | 51.6% | 71 | Primary |
| 3634 | [使数组平衡的最少移除数目](../problems/algorithms/3500-3999/3634_minimum-removals-to-balance-array.md) | Medium | `新题2023+` | 47.9% | 69 | Secondary |
| 3479 | [水果成篮 III](../problems/algorithms/3000-3499/3479_fruits-into-baskets-iii.md) | Medium | `新题2023+` | 46.5% | 67 | Secondary |
| 3007 | [价值和小于等于 K 的最大数字](../problems/algorithms/3000-3499/3007_maximum-number-that-sum-of-the-prices-is-less-than-or-equal-to-k.md) | Medium | `新题2023+` | 50.6% | 65 | Secondary |

## Canonical Classics

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 2410 | [运动员和训练师的最大匹配数](../problems/algorithms/2000-2499/2410_maximum-matching-of-players-with-trainers.md) | Medium | `已刷` | 73.8% | 47 | Primary |
| 528 | [按权重随机选择](../problems/algorithms/0500-0999/0528_random-pick-with-weight.md) | Medium | `未刷` | 50.2% | 369 | Primary |
| 455 | [分发饼干](../problems/algorithms/0001-0499/0455_assign-cookies.md) | Easy | `已刷` | 55.8% | 993 | Primary |
| 875 | [爱吃香蕉的珂珂](../problems/algorithms/0500-0999/0875_koko-eating-bananas.md) | Medium | `未刷` | 50.6% | 772 | Primary |
| 1011 | [在 D 天内送达包裹的能力](../problems/algorithms/1000-1499/1011_capacity-to-ship-packages-within-d-days.md) | Medium | `未刷` | 63.7% | 707 | Primary |
| 470 | [用 Rand7() 实现 Rand10()](../problems/algorithms/0001-0499/0470_implement-rand10-using-rand7.md) | Medium | `未刷` | 55.9% | 533 | Primary |
| 1870 | [准时到达的列车最小时速](../problems/algorithms/1500-1999/1870_minimum-speed-to-arrive-on-time.md) | Medium | `已刷` | 44.8% | 123 | Primary |
| LCR 071 | [按权重随机选择](../problems/cn_special/LCR/LCR_071_cuyjEf.md) | Medium | `未刷` | 51.1% | 63 | Primary |
| 826 | [安排工作以达到最大收益](../problems/algorithms/0500-0999/0826_most-profit-assigning-work.md) | Medium | `未刷` | 51.9% | 193 | Primary |
| 2071 | [你可以安排的最多任务数目](../problems/algorithms/2000-2499/2071_maximum-number-of-tasks-you-can-assign.md) | Hard | `已刷` | 43.3% | 176 | Primary |
| LCR 073 | [爱吃香蕉的狒狒](../problems/cn_special/LCR/LCR_073_nZZqjQ.md) | Medium | `未刷` | 53.4% | 83 | Primary |
| 2895 | [最小处理时间](../problems/algorithms/2500-2999/2895_minimum-processing-time.md) | Medium | `新题2023+` | 77.3% | 18 | Primary |
| 877 | [石子游戏](../problems/algorithms/0500-0999/0877_stone-game.md) | Medium | `未刷` | 77.6% | 588 | Primary |
| 1140 | [石子游戏 II](../problems/algorithms/1000-1499/1140_stone-game-ii.md) | Medium | `已刷` | 71.1% | 343 | Primary |
| 398 | [随机数索引](../problems/algorithms/0001-0499/0398_random-pick-index.md) | Medium | `未刷` | 68.0% | 297 | Primary |
| 497 | [非重叠矩形中的随机点](../problems/algorithms/0001-0499/0497_random-point-in-non-overlapping-rectangles.md) | Medium | `未刷` | 42.6% | 163 | Primary |
| 2029 | [石子游戏 IX](../problems/algorithms/2000-2499/2029_stone-game-ix.md) | Medium | `已刷` | 48.9% | 163 | Primary |
| 1406 | [石子游戏 III](../problems/algorithms/1000-1499/1406_stone-game-iii.md) | Hard | `已刷` | 65.4% | 159 | Primary |
| 1690 | [石子游戏 VII](../problems/algorithms/1500-1999/1690_stone-game-vii.md) | Medium | `已刷` | 65.7% | 153 | Primary |
| 1686 | [石子游戏 VI](../problems/algorithms/1500-1999/1686_stone-game-vi.md) | Medium | `已刷` | 65.6% | 129 | Primary |
| 1510 | [石子游戏 IV](../problems/algorithms/1500-1999/1510_stone-game-iv.md) | Hard | `已刷` | 67.2% | 94 | Primary |
| 1872 | [石子游戏 VIII](../problems/algorithms/1500-1999/1872_stone-game-viii.md) | Hard | `已刷` | 70.9% | 71 | Primary |
| 3074 | [重新分装苹果](../problems/algorithms/3000-3499/3074_apple-redistribution-into-boxes.md) | Easy | `新题2023+` | 76.2% | 45 | Primary |
| 710 | [黑名单中的随机数](../problems/algorithms/0500-0999/0710_random-pick-with-blacklist.md) | Hard | `未刷` | 43.4% | 259 | Primary |
| 382 | [链表随机节点](../problems/algorithms/0001-0499/0382_linked-list-random-node.md) | Medium | `未刷` | 72.7% | 390 | Primary |

## Complete Problem Index

### binary_search_on_answer_and_thresholds

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 4 | [寻找两个正序数组的中位数](../problems/algorithms/0001-0499/0004_median-of-two-sorted-arrays.md) | Hard | `已刷` | 45.1% | 8102 | Primary |
| 33 | [搜索旋转排序数组](../problems/algorithms/0001-0499/0033_search-in-rotated-sorted-array.md) | Medium | `已刷` | 46.7% | 3485 | Primary |
| 34 | [在排序数组中查找元素的第一个和最后一个位置](../problems/algorithms/0001-0499/0034_find-first-and-last-position-of-element-in-sorted-array.md) | Medium | `已刷` | 47.2% | 3350 | Primary |
| 35 | [搜索插入位置](../problems/algorithms/0001-0499/0035_search-insert-position.md) | Easy | `已刷` | 50.1% | 2746 | Primary |
| 69 | [x 的平方根 ](../problems/algorithms/0001-0499/0069_sqrtx.md) | Easy | `已刷` | 39.0% | 1800 | Primary |
| 74 | [搜索二维矩阵](../problems/algorithms/0001-0499/0074_search-a-2d-matrix.md) | Medium | `已刷` | 52.4% | 1204 | Secondary |
| 81 | [搜索旋转排序数组 II](../problems/algorithms/0001-0499/0081_search-in-rotated-sorted-array-ii.md) | Medium | `已刷` | 41.6% | 885 | Primary |
| 153 | [寻找旋转排序数组中的最小值](../problems/algorithms/0001-0499/0153_find-minimum-in-rotated-sorted-array.md) | Medium | `已刷` | 59.6% | 1421 | Primary |
| 154 | [寻找旋转排序数组中的最小值 II](../problems/algorithms/0001-0499/0154_find-minimum-in-rotated-sorted-array-ii.md) | Hard | `已刷` | 51.1% | 769 | Primary |
| 162 | [寻找峰值](../problems/algorithms/0001-0499/0162_find-peak-element.md) | Medium | `已刷` | 50.0% | 1538 | Primary |
| 167 | [两数之和 II - 输入有序数组](../problems/algorithms/0001-0499/0167_two-sum-ii-input-array-is-sorted.md) | Medium | `已刷` | 61.1% | 1424 | Primary |
| 209 | [长度最小的子数组](../problems/algorithms/0001-0499/0209_minimum-size-subarray-sum.md) | Medium | `已刷` | 47.6% | 2768 | Secondary |
| 222 | [完全二叉树的节点个数](../problems/algorithms/0001-0499/0222_count-complete-tree-nodes.md) | Medium | `已刷` | 81.4% | 1340 | Secondary |
| 240 | [搜索二维矩阵 II](../problems/algorithms/0001-0499/0240_search-a-2d-matrix-ii.md) | Medium | `未刷` | 57.8% | 1888 | Secondary |
| 268 | [丢失的数字](../problems/algorithms/0001-0499/0268_missing-number.md) | Easy | `已刷` | 68.2% | 930 | Secondary |
| 275 | [H 指数 II](../problems/algorithms/0001-0499/0275_h-index-ii.md) | Medium | `未刷` | 44.5% | 413 | Primary |
| 278 | [第一个错误的版本](../problems/algorithms/0001-0499/0278_first-bad-version.md) | Easy | `已刷` | 46.2% | 1069 | Primary |
| 287 | [寻找重复数](../problems/algorithms/0001-0499/0287_find-the-duplicate-number.md) | Medium | `未刷` | 68.3% | 2854 | Secondary |
| 300 | [最长递增子序列](../problems/algorithms/0001-0499/0300_longest-increasing-subsequence.md) | Medium | `未刷` | 59.2% | 4344 | Secondary |
| 315 | [计算右侧小于当前元素的个数](../problems/algorithms/0001-0499/0315_count-of-smaller-numbers-after-self.md) | Hard | `已刷` | 44.8% | 1186 | Secondary |
| 327 | [区间和的个数](../problems/algorithms/0001-0499/0327_count-of-range-sum.md) | Hard | `已刷` | 41.2% | 624 | Secondary |
| 349 | [两个数组的交集](../problems/algorithms/0001-0499/0349_intersection-of-two-arrays.md) | Easy | `已刷` | 75.1% | 1036 | Primary |
| 350 | [两个数组的交集 II](../problems/algorithms/0001-0499/0350_intersection-of-two-arrays-ii.md) | Easy | `已刷` | 59.1% | 1156 | Primary |
| 354 | [俄罗斯套娃信封问题](../problems/algorithms/0001-0499/0354_russian-doll-envelopes.md) | Hard | `已刷` | 35.2% | 1161 | Secondary |
| 363 | [矩形区域不超过 K 的最大数值和](../problems/algorithms/0001-0499/0363_max-sum-of-rectangle-no-larger-than-k.md) | Hard | `已刷` | 49.3% | 533 | Secondary |
| 367 | [有效的完全平方数](../problems/algorithms/0001-0499/0367_valid-perfect-square.md) | Easy | `已刷` | 45.5% | 638 | Primary |
| 374 | [猜数字大小](../problems/algorithms/0001-0499/0374_guess-number-higher-or-lower.md) | Easy | `已刷` | 53.3% | 380 | Primary |
| 378 | [有序矩阵中第 K 小的元素](../problems/algorithms/0001-0499/0378_kth-smallest-element-in-a-sorted-matrix.md) | Medium | `未刷` | 65.1% | 1187 | Secondary |
| 400 | [第 N 位数字](../problems/algorithms/0001-0499/0400_nth-digit.md) | Medium | `已刷` | 45.9% | 449 | Primary |
| 410 | [分割数组的最大值](../problems/algorithms/0001-0499/0410_split-array-largest-sum.md) | Hard | `未刷` | 61.0% | 1148 | Secondary |
| 436 | [寻找右区间](../problems/algorithms/0001-0499/0436_find-right-interval.md) | Medium | `未刷` | 58.3% | 297 | Secondary |
| 441 | [排列硬币](../problems/algorithms/0001-0499/0441_arranging-coins.md) | Easy | `已刷` | 45.1% | 332 | Primary |
| 456 | [132 模式](../problems/algorithms/0001-0499/0456_132-pattern.md) | Medium | `未刷` | 37.2% | 960 | Secondary |
| 475 | [供暖器](../problems/algorithms/0001-0499/0475_heaters.md) | Medium | `已刷` | 42.4% | 541 | Primary |
| 483 | [最小好进制](../problems/algorithms/0001-0499/0483_smallest-good-base.md) | Hard | `未刷` | 58.7% | 175 | Primary |
| 493 | [翻转对](../problems/algorithms/0001-0499/0493_reverse-pairs.md) | Hard | `未刷` | 39.2% | 510 | Secondary |
| 532 | [数组中的 k-diff 数对](../problems/algorithms/0500-0999/0532_k-diff-pairs-in-an-array.md) | Medium | `已刷` | 47.2% | 303 | Primary |
| 540 | [有序数组中的单一元素](../problems/algorithms/0500-0999/0540_single-element-in-a-sorted-array.md) | Medium | `未刷` | 60.5% | 766 | Primary |
| 611 | [有效三角形的个数](../problems/algorithms/0500-0999/0611_valid-triangle-number.md) | Medium | `未刷` | 55.5% | 726 | Primary |
| 633 | [平方数之和](../problems/algorithms/0500-0999/0633_sum-of-square-numbers.md) | Medium | `未刷` | 38.6% | 526 | Primary |
| 658 | [找到 K 个最接近的元素](../problems/algorithms/0500-0999/0658_find-k-closest-elements.md) | Medium | `未刷` | 49.0% | 684 | Secondary |
| 668 | [乘法表中第k小的数](../problems/algorithms/0500-0999/0668_kth-smallest-number-in-multiplication-table.md) | Hard | `未刷` | 60.2% | 408 | Secondary |
| 704 | [二分查找](../problems/algorithms/0500-0999/0704_binary-search.md) | Easy | `未刷` | 56.2% | 1923 | Primary |
| 713 | [乘积小于 K 的子数组](../problems/algorithms/0500-0999/0713_subarray-product-less-than-k.md) | Medium | `未刷` | 54.4% | 939 | Secondary |
| 719 | [找出第 K 小的数对距离](../problems/algorithms/0500-0999/0719_find-k-th-smallest-pair-distance.md) | Hard | `未刷` | 49.7% | 507 | Primary |
| 729 | [我的日程安排表 I](../problems/algorithms/0500-0999/0729_my-calendar-i.md) | Medium | `未刷` | 59.6% | 348 | Secondary |
| 744 | [寻找比目标字母大的最小字母](../problems/algorithms/0500-0999/0744_find-smallest-letter-greater-than-target.md) | Easy | `未刷` | 53.0% | 365 | Primary |
| 754 | [到达终点数字](../problems/algorithms/0500-0999/0754_reach-a-number.md) | Medium | `未刷` | 51.6% | 434 | Secondary |
| 786 | [第 K 个最小的质数分数](../problems/algorithms/0500-0999/0786_k-th-smallest-prime-fraction.md) | Medium | `未刷` | 67.9% | 317 | Secondary |
| 792 | [匹配子序列的单词数](../problems/algorithms/0500-0999/0792_number-of-matching-subsequences.md) | Medium | `未刷` | 51.1% | 446 | Secondary |
| 793 | [阶乘函数后 K 个零](../problems/algorithms/0500-0999/0793_preimage-size-of-factorial-zeroes-function.md) | Hard | `未刷` | 49.2% | 227 | Primary |
| 825 | [适龄的朋友](../problems/algorithms/0500-0999/0825_friends-of-appropriate-ages.md) | Medium | `未刷` | 47.5% | 285 | Primary |
| 852 | [山脉数组的峰顶索引](../problems/algorithms/0500-0999/0852_peak-index-in-a-mountain-array.md) | Medium | `未刷` | 67.5% | 498 | Primary |
| 853 | [车队](../problems/algorithms/0500-0999/0853_car-fleet.md) | Medium | `未刷` | 47.7% | 264 | Secondary |
| 862 | [和至少为 K 的最短子数组](../problems/algorithms/0500-0999/0862_shortest-subarray-with-sum-at-least-k.md) | Hard | `未刷` | 29.4% | 823 | Secondary |
| 875 | [爱吃香蕉的珂珂](../problems/algorithms/0500-0999/0875_koko-eating-bananas.md) | Medium | `未刷` | 50.6% | 772 | Primary |
| 878 | [第 N 个神奇数字](../problems/algorithms/0500-0999/0878_nth-magical-number.md) | Hard | `未刷` | 40.7% | 265 | Secondary |
| 887 | [鸡蛋掉落](../problems/algorithms/0500-0999/0887_super-egg-drop.md) | Hard | `未刷` | 33.4% | 1119 | Secondary |
| 888 | [公平的糖果交换](../problems/algorithms/0500-0999/0888_fair-candy-swap.md) | Easy | `未刷` | 64.1% | 262 | Primary |
| 902 | [最大为 N 的数字组合](../problems/algorithms/0500-0999/0902_numbers-at-most-n-given-digit-set.md) | Hard | `未刷` | 49.0% | 320 | Secondary |
| 911 | [在线选举](../problems/algorithms/0500-0999/0911_online-election.md) | Medium | `未刷` | 55.5% | 196 | Primary |
| 981 | [基于时间的键值存储](../problems/algorithms/0500-0999/0981_time-based-key-value-store.md) | Medium | `未刷` | 53.9% | 294 | Secondary |
| 1004 | [最大连续1的个数 III](../problems/algorithms/1000-1499/1004_max-consecutive-ones-iii.md) | Medium | `未刷` | 62.3% | 870 | Secondary |
| 1011 | [在 D 天内送达包裹的能力](../problems/algorithms/1000-1499/1011_capacity-to-ship-packages-within-d-days.md) | Medium | `未刷` | 63.7% | 707 | Primary |
| 1027 | [最长等差数列](../problems/algorithms/1000-1499/1027_longest-arithmetic-subsequence.md) | Medium | `未刷` | 51.5% | 448 | Secondary |
| 1095 | [山脉数组中查找目标值](../problems/algorithms/1000-1499/1095_find-in-mountain-array.md) | Hard | `已刷` | 38.8% | 208 | Primary |
| 1146 | [快照数组](../problems/algorithms/1000-1499/1146_snapshot-array.md) | Medium | `已刷` | 39.1% | 244 | Secondary |
| 1157 | [子数组中占绝大多数的元素](../problems/algorithms/1000-1499/1157_online-majority-element-in-subarray.md) | Hard | `已刷` | 47.4% | 182 | Secondary |
| 1170 | [比较字符串最小字母出现频次](../problems/algorithms/1000-1499/1170_compare-strings-by-frequency-of-the-smallest-character.md) | Medium | `已刷` | 67.1% | 172 | Primary |
| 1187 | [使数组严格递增](../problems/algorithms/1000-1499/1187_make-array-strictly-increasing.md) | Hard | `已刷` | 60.4% | 260 | Secondary |
| 1201 | [丑数 III](../problems/algorithms/1000-1499/1201_ugly-number-iii.md) | Medium | `已刷` | 34.1% | 191 | Secondary |
| 1208 | [尽可能使字符串相等](../problems/algorithms/1000-1499/1208_get-equal-substrings-within-budget.md) | Medium | `已刷` | 54.7% | 286 | Secondary |
| 1235 | [规划兼职工作](../problems/algorithms/1000-1499/1235_maximum-profit-in-job-scheduling.md) | Hard | `已刷` | 60.3% | 513 | Secondary |
| 1237 | [找出给定方程的正整数解](../problems/algorithms/1000-1499/1237_find-positive-integer-solution-for-a-given-equation.md) | Medium | `已刷` | 78.5% | 134 | Primary |
| 1268 | [搜索推荐系统](../problems/algorithms/1000-1499/1268_search-suggestions-system.md) | Medium | `已刷` | 62.8% | 229 | Secondary |
| 1283 | [使结果不超过阈值的最小除数](../problems/algorithms/1000-1499/1283_find-the-smallest-divisor-given-a-threshold.md) | Medium | `已刷` | 58.1% | 166 | Secondary |
| 1292 | [元素和小于等于阈值的正方形的最大边长](../problems/algorithms/1000-1499/1292_maximum-side-length-of-a-square-with-sum-less-than-or-equal-to-threshold.md) | Medium | `已刷` | 59.2% | 160 | Secondary |
| 1300 | [转变数组后最接近目标值的数组和](../problems/algorithms/1000-1499/1300_sum-of-mutated-array-closest-to-target.md) | Medium | `已刷` | 47.2% | 216 | Primary |
| 1337 | [矩阵中战斗力最弱的 K 行](../problems/algorithms/1000-1499/1337_the-k-weakest-rows-in-a-matrix.md) | Easy | `已刷` | 68.7% | 248 | Secondary |
| 1346 | [检查整数及其两倍数是否存在](../problems/algorithms/1000-1499/1346_check-if-n-and-its-double-exist.md) | Easy | `已刷` | 42.3% | 123 | Primary |
| 1348 | [推文计数](../problems/algorithms/1000-1499/1348_tweet-counts-per-frequency.md) | Medium | `已刷` | 39.6% | 39 | Secondary |
| 1351 | [统计有序矩阵中的负数](../problems/algorithms/1000-1499/1351_count-negative-numbers-in-a-sorted-matrix.md) | Easy | `已刷` | 75.7% | 220 | Secondary |
| 1385 | [两个数组间的距离值](../problems/algorithms/1000-1499/1385_find-the-distance-value-between-two-arrays.md) | Easy | `已刷` | 67.9% | 200 | Primary |
| 1439 | [有序矩阵中的第 k 个最小数组和](../problems/algorithms/1000-1499/1439_find-the-kth-smallest-sum-of-a-matrix-with-sorted-rows.md) | Hard | `已刷` | 66.5% | 202 | Secondary |
| 1477 | [找两个和为目标值且不重叠的子数组](../problems/algorithms/1000-1499/1477_find-two-non-overlapping-sub-arrays-each-with-target-sum.md) | Medium | `已刷` | 41.2% | 203 | Secondary |
| 1482 | [制作 m 束花所需的最少天数](../problems/algorithms/1000-1499/1482_minimum-number-of-days-to-make-m-bouquets.md) | Medium | `已刷` | 57.0% | 368 | Primary |
| 1488 | [避免洪水泛滥](../problems/algorithms/1000-1499/1488_avoid-flood-in-the-city.md) | Medium | `已刷` | 33.2% | 279 | Primary |
| 1498 | [满足条件的子序列数目](../problems/algorithms/1000-1499/1498_number-of-subsequences-that-satisfy-the-given-sum-condition.md) | Medium | `已刷` | 45.9% | 209 | Primary |
| 1508 | [子数组和排序后的区间和](../problems/algorithms/1500-1999/1508_range-sum-of-sorted-subarray-sums.md) | Medium | `已刷` | 59.5% | 96 | Secondary |
| 1539 | [第 k 个缺失的正整数](../problems/algorithms/1500-1999/1539_kth-missing-positive-number.md) | Easy | `已刷` | 55.8% | 285 | Primary |
| 1552 | [两球之间的磁力](../problems/algorithms/1500-1999/1552_magnetic-force-between-two-balls.md) | Medium | `已刷` | 64.8% | 237 | Primary |
| 1562 | [查找大小为 M 的最新分组](../problems/algorithms/1500-1999/1562_find-latest-group-of-size-m.md) | Medium | `已刷` | 40.2% | 95 | Primary |
| 1574 | [删除最短的子数组使剩余数组有序](../problems/algorithms/1500-1999/1574_shortest-subarray-to-be-removed-to-make-array-sorted.md) | Medium | `已刷` | 44.6% | 295 | Secondary |
| 1608 | [特殊数组的特征值](../problems/algorithms/1500-1999/1608_special-array-with-x-elements-greater-than-or-equal-x.md) | Easy | `已刷` | 61.9% | 224 | Primary |
| 1631 | [最小体力消耗路径](../problems/algorithms/1500-1999/1631_path-with-minimum-effort.md) | Medium | `已刷` | 54.5% | 589 | Secondary |
| 1648 | [销售价值减少的颜色球](../problems/algorithms/1500-1999/1648_sell-diminishing-valued-colored-balls.md) | Medium | `已刷` | 34.5% | 110 | Primary |
| 1649 | [通过指令创建有序数组](../problems/algorithms/1500-1999/1649_create-sorted-array-through-instructions.md) | Hard | `已刷` | 53.7% | 65 | Secondary |
| 1658 | [将 x 减到 0 的最小操作数](../problems/algorithms/1500-1999/1658_minimum-operations-to-reduce-x-to-zero.md) | Medium | `已刷` | 41.1% | 519 | Secondary |
| 1671 | [得到山形数组的最少删除次数](../problems/algorithms/1500-1999/1671_minimum-number-of-removals-to-make-mountain-array.md) | Hard | `已刷` | 50.4% | 162 | Secondary |
| 1712 | [将数组分成三个子数组的方案数](../problems/algorithms/1500-1999/1712_ways-to-split-array-into-three-subarrays.md) | Medium | `已刷` | 31.4% | 147 | Secondary |
| 1713 | [得到子序列的最少操作次数](../problems/algorithms/1500-1999/1713_minimum-operations-to-make-a-subsequence.md) | Hard | `已刷` | 50.6% | 230 | Secondary |
| 1739 | [放置盒子](../problems/algorithms/1500-1999/1739_building-boxes.md) | Hard | `已刷` | 63.0% | 103 | Primary |
| 1751 | [最多可以参加的会议数目 II](../problems/algorithms/1500-1999/1751_maximum-number-of-events-that-can-be-attended-ii.md) | Hard | `已刷` | 62.7% | 142 | Secondary |
| 1760 | [袋子里最少数目的球](../problems/algorithms/1500-1999/1760_minimum-limit-of-balls-in-a-bag.md) | Medium | `已刷` | 64.7% | 319 | Primary |
| 1782 | [统计点对的数目](../problems/algorithms/1500-1999/1782_count-pairs-of-nodes.md) | Hard | `已刷` | 55.1% | 181 | Secondary |
| 1793 | [好子数组的最大分数](../problems/algorithms/1500-1999/1793_maximum-score-of-a-good-subarray.md) | Hard | `已刷` | 57.1% | 191 | Secondary |
| 1802 | [有界数组中指定下标处的最大值](../problems/algorithms/1500-1999/1802_maximum-value-at-a-given-index-in-a-bounded-array.md) | Medium | `已刷` | 37.8% | 251 | Primary |
| 1818 | [绝对差值和](../problems/algorithms/1500-1999/1818_minimum-absolute-sum-difference.md) | Medium | `已刷` | 38.6% | 198 | Primary |
| 1838 | [最高频元素的频数](../problems/algorithms/1500-1999/1838_frequency-of-the-most-frequent-element.md) | Medium | `已刷` | 43.4% | 377 | Secondary |
| 1847 | [最近的房间](../problems/algorithms/1500-1999/1847_closest-room.md) | Hard | `已刷` | 51.1% | 88 | Primary |
| 1851 | [包含每个查询的最小区间](../problems/algorithms/1500-1999/1851_minimum-interval-to-include-each-query.md) | Hard | `已刷` | 53.4% | 178 | Secondary |
| 1855 | [下标对中的最大距离](../problems/algorithms/1500-1999/1855_maximum-distance-between-a-pair-of-values.md) | Medium | `已刷` | 60.1% | 105 | Primary |
| 1862 | [向下取整数对和](../problems/algorithms/1500-1999/1862_sum-of-floored-pairs.md) | Hard | `已刷` | 37.5% | 55 | Secondary |
| 1870 | [准时到达的列车最小时速](../problems/algorithms/1500-1999/1870_minimum-speed-to-arrive-on-time.md) | Medium | `已刷` | 44.8% | 123 | Primary |
| 1889 | [装包裹的最小浪费空间](../problems/algorithms/1500-1999/1889_minimum-space-wasted-from-packaging.md) | Hard | `已刷` | 33.1% | 49 | Secondary |
| 1894 | [找到需要补充粉笔的学生编号](../problems/algorithms/1500-1999/1894_find-the-student-that-will-replace-the-chalk.md) | Medium | `已刷` | 46.2% | 111 | Secondary |
| 1898 | [可移除字符的最大数目](../problems/algorithms/1500-1999/1898_maximum-number-of-removable-characters.md) | Medium | `已刷` | 45.9% | 93 | Primary |
| 1901 | [寻找峰值 II](../problems/algorithms/1500-1999/1901_find-a-peak-element-ii.md) | Medium | `未刷` | 57.5% | 200 | Secondary |
| 1923 | [最长公共子路径](../problems/algorithms/1500-1999/1923_longest-common-subpath.md) | Hard | `已刷` | 29.5% | 54 | Secondary |
| 1954 | [收集足够苹果的最小花园周长](../problems/algorithms/1500-1999/1954_minimum-garden-perimeter-to-collect-enough-apples.md) | Medium | `已刷` | 63.6% | 77 | Primary |
| 1964 | [找出到每个位置为止最长的有效障碍赛跑路线](../problems/algorithms/1500-1999/1964_find-the-longest-valid-obstacle-course-at-each-position.md) | Hard | `已刷` | 51.4% | 102 | Secondary |
| 1970 | [你能穿过矩阵的最后一天](../problems/algorithms/1500-1999/1970_last-day-where-you-can-still-cross.md) | Hard | `已刷` | 64.2% | 95 | Secondary |
| 2008 | [出租车的最大盈利](../problems/algorithms/2000-2499/2008_maximum-earnings-from-taxi.md) | Medium | `已刷` | 56.7% | 187 | Secondary |
| 2009 | [使数组连续的最少操作数](../problems/algorithms/2000-2499/2009_minimum-number-of-operations-to-make-array-continuous.md) | Hard | `已刷` | 51.8% | 110 | Secondary |
| 2024 | [考试的最大困扰度](../problems/algorithms/2000-2499/2024_maximize-the-confusion-of-an-exam.md) | Medium | `已刷` | 65.3% | 360 | Secondary |
| 2035 | [将数组分成两个数组并最小化数组和的差](../problems/algorithms/2000-2499/2035_partition-array-into-two-arrays-to-minimize-sum-difference.md) | Hard | `已刷` | 39.9% | 92 | Secondary |
| 2040 | [两个有序数组的第 K 小乘积](../problems/algorithms/2000-2499/2040_kth-smallest-product-of-two-sorted-arrays.md) | Hard | `已刷` | 49.4% | 90 | Primary |
| 2054 | [两个最好的不重叠活动](../problems/algorithms/2000-2499/2054_two-best-non-overlapping-events.md) | Medium | `已刷` | 52.6% | 98 | Secondary |
| 2055 | [蜡烛之间的盘子](../problems/algorithms/2000-2499/2055_plates-between-candles.md) | Medium | `已刷` | 45.2% | 208 | Secondary |
| 2064 | [分配给商店的最多商品的最小值](../problems/algorithms/2000-2499/2064_minimized-maximum-of-products-distributed-to-any-store.md) | Medium | `已刷` | 54.6% | 83 | Primary |
| 2070 | [每一个查询的最大美丽值](../problems/algorithms/2000-2499/2070_most-beautiful-item-for-each-query.md) | Medium | `已刷` | 60.4% | 76 | Primary |
| 2080 | [区间内查询数字的频率](../problems/algorithms/2000-2499/2080_range-frequency-queries.md) | Medium | `已刷` | 45.2% | 152 | Secondary |
| 2089 | [找出数组排序后的目标下标](../problems/algorithms/2000-2499/2089_find-target-indices-after-sorting-array.md) | Easy | `已刷` | 79.2% | 65 | Primary |
| 2106 | [摘水果](../problems/algorithms/2000-2499/2106_maximum-fruits-harvested-after-at-most-k-steps.md) | Hard | `已刷` | 49.1% | 209 | Secondary |
| 2111 | [使数组 K 递增的最少操作次数](../problems/algorithms/2000-2499/2111_minimum-operations-to-make-the-array-k-increasing.md) | Hard | `已刷` | 46.5% | 103 | Secondary |
| 2179 | [统计数组中好三元组数目](../problems/algorithms/2000-2499/2179_count-good-triplets-in-an-array.md) | Hard | `已刷` | 54.4% | 112 | Secondary |
| 2187 | [完成旅途的最少时间](../problems/algorithms/2000-2499/2187_minimum-time-to-complete-trips.md) | Medium | `已刷` | 40.3% | 171 | Primary |
| 2223 | [构造字符串的总得分和](../problems/algorithms/2000-2499/2223_sum-of-scores-of-built-strings.md) | Hard | `已刷` | 47.4% | 57 | Secondary |
| 2226 | [每个小孩最多能分到多少糖果](../problems/algorithms/2000-2499/2226_maximum-candies-allocated-to-k-children.md) | Medium | `已刷` | 42.1% | 121 | Primary |
| 2234 | [花园的最大总美丽值](../problems/algorithms/2000-2499/2234_maximum-total-beauty-of-the-gardens.md) | Hard | `已刷` | 40.5% | 67 | Secondary |
| 2250 | [统计包含每个点的矩形数目](../problems/algorithms/2000-2499/2250_count-number-of-rectangles-containing-each-point.md) | Medium | `已刷` | 38.2% | 60 | Secondary |
| 2251 | [花期内花的数目](../problems/algorithms/2000-2499/2251_number-of-flowers-in-full-bloom.md) | Hard | `已刷` | 52.9% | 170 | Secondary |
| 2258 | [逃离火灾](../problems/algorithms/2000-2499/2258_escape-the-spreading-fire.md) | Hard | `已刷` | 51.0% | 167 | Secondary |
| 2271 | [毯子覆盖的最多白色砖块数](../problems/algorithms/2000-2499/2271_maximum-white-tiles-covered-by-a-carpet.md) | Medium | `已刷` | 40.7% | 96 | Secondary |
| 2286 | [以组为单位订音乐会的门票](../problems/algorithms/2000-2499/2286_booking-concert-tickets-in-groups.md) | Hard | `已刷` | 37.6% | 79 | Secondary |
| 2300 | [咒语和药水的成功对数](../problems/algorithms/2000-2499/2300_successful-pairs-of-spells-and-potions.md) | Medium | `已刷` | 50.3% | 212 | Primary |
| 2302 | [统计得分小于 K 的子数组数目](../problems/algorithms/2000-2499/2302_count-subarrays-with-score-less-than-k.md) | Hard | `已刷` | 60.6% | 128 | Secondary |
| 2332 | [坐上公交的最晚时间](../problems/algorithms/2000-2499/2332_the-latest-time-to-catch-a-bus.md) | Medium | `已刷` | 31.6% | 99 | Secondary |
| 2333 | [最小差值平方和](../problems/algorithms/2000-2499/2333_minimum-sum-of-squared-difference.md) | Medium | `已刷` | 33.9% | 76 | Primary |
| 2354 | [优质数对的数目](../problems/algorithms/2000-2499/2354_number-of-excellent-pairs.md) | Hard | `已刷` | 48.2% | 50 | Secondary |
| 2358 | [分组的最大数量](../problems/algorithms/2000-2499/2358_maximum-number-of-groups-entering-a-competition.md) | Medium | `已刷` | 66.2% | 40 | Primary |
| 2389 | [和有限的最长子序列](../problems/algorithms/2000-2499/2389_longest-subsequence-with-limited-sum.md) | Easy | `未刷` | 73.9% | 211 | Secondary |
| 2398 | [预算内的最多机器人数目](../problems/algorithms/2000-2499/2398_maximum-number-of-robots-within-budget.md) | Hard | `已刷` | 45.3% | 94 | Secondary |
| 2411 | [按位或最大的最小子数组长度](../problems/algorithms/2000-2499/2411_smallest-subarrays-with-maximum-bitwise-or.md) | Medium | `已刷` | 54.9% | 83 | Secondary |
| 2424 | [最长上传前缀](../problems/algorithms/2000-2499/2424_longest-uploaded-prefix.md) | Medium | `已刷` | 58.5% | 26 | Secondary |
| 2426 | [满足不等式的数对数目](../problems/algorithms/2000-2499/2426_number-of-pairs-satisfying-inequality.md) | Hard | `已刷` | 49.4% | 30 | Secondary |
| 2439 | [最小化数组中的最大值](../problems/algorithms/2000-2499/2439_minimize-maximum-of-array.md) | Medium | `已刷` | 47.1% | 124 | Primary |
| 2448 | [使数组相等的最小开销](../problems/algorithms/2000-2499/2448_minimum-cost-to-make-array-equal.md) | Hard | `已刷` | 39.6% | 63 | Secondary |
| 2454 | [下一个更大元素 IV](../problems/algorithms/2000-2499/2454_next-greater-element-iv.md) | Hard | `已刷` | 55.0% | 161 | Secondary |
| 2476 | [二叉搜索树最近节点查询](../problems/algorithms/2000-2499/2476_closest-nodes-queries-in-a-binary-search-tree.md) | Medium | `已刷` | 52.8% | 104 | Secondary |
| 2498 | [青蛙过河 II](../problems/algorithms/2000-2499/2498_frog-jump-ii.md) | Medium | `已刷` | 65.1% | 41 | Primary |
| 2501 | [数组中最长的方波](../problems/algorithms/2500-2999/2501_longest-square-streak-in-an-array.md) | Medium | `已刷` | 44.9% | 28 | Secondary |
| 2517 | [礼盒的最大甜蜜度](../problems/algorithms/2500-2999/2517_maximum-tastiness-of-candy-basket.md) | Medium | `已刷` | 73.0% | 212 | Primary |
| 2529 | [正整数和负整数的最大计数](../problems/algorithms/2500-2999/2529_maximum-count-of-positive-integer-and-negative-integer.md) | Easy | `已刷` | 67.5% | 89 | Primary |
| 2540 | [最小公共值](../problems/algorithms/2500-2999/2540_minimum-common-value.md) | Easy | `已刷` | 62.7% | 49 | Primary |
| 2554 | [从一个范围内选择最多整数 I](../problems/algorithms/2500-2999/2554_maximum-number-of-integers-to-choose-from-a-range-i.md) | Medium | `已刷` | 59.9% | 22 | Primary |
| 2555 | [两个线段获得的最多奖品](../problems/algorithms/2500-2999/2555_maximize-win-from-two-segments.md) | Medium | `已刷` | 53.3% | 141 | Secondary |
| 2560 | [打家劫舍 IV](../problems/algorithms/2500-2999/2560_house-robber-iv.md) | Medium | `已刷` | 62.2% | 264 | Secondary |
| 2563 | [统计公平数对的数目](../problems/algorithms/2500-2999/2563_count-the-number-of-fair-pairs.md) | Medium | `已刷` | 48.9% | 193 | Primary |
| 2565 | [最少得分子序列](../problems/algorithms/2500-2999/2565_subsequence-with-the-minimum-score.md) | Hard | `已刷` | 39.4% | 52 | Primary |
| 2576 | [求出最多标记下标](../problems/algorithms/2500-2999/2576_find-the-maximum-number-of-marked-indices.md) | Medium | `已刷` | 50.5% | 149 | Primary |
| 2589 | [完成所有任务的最少时间](../problems/algorithms/2500-2999/2589_minimum-time-to-complete-all-tasks.md) | Hard | `未刷` | 59.0% | 96 | Secondary |
| 2594 | [修车的最少时间](../problems/algorithms/2500-2999/2594_minimum-time-to-repair-cars.md) | Medium | `未刷` | 51.1% | 256 | Primary |
| 2601 | [质数减法运算](../problems/algorithms/2500-2999/2601_prime-subtraction-operation.md) | Medium | `已刷` | 42.7% | 35 | Secondary |
| 2602 | [使数组元素全部相等的最少操作次数](../problems/algorithms/2500-2999/2602_minimum-operations-to-make-all-array-elements-equal.md) | Medium | `已刷` | 43.6% | 86 | Secondary |
| 2659 | [将数组清空](../problems/algorithms/2500-2999/2659_make-array-empty.md) | Hard | `已刷` | 42.8% | 46 | Secondary |
| 2713 | [矩阵中严格递增的单元格数](../problems/algorithms/2500-2999/2713_maximum-strictly-increasing-cells-in-a-matrix.md) | Hard | `已刷` | 52.1% | 88 | Secondary |
| 2736 | [最大和查询](../problems/algorithms/2500-2999/2736_maximum-sum-queries.md) | Hard | `已刷` | 52.1% | 131 | Secondary |
| 2779 | [数组的最大美丽值](../problems/algorithms/2500-2999/2779_maximum-beauty-of-an-array-after-applying-operation.md) | Medium | `新题2023+` | 59.7% | 171 | Secondary |
| 2790 | [长度递增组的最大数目](../problems/algorithms/2500-2999/2790_maximum-number-of-groups-with-increasing-length.md) | Hard | `新题2023+` | 25.0% | 43 | Primary |
| 2812 | [找出最安全路径](../problems/algorithms/2500-2999/2812_find-the-safest-path-in-a-grid.md) | Medium | `已刷` | 43.4% | 102 | Secondary |
| 2817 | [限制条件下元素之间的最小绝对差](../problems/algorithms/2500-2999/2817_minimum-absolute-difference-between-elements-with-constraint.md) | Medium | `新题2023+` | 34.3% | 35 | Primary |
| 2824 | [统计和小于目标的下标对数目](../problems/algorithms/2500-2999/2824_count-pairs-whose-sum-is-less-than-target.md) | Easy | `新题2023+` | 80.8% | 95 | Primary |
| 2826 | [将三个组排序](../problems/algorithms/2500-2999/2826_sorting-three-groups.md) | Medium | `新题2023+` | 68.0% | 54 | Secondary |
| 2830 | [销售利润最大化](../problems/algorithms/2500-2999/2830_maximize-the-profit-as-the-salesman.md) | Medium | `新题2023+` | 46.2% | 61 | Secondary |
| 2831 | [找出最长等值子数组](../problems/algorithms/2500-2999/2831_find-the-longest-equal-subarray.md) | Medium | `新题2023+` | 49.4% | 164 | Secondary |
| 2856 | [删除数对后的最小数组长度](../problems/algorithms/2500-2999/2856_minimum-array-length-after-pair-removals.md) | Medium | `新题2023+` | 42.0% | 46 | Primary |
| 2861 | [最大合金数](../problems/algorithms/2500-2999/2861_maximum-number-of-alloys.md) | Medium | `新题2023+` | 48.6% | 106 | Primary |
| 2926 | [平衡子序列的最大和](../problems/algorithms/2500-2999/2926_maximum-balanced-subsequence-sum.md) | Hard | `新题2023+` | 41.8% | 24 | Secondary |
| 2940 | [找到 Alice 和 Bob 可以相遇的建筑](../problems/algorithms/2500-2999/2940_find-building-where-alice-and-bob-can-meet.md) | Hard | `新题2023+` | 53.2% | 64 | Secondary |
| 2945 | [找到最大非递减数组的长度](../problems/algorithms/2500-2999/2945_find-maximum-non-decreasing-array-length.md) | Hard | `新题2023+` | 27.6% | 25 | Secondary |
| 2967 | [使数组成为等数数组的最小代价](../problems/algorithms/2500-2999/2967_minimum-cost-to-make-array-equalindromic.md) | Medium | `新题2023+` | 25.4% | 18 | Primary |
| 2968 | [执行操作使频率分数最大](../problems/algorithms/2500-2999/2968_apply-operations-to-maximize-frequency-score.md) | Hard | `新题2023+` | 52.6% | 34 | Secondary |
| 2970 | [统计移除递增子数组的数目 I](../problems/algorithms/2500-2999/2970_count-the-number-of-incremovable-subarrays-i.md) | Easy | `新题2023+` | 74.3% | 58 | Secondary |
| 2972 | [统计移除递增子数组的数目 II](../problems/algorithms/2500-2999/2972_count-the-number-of-incremovable-subarrays-ii.md) | Hard | `新题2023+` | 63.0% | 64 | Secondary |
| 2981 | [找出出现至少三次的最长特殊子字符串 I](../problems/algorithms/2500-2999/2981_find-longest-special-substring-that-occurs-thrice-i.md) | Medium | `新题2023+` | 58.8% | 55 | Secondary |
| 2982 | [找出出现至少三次的最长特殊子字符串 II](../problems/algorithms/2500-2999/2982_find-longest-special-substring-that-occurs-thrice-ii.md) | Medium | `新题2023+` | 51.9% | 63 | Secondary |
| 3006 | [找出数组中的美丽下标 I](../problems/algorithms/3000-3499/3006_find-beautiful-indices-in-the-given-array-i.md) | Medium | `新题2023+` | 45.5% | 7 | Secondary |
| 3007 | [价值和小于等于 K 的最大数字](../problems/algorithms/3000-3499/3007_maximum-number-that-sum-of-the-prices-is-less-than-or-equal-to-k.md) | Medium | `新题2023+` | 50.6% | 65 | Secondary |
| 3008 | [找出数组中的美丽下标 II](../problems/algorithms/3000-3499/3008_find-beautiful-indices-in-the-given-array-ii.md) | Hard | `新题2023+` | 32.0% | 13 | Secondary |
| 3048 | [标记所有下标的最早秒数 I](../problems/algorithms/3000-3499/3048_earliest-second-to-mark-indices-i.md) | Medium | `新题2023+` | 49.1% | 51 | Primary |
| 3049 | [标记所有下标的最早秒数 II](../problems/algorithms/3000-3499/3049_earliest-second-to-mark-indices-ii.md) | Hard | `新题2023+` | 26.9% | 24 | Primary |
| 3113 | [边界元素是最大值的子数组数目](../problems/algorithms/3000-3499/3113_find-the-number-of-subarrays-where-boundary-elements-are-maximum.md) | Hard | `新题2023+` | 50.0% | 26 | Secondary |
| 3116 | [单面值组合的第 K 小金额](../problems/algorithms/3000-3499/3116_kth-smallest-amount-with-single-denomination-combination.md) | Hard | `新题2023+` | 37.5% | 28 | Secondary |
| 3134 | [找出唯一性数组的中位数](../problems/algorithms/3000-3499/3134_find-the-median-of-the-uniqueness-array.md) | Hard | `新题2023+` | 50.4% | 60 | Secondary |
| 3143 | [正方形中的最多点数](../problems/algorithms/3000-3499/3143_maximum-points-inside-the-square.md) | Medium | `新题2023+` | 53.8% | 59 | Primary |
| 3145 | [大数组元素的乘积](../problems/algorithms/3000-3499/3145_find-products-of-elements-of-big-array.md) | Hard | `新题2023+` | 61.9% | 35 | Secondary |
| 3152 | [特殊数组 II](../problems/algorithms/3000-3499/3152_special-array-ii.md) | Medium | `新题2023+` | 46.2% | 87 | Secondary |
| 3161 | [物块放置查询](../problems/algorithms/3000-3499/3161_block-placement-queries.md) | Hard | `新题2023+` | 35.2% | 38 | Secondary |
| 3186 | [施咒的最大总伤害](../problems/algorithms/3000-3499/3186_maximum-total-damage-with-spell-casting.md) | Medium | `新题2023+` | 42.7% | 109 | Secondary |
| 3261 | [统计满足 K 约束的子字符串数量 II](../problems/algorithms/3000-3499/3261_count-substrings-that-satisfy-k-constraint-ii.md) | Hard | `新题2023+` | 51.2% | 71 | Secondary |
| 3281 | [范围内整数的最大得分](../problems/algorithms/3000-3499/3281_maximize-score-of-numbers-in-ranges.md) | Medium | `新题2023+` | 42.1% | 41 | Primary |
| 3288 | [最长上升路径的长度](../problems/algorithms/3000-3499/3288_length-of-the-longest-increasing-path.md) | Hard | `新题2023+` | 26.1% | 13 | Secondary |
| 3296 | [移山所需的最少秒数](../problems/algorithms/3000-3499/3296_minimum-number-of-seconds-to-make-mountain-height-zero.md) | Medium | `新题2023+` | 51.6% | 71 | Primary |
| 3312 | [查询排序后的最大公约数](../problems/algorithms/3000-3499/3312_sorted-gcd-pair-queries.md) | Hard | `新题2023+` | 57.5% | 26 | Secondary |
| 3346 | [执行操作后元素的最高频率 I](../problems/algorithms/3000-3499/3346_maximum-frequency-of-an-element-after-performing-operations-i.md) | Medium | `新题2023+` | 41.9% | 38 | Secondary |
| 3347 | [执行操作后元素的最高频率 II](../problems/algorithms/3000-3499/3347_maximum-frequency-of-an-element-after-performing-operations-ii.md) | Hard | `新题2023+` | 58.1% | 28 | Secondary |
| 3350 | [检测相邻递增子数组 II](../problems/algorithms/3000-3499/3350_adjacent-increasing-subarrays-detection-ii.md) | Medium | `新题2023+` | 55.0% | 42 | Primary |
| 3356 | [零数组变换 II](../problems/algorithms/3000-3499/3356_zero-array-transformation-ii.md) | Medium | `新题2023+` | 45.2% | 60 | Secondary |
| 3398 | [字符相同的最短子字符串 I](../problems/algorithms/3000-3499/3398_smallest-substring-with-identical-characters-i.md) | Hard | `新题2023+` | 23.5% | 1 | Secondary |
| 3399 | [字符相同的最短子字符串 II](../problems/algorithms/3000-3499/3399_smallest-substring-with-identical-characters-ii.md) | Hard | `新题2023+` | 46.8% | 7 | Secondary |
| 3413 | [收集连续 K 个袋子可以获得的最多硬币数量](../problems/algorithms/3000-3499/3413_maximum-coins-from-k-consecutive-bags.md) | Medium | `新题2023+` | 28.8% | 20 | Secondary |
| 3414 | [不重叠区间的最大得分](../problems/algorithms/3000-3499/3414_maximum-score-of-non-overlapping-intervals.md) | Hard | `新题2023+` | 59.4% | 17 | Secondary |
| 3453 | [分割正方形 I](../problems/algorithms/3000-3499/3453_separate-squares-i.md) | Medium | `新题2023+` | 54.8% | 45 | Primary |
| 3454 | [分割正方形 II](../problems/algorithms/3000-3499/3454_separate-squares-ii.md) | Hard | `新题2023+` | 61.2% | 24 | Secondary |
| 3455 | [最短匹配子字符串](../problems/algorithms/3000-3499/3455_shortest-matching-substring.md) | Hard | `新题2023+` | 37.8% | 12 | Secondary |
| 3464 | [正方形上的点之间的最大距离](../problems/algorithms/3000-3499/3464_maximize-the-distance-between-points-on-a-square.md) | Hard | `新题2023+` | 57.6% | 37 | Secondary |
| 3477 | [水果成篮 II](../problems/algorithms/3000-3499/3477_fruits-into-baskets-ii.md) | Easy | `新题2023+` | 73.1% | 24 | Secondary |
| 3479 | [水果成篮 III](../problems/algorithms/3000-3499/3479_fruits-into-baskets-iii.md) | Medium | `新题2023+` | 46.5% | 67 | Secondary |
| 3488 | [距离最小相等元素查询](../problems/algorithms/3000-3499/3488_closest-equal-element-queries.md) | Medium | `新题2023+` | 47.7% | 63 | Primary |
| 3501 | [操作后最大活跃区段数 II](../problems/algorithms/3500-3999/3501_maximize-active-section-with-trade-ii.md) | Hard | `新题2023+` | 62.6% | 13 | Secondary |
| 3508 | [设计路由器](../problems/algorithms/3500-3999/3508_implement-router.md) | Medium | `新题2023+` | 39.0% | 40 | Secondary |
| 3532 | [针对图的路径存在性查询 I](../problems/algorithms/3500-3999/3532_path-existence-queries-in-a-graph-i.md) | Medium | `新题2023+` | 64.9% | 35 | Secondary |
| 3600 | [升级后最大生成树稳定性](../problems/algorithms/3500-3999/3600_maximize-spanning-tree-stability-with-upgrades.md) | Hard | `新题2023+` | 61.1% | 33 | Secondary |
| 3605 | [数组的最小稳定性因子](../problems/algorithms/3500-3999/3605_minimum-stability-factor-of-array.md) | Hard | `新题2023+` | 45.0% | 2 | Secondary |
| 3608 | [包含 K 个连通分量需要的最小时间](../problems/algorithms/3500-3999/3608_minimum-time-for-k-connected-components.md) | Medium | `新题2023+` | 55.2% | 11 | Secondary |
| 3613 | [最小化连通分量的最大成本](../problems/algorithms/3500-3999/3613_minimize-maximum-component-cost.md) | Medium | `新题2023+` | 48.7% | 15 | Secondary |
| 3620 | [恢复网络路径](../problems/algorithms/3500-3999/3620_network-recovery-pathways.md) | Hard | `新题2023+` | 51.2% | 24 | Secondary |
| 3633 | [最早完成陆地和水上游乐设施的时间 I](../problems/algorithms/3500-3999/3633_earliest-finish-time-for-land-and-water-rides-i.md) | Easy | `新题2023+` | 73.8% | 24 | Primary |
| 3634 | [使数组平衡的最少移除数目](../problems/algorithms/3500-3999/3634_minimum-removals-to-balance-array.md) | Medium | `新题2023+` | 47.9% | 69 | Secondary |
| 3635 | [最早完成陆地和水上游乐设施的时间 II](../problems/algorithms/3500-3999/3635_earliest-finish-time-for-land-and-water-rides-ii.md) | Medium | `新题2023+` | 72.6% | 24 | Primary |
| 3636 | [查询超过阈值频率最高元素](../problems/algorithms/3500-3999/3636_threshold-majority-queries.md) | Hard | `新题2023+` | 44.1% | 5 | Secondary |
| 3639 | [变为活跃状态的最小时间](../problems/algorithms/3500-3999/3639_minimum-time-to-activate-string.md) | Medium | `新题2023+` | 46.6% | 15 | Primary |
| 3661 | [可以被机器人摧毁的最大墙壁数目](../problems/algorithms/3500-3999/3661_maximum-walls-destroyed-by-robots.md) | Hard | `新题2023+` | 60.2% | 24 | Secondary |
| 3709 | [设计考试分数记录器](../problems/algorithms/3500-3999/3709_design-exam-scores-tracker.md) | Medium | `新题2023+` | 56.4% | 6 | Secondary |
| 3710 | [最大划分因子](../problems/algorithms/3500-3999/3710_maximum-partition-factor.md) | Hard | `新题2023+` | 48.6% | 6 | Secondary |
| 3722 | [反转后字典序最小的字符串](../problems/algorithms/3500-3999/3722_lexicographically-smallest-string-after-reverse.md) | Medium | `新题2023+` | 60.1% | 4 | Primary |
| 3733 | [完成所有送货任务的最少时间](../problems/algorithms/3500-3999/3733_minimum-time-to-complete-all-deliveries.md) | Medium | `新题2023+` | 44.8% | 6 | Primary |
| 3748 | [统计稳定子数组的数目](../problems/algorithms/3500-3999/3748_count-stable-subarrays.md) | Hard | `新题2023+` | 45.0% | 9 | Secondary |
| 3759 | [统计合格元素的数目](../problems/algorithms/3500-3999/3759_count-elements-with-at-least-k-greater-values.md) | Medium | `新题2023+` | 35.8% | 11 | Primary |
| 3762 | [使数组元素相等的最小操作次数](../problems/algorithms/3500-3999/3762_minimum-operations-to-equalize-subarrays.md) | Hard | `新题2023+` | 47.3% | 11 | Secondary |
| 3766 | [将数字变成二进制回文数的最少操作](../problems/algorithms/3500-3999/3766_minimum-operations-to-make-binary-palindrome.md) | Medium | `新题2023+` | 55.1% | 4 | Secondary |
| 3771 | [探索地牢的得分](../problems/algorithms/3500-3999/3771_total-score-of-dungeon-runs.md) | Medium | `新题2023+` | 39.4% | 8 | Secondary |
| 3814 | [预算下的最大总容量](../problems/algorithms/3500-3999/3814_maximum-capacity-within-budget.md) | Medium | `新题2023+` | 36.3% | 19 | Primary |
| 3824 | [减小数组使其满足条件的最小 K 值](../problems/algorithms/3500-3999/3824_minimum-k-to-reduce-array-within-limit.md) | Medium | `新题2023+` | 40.4% | 7 | Primary |
| 3826 | [最小分割分数](../problems/algorithms/3500-3999/3826_minimum-partition-score.md) | Hard | `新题2023+` | 47.0% | 5 | Secondary |
| 3861 | [容量最小的箱子](../problems/algorithms/3500-3999/3861_minimum-capacity-box.md) | Easy | `新题2023+` | 70.9% | 3 | Primary |
| 3896 | [将数组转换为交替质数数组的最少操作次数](../problems/algorithms/3500-3999/3896_minimum-operations-to-transform-array-into-alternating-prime.md) | Medium | `新题2023+` | 53.3% | 3 | Secondary |
| 3932 | [统计区间内的完全 K 次幂数量](../problems/algorithms/3500-3999/3932_count-k-th-roots-in-a-range.md) | Medium | `新题2023+` | 30.0% | 7 | Secondary |
| 3956 | [M 个非重叠子数组最大和 I](../problems/algorithms/3500-3999/3956_maximum-sum-of-m-non-overlapping-subarrays-i.md) | Hard | `新题2023+` | 41.1% | 5 | Secondary |
| 3957 | [M 个非重叠子数组最大和 II](../problems/algorithms/3500-3999/3957_maximum-sum-of-m-non-overlapping-subarrays-ii.md) | Hard | `新题2023+` | 38.8% | 0 | Secondary |
| 3961 | [设备评分的最大和](../problems/algorithms/3500-3999/3961_maximize-sum-of-device-ratings.md) | Medium | `新题2023+` | 59.5% | 1 | Primary |
| 3971 | [最大总价值](../problems/algorithms/3500-3999/3971_maximum-total-value.md) | Hard | `新题2023+` | 58.8% | 4 | Primary |
| 3985 | [回文子数组求和](../problems/algorithms/3500-3999/3985_palindromic-subarray-sum.md) | Hard | `新题2023+` | 59.2% | 3 | Secondary |
| 4008 | [击败所有怪物的最小初始强度](../problems/algorithms/4000-4499/4008_minimum-initial-strength-to-defeat-all-monsters.md) | Medium | `新题2023+` | 51.5% | 2 | Secondary |
| 4012 | [统计每个班次结束后的未完成任务数](../problems/algorithms/4000-4499/4012_count-of-unfinished-tasks-after-each-shift.md) | Medium | `新题2023+` | 51.2% | 5 | Secondary |
| 4016 | [两个不重叠子正方形的最大面积](../problems/algorithms/4000-4499/4016_maximum-area-of-two-non-overlapping-square-submatrices.md) | Medium | `新题2023+` | 40.6% | 1 | Secondary |
| 4022 | [无限字符串里第 K 个数字](../problems/algorithms/4000-4499/4022_k-th-digit-in-infinite-string.md) | Medium | `新题2023+` | 46.2% | 1 | Primary |
| 4031 | [找到所有数组中消失的数字 II](../problems/algorithms/4000-4499/4031_find-all-numbers-disappeared-in-an-array-ii.md) | Medium | `新题2023+` | 55.0% | 1 | Secondary |
| 4051 | [统计遥远子数组的数目](../problems/algorithms/4000-4499/4051_count-subarrays-with-distant-sums.md) | Hard | `新题2023+` | 50.7% | 1 | Secondary |
| 4053 | [使每个元素变为回文数的最少操作次数](../problems/algorithms/4000-4499/4053_minimum-operations-to-make-every-element-palindromic.md) | Medium | `新题2023+` | 32.9% | 6 | Primary |
| 4055 | [统计影子数对 II](../problems/algorithms/4000-4499/4055_count-shadow-pairs-ii.md) | Hard | `新题2023+` | 54.1% | 1 | Secondary |
| 4064 | [至多一次取反能被 K 整除的最长子数组 II](../problems/algorithms/4000-4499/4064_longest-subarray-divisible-by-k-with-at-most-one-negation-ii.md) | Hard | `新题2023+` | 42.5% | 0 | Secondary |
| 4068 | [考虑空闲时间的会议最大收益](../problems/algorithms/4000-4499/4068_maximize-meeting-earnings-with-idle-gaps.md) | Hard | `新题2023+` | 54.4% | 3 | Secondary |
| LCP 08 | [剧情触发时间](../problems/cn_special/LCP/LCP_08_ju-qing-hong-fa-shi-jian.md) | Medium | `未刷` | 41.3% | 71 | Primary |
| LCP 12 | [小张刷题计划](../problems/cn_special/LCP/LCP_12_xiao-zhang-shua-ti-ji-hua.md) | Medium | `未刷` | 44.9% | 118 | Primary |
| LCP 18 | [早餐组合](../problems/cn_special/LCP/LCP_18_2vYnGI.md) | Easy | `未刷` | 33.5% | 116 | Primary |
| LCP 28 | [采购方案](../problems/cn_special/LCP/LCP_28_4xy4Wx.md) | Easy | `未刷` | 36.1% | 71 | Primary |
| LCP 42 | [玩具套圈](../problems/cn_special/LCP/LCP_42_vFjcfV.md) | Hard | `未刷` | 30.4% | 18 | Secondary |
| LCP 52 | [二叉搜索树染色](../problems/cn_special/LCP/LCP_52_QO5KpG.md) | Medium | `未刷` | 31.9% | 35 | Secondary |
| LCR 006 | [两数之和 II - 输入有序数组](../problems/cn_special/LCR/LCR_006_kLl5u1.md) | Easy | `未刷` | 67.0% | 91 | Primary |
| LCR 008 | [长度最小的子数组](../problems/cn_special/LCR/LCR_008_2VG8Kg.md) | Medium | `未刷` | 51.5% | 173 | Secondary |
| LCR 058 | [我的日程安排表 I](../problems/cn_special/LCR/LCR_058_fi9suh.md) | Medium | `未刷` | 61.1% | 71 | Secondary |
| LCR 068 | [搜索插入位置](../problems/cn_special/LCR/LCR_068_N6YdxV.md) | Easy | `未刷` | 50.0% | 60 | Primary |
| LCR 069 | [山脉数组的峰顶索引](../problems/cn_special/LCR/LCR_069_B1IidL.md) | Easy | `未刷` | 71.4% | 122 | Primary |
| LCR 070 | [有序数组中的单一元素](../problems/cn_special/LCR/LCR_070_skFtm2.md) | Medium | `未刷` | 61.0% | 85 | Primary |
| LCR 072 | [x 的平方根](../problems/cn_special/LCR/LCR_072_jJ0w9p.md) | Easy | `未刷` | 43.0% | 73 | Primary |
| LCR 073 | [爱吃香蕉的狒狒](../problems/cn_special/LCR/LCR_073_nZZqjQ.md) | Medium | `未刷` | 53.4% | 83 | Primary |
| LCR 121 | [寻找目标值 - 二维数组](../problems/cn_special/LCR/LCR_121_er-wei-shu-zu-zhong-de-cha-zhao-lcof.md) | Medium | `未刷` | 39.5% | 1042 | Secondary |
| LCR 128 | [库存管理 I](../problems/cn_special/LCR/LCR_128_xuan-zhuan-shu-zu-de-zui-xiao-shu-zi-lcof.md) | Easy | `未刷` | 49.6% | 878 | Primary |
| LCR 163 | [找到第 k 位数字](../problems/cn_special/LCR/LCR_163_shu-zi-xu-lie-zhong-mou-yi-wei-de-shu-zi-lcof.md) | Medium | `未刷` | 43.1% | 372 | Primary |
| LCR 170 | [交易逆序对的总数](../problems/cn_special/LCR/LCR_170_shu-zu-zhong-de-ni-xu-dui-lcof.md) | Hard | `未刷` | 50.0% | 1169 | Secondary |
| LCR 172 | [统计目标成绩的出现次数](../problems/cn_special/LCR/LCR_172_zai-pai-xu-shu-zu-zhong-cha-zhao-shu-zi-lcof.md) | Easy | `未刷` | 52.7% | 464 | Primary |
| LCR 173 | [点名](../problems/cn_special/LCR/LCR_173_que-shi-de-shu-zi-lcof.md) | Easy | `未刷` | 44.7% | 450 | Secondary |
| LCR 179 | [查找总价格为目标值的两个商品](../problems/cn_special/LCR/LCR_179_he-wei-sde-liang-ge-shu-zi-lcof.md) | Easy | `未刷` | 67.8% | 304 | Primary |
| 面试题 08.03 | [魔术索引](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_08_03_magic-index-lcci.md) | Easy | `未刷` | 67.3% | 136 | Primary |
| 面试题 10.03 | [搜索旋转数组](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_10_03_search-rotate-array-lcci.md) | Medium | `未刷` | 37.8% | 142 | Primary |
| 面试题 10.05 | [稀疏数组搜索](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_10_05_sparse-array-search-lcci.md) | Easy | `未刷` | 57.7% | 91 | Primary |
| 面试题 10.09 | [排序矩阵查找](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_10_09_sorted-matrix-search-lcci.md) | Medium | `未刷` | 44.4% | 70 | Secondary |
| 面试题 10.10 | [数字流的秩](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_10_10_rank-from-stream-lcci.md) | Medium | `未刷` | 62.9% | 50 | Secondary |
| 面试题 16.06 | [最小差](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_16_06_smallest-difference-lcci.md) | Medium | `未刷` | 43.4% | 100 | Primary |
| 面试题 16.21 | [交换和](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_16_21_sum-swap-lcci.md) | Medium | `未刷` | 49.1% | 54 | Primary |
| 面试题 17.08 | [马戏团人塔](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_17_08_circus-tower-lcci.md) | Medium | `未刷` | 28.6% | 120 | Secondary |

### greedy_allocation_and_load_balancing

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 11 | [盛最多水的容器](../problems/algorithms/0001-0499/0011_container-with-most-water.md) | Medium | `已刷` | 62.0% | 6157 | Primary |
| 44 | [通配符匹配](../problems/algorithms/0001-0499/0044_wildcard-matching.md) | Hard | `已刷` | 35.0% | 1278 | Secondary |
| 45 | [跳跃游戏 II](../problems/algorithms/0001-0499/0045_jump-game-ii.md) | Medium | `已刷` | 46.2% | 3129 | Secondary |
| 55 | [跳跃游戏](../problems/algorithms/0001-0499/0055_jump-game.md) | Medium | `已刷` | 45.6% | 3343 | Secondary |
| 122 | [买卖股票的最佳时机 II](../problems/algorithms/0001-0499/0122_best-time-to-buy-and-sell-stock-ii.md) | Medium | `已刷` | 75.9% | 2920 | Secondary |
| 134 | [加油站](../problems/algorithms/0001-0499/0134_gas-station.md) | Medium | `已刷` | 47.5% | 2034 | Primary |
| 135 | [分发糖果](../problems/algorithms/0001-0499/0135_candy.md) | Hard | `已刷` | 48.8% | 1815 | Primary |
| 179 | [最大数](../problems/algorithms/0001-0499/0179_largest-number.md) | Medium | `已刷` | 42.3% | 1423 | Primary |
| 316 | [去除重复字母](../problems/algorithms/0001-0499/0316_remove-duplicate-letters.md) | Medium | `已刷` | 50.7% | 1208 | Secondary |
| 321 | [拼接最大数](../problems/algorithms/0001-0499/0321_create-maximum-number.md) | Hard | `已刷` | 43.4% | 635 | Secondary |
| 324 | [摆动排序 II](../problems/algorithms/0001-0499/0324_wiggle-sort-ii.md) | Medium | `未刷` | 41.7% | 637 | Primary |
| 330 | [按要求补齐数组](../problems/algorithms/0001-0499/0330_patching-array.md) | Hard | `已刷` | 53.7% | 393 | Secondary |
| 334 | [递增的三元子序列](../problems/algorithms/0001-0499/0334_increasing-triplet-subsequence.md) | Medium | `未刷` | 43.1% | 940 | Secondary |
| 376 | [摆动序列](../problems/algorithms/0001-0499/0376_wiggle-subsequence.md) | Medium | `已刷` | 46.1% | 1327 | Secondary |
| 397 | [整数替换](../problems/algorithms/0001-0499/0397_integer-replacement.md) | Medium | `未刷` | 42.4% | 340 | Secondary |
| 402 | [移掉 K 位数字](../problems/algorithms/0001-0499/0402_remove-k-digits.md) | Medium | `未刷` | 33.2% | 1188 | Secondary |
| 409 | [最长回文串](../problems/algorithms/0001-0499/0409_longest-palindrome.md) | Easy | `已刷` | 55.3% | 664 | Primary |
| 420 | [强密码检验器](../problems/algorithms/0001-0499/0420_strong-password-checker.md) | Hard | `未刷` | 38.5% | 229 | Primary |
| 435 | [无重叠区间](../problems/algorithms/0001-0499/0435_non-overlapping-intervals.md) | Medium | `未刷` | 53.7% | 1304 | Secondary |
| 452 | [用最少数量的箭引爆气球](../problems/algorithms/0001-0499/0452_minimum-number-of-arrows-to-burst-balloons.md) | Medium | `未刷` | 53.8% | 1198 | Primary |
| 455 | [分发饼干](../problems/algorithms/0001-0499/0455_assign-cookies.md) | Easy | `已刷` | 55.8% | 993 | Primary |
| 502 | [IPO](../problems/algorithms/0500-0999/0502_ipo.md) | Hard | `未刷` | 47.6% | 407 | Primary |
| 517 | [超级洗衣机](../problems/algorithms/0500-0999/0517_super-washing-machines.md) | Hard | `未刷` | 51.4% | 282 | Primary |
| 561 | [数组拆分](../problems/algorithms/0500-0999/0561_array-partition.md) | Easy | `未刷` | 78.6% | 397 | Primary |
| 581 | [最短无序连续子数组](../problems/algorithms/0500-0999/0581_shortest-unsorted-continuous-subarray.md) | Medium | `未刷` | 43.4% | 1262 | Secondary |
| 605 | [种花问题](../problems/algorithms/0500-0999/0605_can-place-flowers.md) | Easy | `未刷` | 32.3% | 815 | Primary |
| 621 | [任务调度器](../problems/algorithms/0500-0999/0621_task-scheduler.md) | Medium | `未刷` | 61.3% | 1380 | Secondary |
| 624 | [数组列表中的最大距离](../problems/algorithms/0500-0999/0624_maximum-distance-in-arrays.md) | Medium | `未刷` | 45.5% | 203 | Primary |
| 630 | [课程表 III](../problems/algorithms/0500-0999/0630_course-schedule-iii.md) | Hard | `未刷` | 49.2% | 658 | Secondary |
| 632 | [最小区间](../problems/algorithms/0500-0999/0632_smallest-range-covering-elements-from-k-lists.md) | Hard | `未刷` | 64.5% | 567 | Secondary |
| 646 | [最长数对链](../problems/algorithms/0500-0999/0646_maximum-length-of-pair-chain.md) | Medium | `未刷` | 64.6% | 505 | Secondary |
| 649 | [Dota2 参议院](../problems/algorithms/0500-0999/0649_dota2-senate.md) | Medium | `未刷` | 50.3% | 422 | Primary |
| 659 | [分割数组为连续子序列](../problems/algorithms/0500-0999/0659_split-array-into-consecutive-subsequences.md) | Medium | `未刷` | 55.8% | 504 | Primary |
| 670 | [最大交换](../problems/algorithms/0500-0999/0670_maximum-swap.md) | Medium | `未刷` | 49.3% | 549 | Primary |
| 678 | [有效的括号字符串](../problems/algorithms/0500-0999/0678_valid-parenthesis-string.md) | Medium | `未刷` | 41.4% | 716 | Secondary |
| 680 | [验证回文串 II](../problems/algorithms/0500-0999/0680_valid-palindrome-ii.md) | Easy | `未刷` | 41.7% | 739 | Primary |
| 714 | [买卖股票的最佳时机含手续费](../problems/algorithms/0500-0999/0714_best-time-to-buy-and-sell-stock-with-transaction-fee.md) | Medium | `未刷` | 77.7% | 1200 | Secondary |
| 738 | [单调递增的数字](../problems/algorithms/0500-0999/0738_monotone-increasing-digits.md) | Medium | `未刷` | 51.8% | 555 | Primary |
| 757 | [设置交集大小至少为2](../problems/algorithms/0500-0999/0757_set-intersection-size-at-least-two.md) | Hard | `未刷` | 57.2% | 227 | Primary |
| 763 | [划分字母区间](../problems/algorithms/0500-0999/0763_partition-labels.md) | Medium | `未刷` | 79.0% | 1459 | Secondary |
| 765 | [情侣牵手](../problems/algorithms/0500-0999/0765_couples-holding-hands.md) | Hard | `未刷` | 66.9% | 603 | Secondary |
| 767 | [重构字符串](../problems/algorithms/0500-0999/0767_reorganize-string.md) | Medium | `未刷` | 49.9% | 585 | Primary |
| 768 | [最多能完成排序的块 II](../problems/algorithms/0500-0999/0768_max-chunks-to-make-sorted-ii.md) | Hard | `未刷` | 57.6% | 343 | Secondary |
| 769 | [最多能完成排序的块](../problems/algorithms/0500-0999/0769_max-chunks-to-make-sorted.md) | Medium | `未刷` | 59.6% | 437 | Secondary |
| 781 | [森林中的兔子](../problems/algorithms/0500-0999/0781_rabbits-in-forest.md) | Medium | `未刷` | 57.9% | 334 | Primary |
| 807 | [保持城市天际线](../problems/algorithms/0500-0999/0807_max-increase-to-keep-city-skyline.md) | Medium | `未刷` | 88.6% | 324 | Secondary |
| 826 | [安排工作以达到最大收益](../problems/algorithms/0500-0999/0826_most-profit-assigning-work.md) | Medium | `未刷` | 51.9% | 193 | Primary |
| 846 | [一手顺子](../problems/algorithms/0500-0999/0846_hand-of-straights.md) | Medium | `未刷` | 57.5% | 275 | Primary |
| 857 | [雇佣 K 名工人的最低成本](../problems/algorithms/0500-0999/0857_minimum-cost-to-hire-k-workers.md) | Hard | `未刷` | 65.8% | 380 | Secondary |
| 860 | [柠檬水找零](../problems/algorithms/0500-0999/0860_lemonade-change.md) | Easy | `未刷` | 59.2% | 700 | Primary |
| 861 | [翻转矩阵后的得分](../problems/algorithms/0500-0999/0861_score-after-flipping-matrix.md) | Medium | `未刷` | 80.8% | 275 | Secondary |
| 870 | [优势洗牌](../problems/algorithms/0500-0999/0870_advantage-shuffle.md) | Medium | `未刷` | 52.3% | 477 | Primary |
| 871 | [最低加油次数](../problems/algorithms/0500-0999/0871_minimum-number-of-refueling-stops.md) | Hard | `未刷` | 47.2% | 516 | Secondary |
| 881 | [救生艇](../problems/algorithms/0500-0999/0881_boats-to-save-people.md) | Medium | `未刷` | 58.2% | 394 | Primary |
| 910 | [最小差值 II](../problems/algorithms/0500-0999/0910_smallest-range-ii.md) | Medium | `未刷` | 43.6% | 284 | Primary |
| 921 | [使括号有效的最少添加](../problems/algorithms/0500-0999/0921_minimum-add-to-make-parentheses-valid.md) | Medium | `未刷` | 73.6% | 297 | Secondary |
| 936 | [戳印序列](../problems/algorithms/0500-0999/0936_stamping-the-sequence.md) | Hard | `未刷` | 52.0% | 109 | Primary |
| 942 | [增减字符串匹配](../problems/algorithms/0500-0999/0942_di-string-match.md) | Easy | `未刷` | 77.8% | 499 | Primary |
| 945 | [使数组唯一的最小增量](../problems/algorithms/0500-0999/0945_minimum-increment-to-make-array-unique.md) | Medium | `未刷` | 49.5% | 287 | Primary |
| 948 | [令牌放置](../problems/algorithms/0500-0999/0948_bag-of-tokens.md) | Medium | `未刷` | 45.1% | 141 | Primary |
| 954 | [二倍数对数组](../problems/algorithms/0500-0999/0954_array-of-doubled-pairs.md) | Medium | `未刷` | 39.7% | 208 | Primary |
| 955 | [删列造序 II](../problems/algorithms/0500-0999/0955_delete-columns-to-make-sorted-ii.md) | Medium | `未刷` | 44.9% | 122 | Primary |
| 969 | [煎饼排序](../problems/algorithms/0500-0999/0969_pancake-sorting.md) | Medium | `未刷` | 68.2% | 351 | Secondary |
| 976 | [三角形的最大周长](../problems/algorithms/0500-0999/0976_largest-perimeter-triangle.md) | Easy | `未刷` | 59.1% | 342 | Primary |
| 984 | [不含 AAA 或 BBB 的字符串](../problems/algorithms/0500-0999/0984_string-without-aaa-or-bbb.md) | Medium | `未刷` | 46.4% | 113 | Primary |
| 991 | [坏了的计算器](../problems/algorithms/0500-0999/0991_broken-calculator.md) | Medium | `未刷` | 54.6% | 217 | Primary |
| 1005 | [K 次取反后最大化的数组和](../problems/algorithms/1000-1499/1005_maximize-sum-of-array-after-k-negations.md) | Easy | `未刷` | 52.2% | 529 | Primary |
| 1007 | [行相等的最少多米诺旋转](../problems/algorithms/1000-1499/1007_minimum-domino-rotations-for-equal-row.md) | Medium | `未刷` | 55.6% | 170 | Primary |
| 1013 | [将数组分成和相等的三个部分](../problems/algorithms/1000-1499/1013_partition-array-into-three-parts-with-equal-sum.md) | Easy | `未刷` | 38.7% | 222 | Primary |
| 1024 | [视频拼接](../problems/algorithms/1000-1499/1024_video-stitching.md) | Medium | `未刷` | 53.3% | 389 | Secondary |
| 1029 | [两地调度](../problems/algorithms/1000-1499/1029_two-city-scheduling.md) | Medium | `已刷` | 71.3% | 353 | Secondary |
| 1053 | [交换一次的先前排列](../problems/algorithms/1000-1499/1053_previous-permutation-with-one-swap.md) | Medium | `已刷` | 48.5% | 157 | Primary |
| 1054 | [距离相等的条形码](../problems/algorithms/1000-1499/1054_distant-barcodes.md) | Medium | `已刷` | 46.4% | 215 | Primary |
| 1081 | [不同字符的最小子序列](../problems/algorithms/1000-1499/1081_smallest-subsequence-of-distinct-characters.md) | Medium | `已刷` | 61.6% | 249 | Secondary |
| 1090 | [受标签影响的最大值](../problems/algorithms/1000-1499/1090_largest-values-from-labels.md) | Medium | `已刷` | 67.4% | 103 | Primary |
| 1130 | [叶值的最小代价生成树](../problems/algorithms/1000-1499/1130_minimum-cost-tree-from-leaf-values.md) | Medium | `已刷` | 71.6% | 436 | Secondary |
| 1144 | [递减元素使数组呈锯齿状](../problems/algorithms/1000-1499/1144_decrease-elements-to-make-array-zigzag.md) | Medium | `已刷` | 51.1% | 149 | Primary |
| 1147 | [段式回文](../problems/algorithms/1000-1499/1147_longest-chunked-palindrome-decomposition.md) | Hard | `已刷` | 58.5% | 165 | Secondary |
| 1217 | [玩筹码](../problems/algorithms/1000-1499/1217_minimum-cost-to-move-chips-to-the-same-position.md) | Easy | `已刷` | 75.1% | 238 | Primary |
| 1221 | [分割平衡字符串](../problems/algorithms/1000-1499/1221_split-a-string-in-balanced-strings.md) | Easy | `已刷` | 85.7% | 275 | Primary |
| 1247 | [交换字符使得字符串相同](../problems/algorithms/1000-1499/1247_minimum-swaps-to-make-strings-equal.md) | Medium | `已刷` | 69.0% | 185 | Primary |
| 1253 | [重构 2 行二进制矩阵](../problems/algorithms/1000-1499/1253_reconstruct-a-2-row-binary-matrix.md) | Medium | `已刷` | 49.1% | 90 | Secondary |
| 1262 | [可被三整除的最大和](../problems/algorithms/1000-1499/1262_greatest-sum-divisible-by-three.md) | Medium | `已刷` | 58.8% | 427 | Secondary |
| 1282 | [用户分组](../problems/algorithms/1000-1499/1282_group-the-people-given-the-group-size-they-belong-to.md) | Medium | `已刷` | 86.1% | 170 | Primary |
| 1296 | [划分数组为连续数字的集合](../problems/algorithms/1000-1499/1296_divide-array-in-sets-of-k-consecutive-numbers.md) | Medium | `已刷` | 50.9% | 114 | Primary |
| 1323 | [6 和 9 组成的最大数字](../problems/algorithms/1000-1499/1323_maximum-69-number.md) | Easy | `已刷` | 77.2% | 110 | Primary |
| 1326 | [灌溉花园的最少水龙头数目](../problems/algorithms/1000-1499/1326_minimum-number-of-taps-to-open-to-water-a-garden.md) | Hard | `已刷` | 54.8% | 305 | Secondary |
| 1328 | [破坏回文串](../problems/algorithms/1000-1499/1328_break-a-palindrome.md) | Medium | `已刷` | 49.3% | 106 | Primary |
| 1330 | [翻转子数组得到最大的数组值](../problems/algorithms/1000-1499/1330_reverse-subarray-to-maximize-array-value.md) | Hard | `已刷` | 57.1% | 182 | Primary |
| 1338 | [数组大小减半](../problems/algorithms/1000-1499/1338_reduce-array-size-to-the-half.md) | Medium | `已刷` | 70.5% | 88 | Primary |
| 1353 | [最多可以参加的会议数目](../problems/algorithms/1000-1499/1353_maximum-number-of-events-that-can-be-attended.md) | Medium | `已刷` | 35.3% | 362 | Secondary |
| 1363 | [形成三的最大倍数](../problems/algorithms/1000-1499/1363_largest-multiple-of-three.md) | Hard | `已刷` | 37.6% | 102 | Secondary |
| 1382 | [将二叉搜索树变平衡](../problems/algorithms/1000-1499/1382_balance-a-binary-search-tree.md) | Medium | `已刷` | 77.9% | 269 | Secondary |
| 1383 | [最大的团队表现值](../problems/algorithms/1000-1499/1383_maximum-performance-of-a-team.md) | Hard | `已刷` | 38.4% | 161 | Primary |
| 1386 | [安排电影院座位](../problems/algorithms/1000-1499/1386_cinema-seat-allocation.md) | Medium | `已刷` | 44.0% | 99 | Secondary |
| 1388 | [3n 块披萨](../problems/algorithms/1000-1499/1388_pizza-with-3n-slices.md) | Hard | `已刷` | 64.5% | 254 | Secondary |
| 1400 | [构造 K 个回文字符串](../problems/algorithms/1000-1499/1400_construct-k-palindrome-strings.md) | Medium | `已刷` | 62.2% | 65 | Primary |
| 1402 | [做菜顺序](../problems/algorithms/1000-1499/1402_reducing-dishes.md) | Hard | `已刷` | 79.2% | 224 | Secondary |
| 1403 | [非递增顺序的最小子序列](../problems/algorithms/1000-1499/1403_minimum-subsequence-in-non-increasing-order.md) | Easy | `已刷` | 74.0% | 131 | Primary |
| 1405 | [最长快乐字符串](../problems/algorithms/1000-1499/1405_longest-happy-string.md) | Medium | `已刷` | 63.5% | 246 | Primary |
| 1414 | [和为 K 的最少斐波那契数字数目](../problems/algorithms/1000-1499/1414_find-the-minimum-number-of-fibonacci-numbers-whose-sum-is-k.md) | Medium | `已刷` | 70.6% | 161 | Secondary |
| 1432 | [改变一个整数能得到的最大差值](../problems/algorithms/1000-1499/1432_max-difference-you-can-get-from-changing-an-integer.md) | Medium | `已刷` | 44.1% | 46 | Primary |
| 1433 | [检查一个字符串是否可以打破另一个字符串](../problems/algorithms/1000-1499/1433_check-if-a-string-can-break-another-string.md) | Medium | `已刷` | 67.6% | 39 | Primary |
| 1465 | [切割后面积最大的蛋糕](../problems/algorithms/1000-1499/1465_maximum-area-of-a-piece-of-cake-after-horizontal-and-vertical-cuts.md) | Medium | `已刷` | 43.1% | 120 | Primary |
| 1481 | [不同整数的最少数目](../problems/algorithms/1000-1499/1481_least-number-of-unique-integers-after-k-removals.md) | Medium | `已刷` | 50.0% | 139 | Primary |
| 1505 | [最多 K 次交换相邻数位后得到的最小整数](../problems/algorithms/1500-1999/1505_minimum-possible-integer-after-at-most-k-adjacent-swaps-on-digits.md) | Hard | `已刷` | 43.3% | 95 | Secondary |
| 1509 | [三次操作后最大值与最小值的最小差](../problems/algorithms/1500-1999/1509_minimum-difference-between-largest-and-smallest-value-in-three-moves.md) | Medium | `已刷` | 58.9% | 80 | Primary |
| 1520 | [最多的不重叠子字符串](../problems/algorithms/1500-1999/1520_maximum-number-of-non-overlapping-substrings.md) | Hard | `已刷` | 49.4% | 109 | Primary |
| 1526 | [形成目标数组的子数组最少增加次数](../problems/algorithms/1500-1999/1526_minimum-number-of-increments-on-subarrays-to-form-a-target-array.md) | Hard | `已刷` | 73.8% | 132 | Secondary |
| 1529 | [最少的后缀翻转次数](../problems/algorithms/1500-1999/1529_minimum-suffix-flips.md) | Medium | `已刷` | 72.5% | 71 | Primary |
| 1536 | [排布二进制网格的最少交换次数](../problems/algorithms/1500-1999/1536_minimum-swaps-to-arrange-a-binary-grid.md) | Medium | `已刷` | 57.5% | 100 | Secondary |
| 1537 | [最大得分](../problems/algorithms/1500-1999/1537_get-the-maximum-score.md) | Hard | `已刷` | 44.2% | 113 | Secondary |
| 1541 | [平衡括号字符串的最少插入次数](../problems/algorithms/1500-1999/1541_minimum-insertions-to-balance-a-parentheses-string.md) | Medium | `已刷` | 51.5% | 116 | Secondary |
| 1546 | [和为目标值且不重叠的非空子数组的最大数目](../problems/algorithms/1500-1999/1546_maximum-number-of-non-overlapping-subarrays-with-sum-equals-target.md) | Medium | `已刷` | 51.4% | 119 | Secondary |
| 1558 | [得到目标数组的最少函数调用次数](../problems/algorithms/1500-1999/1558_minimum-numbers-of-function-calls-to-make-target-array.md) | Medium | `已刷` | 63.0% | 61 | Secondary |
| 1561 | [你可以获得的最大硬币数目](../problems/algorithms/1500-1999/1561_maximum-number-of-coins-you-can-get.md) | Medium | `已刷` | 83.8% | 82 | Secondary |
| 1567 | [乘积为正数的最长子数组长度](../problems/algorithms/1500-1999/1567_maximum-length-of-subarray-with-positive-product.md) | Medium | `已刷` | 45.3% | 270 | Secondary |
| 1578 | [使绳子变成彩色的最短时间](../problems/algorithms/1500-1999/1578_minimum-time-to-make-rope-colorful.md) | Medium | `已刷` | 65.1% | 141 | Secondary |
| 1585 | [检查字符串是否可以通过排序子字符串得到另一个字符串](../problems/algorithms/1500-1999/1585_check-if-string-is-transformable-with-substring-sort-operations.md) | Hard | `已刷` | 46.4% | 75 | Primary |
| 1589 | [所有排列中的最大和](../problems/algorithms/1500-1999/1589_maximum-sum-obtained-of-any-permutation.md) | Medium | `已刷` | 38.0% | 81 | Secondary |
| 1605 | [给定行和列的和求可行矩阵](../problems/algorithms/1500-1999/1605_find-valid-matrix-given-row-and-column-sums.md) | Medium | `已刷` | 81.0% | 199 | Secondary |
| 1642 | [可以到达的最远建筑](../problems/algorithms/1500-1999/1642_furthest-building-you-can-reach.md) | Medium | `已刷` | 51.5% | 209 | Primary |
| 1647 | [字符频次唯一的最小删除次数](../problems/algorithms/1500-1999/1647_minimum-deletions-to-make-character-frequencies-unique.md) | Medium | `已刷` | 55.0% | 92 | Primary |
| 1663 | [具有给定数值的最小字符串](../problems/algorithms/1500-1999/1663_smallest-string-with-a-given-numeric-value.md) | Medium | `已刷` | 66.0% | 115 | Primary |
| 1665 | [完成所有任务的最少初始能量](../problems/algorithms/1500-1999/1665_minimum-initial-energy-to-finish-tasks.md) | Hard | `已刷` | 72.1% | 115 | Secondary |
| 1673 | [找出最具竞争力的子序列](../problems/algorithms/1500-1999/1673_find-the-most-competitive-subsequence.md) | Medium | `已刷` | 51.6% | 201 | Secondary |
| 1675 | [数组的最小偏移量](../problems/algorithms/1500-1999/1675_minimize-deviation-in-array.md) | Hard | `已刷` | 47.6% | 130 | Primary |
| 1689 | [十-二进制数的最少数目](../problems/algorithms/1500-1999/1689_partitioning-into-minimum-number-of-deci-binary-numbers.md) | Medium | `已刷` | 88.3% | 84 | Primary |
| 1702 | [修改后的最大二进制字符串](../problems/algorithms/1500-1999/1702_maximum-binary-string-after-change.md) | Medium | `已刷` | 52.4% | 95 | Primary |
| 1703 | [得到连续 K 个 1 的最少相邻交换次数](../problems/algorithms/1500-1999/1703_minimum-adjacent-swaps-for-k-consecutive-ones.md) | Hard | `已刷` | 55.5% | 178 | Secondary |
| 1705 | [吃苹果的最大数目](../problems/algorithms/1500-1999/1705_maximum-number-of-eaten-apples.md) | Medium | `已刷` | 48.4% | 263 | Primary |
| 1710 | [卡车上的最大单元数](../problems/algorithms/1500-1999/1710_maximum-units-on-a-truck.md) | Easy | `已刷` | 74.0% | 160 | Primary |
| 1717 | [删除子字符串的最大得分](../problems/algorithms/1500-1999/1717_maximum-score-from-removing-substrings.md) | Medium | `已刷` | 61.5% | 75 | Primary |
| 1727 | [重新排列后的最大子矩阵](../problems/algorithms/1500-1999/1727_largest-submatrix-with-rearrangements.md) | Medium | `已刷` | 70.0% | 142 | Secondary |
| 1733 | [需要教语言的最少人数](../problems/algorithms/1500-1999/1733_minimum-number-of-people-to-teach.md) | Medium | `已刷` | 61.0% | 63 | Primary |
| 1736 | [替换隐藏数字得到的最晚时间](../problems/algorithms/1500-1999/1736_latest-time-by-replacing-hidden-digits.md) | Easy | `已刷` | 44.8% | 80 | Primary |
| 1753 | [移除石子的最大得分](../problems/algorithms/1500-1999/1753_maximum-score-from-removing-stones.md) | Medium | `已刷` | 70.9% | 113 | Primary |
| 1754 | [构造字典序最大的合并字符串](../problems/algorithms/1500-1999/1754_largest-merge-of-two-strings.md) | Medium | `已刷` | 57.1% | 85 | Primary |
| 1764 | [通过连接另一个数组的子数组得到一个数组](../problems/algorithms/1500-1999/1764_form-array-by-concatenating-subarrays-of-another-array.md) | Medium | `已刷` | 56.2% | 63 | Secondary |
| 1775 | [通过最少操作次数使数组的和相等](../problems/algorithms/1500-1999/1775_equal-sum-arrays-with-minimum-number-of-operations.md) | Medium | `已刷` | 56.6% | 212 | Primary |
| 1785 | [构成特定和需要添加的最少元素](../problems/algorithms/1500-1999/1785_minimum-elements-to-add-to-form-a-given-sum.md) | Medium | `已刷` | 44.0% | 59 | Primary |
| 1792 | [最大平均通过率](../problems/algorithms/1500-1999/1792_maximum-average-pass-ratio.md) | Medium | `已刷` | 61.7% | 203 | Secondary |
| 1798 | [你能构造出连续值的最大数目](../problems/algorithms/1500-1999/1798_maximum-number-of-consecutive-values-you-can-make.md) | Medium | `已刷` | 71.4% | 234 | Primary |
| 1824 | [最少侧跳次数](../problems/algorithms/1500-1999/1824_minimum-sideway-jumps.md) | Medium | `已刷` | 68.0% | 150 | Secondary |
| 1827 | [最少操作使数组递增](../problems/algorithms/1500-1999/1827_minimum-operations-to-make-the-array-increasing.md) | Easy | `已刷` | 81.4% | 83 | Primary |
| 1833 | [雪糕的最大数量](../problems/algorithms/1500-1999/1833_maximum-ice-cream-bars.md) | Medium | `已刷` | 70.4% | 140 | Primary |
| 1846 | [减小和重新排列数组后的最大元素](../problems/algorithms/1500-1999/1846_maximum-element-after-decreasing-and-rearranging.md) | Medium | `已刷` | 64.4% | 112 | Primary |
| 1850 | [邻位交换的最小次数](../problems/algorithms/1500-1999/1850_minimum-adjacent-swaps-to-reach-the-kth-smallest-number.md) | Medium | `已刷` | 65.5% | 72 | Primary |
| 1864 | [构成交替字符串需要的最小交换次数](../problems/algorithms/1500-1999/1864_minimum-number-of-swaps-to-make-the-binary-string-alternating.md) | Medium | `已刷` | 43.2% | 46 | Primary |
| 1877 | [数组中最大数对和的最小值](../problems/algorithms/1500-1999/1877_minimize-maximum-pair-sum-in-array.md) | Medium | `已刷` | 81.5% | 146 | Primary |
| 1881 | [插入后的最大值](../problems/algorithms/1500-1999/1881_maximum-value-after-insertion.md) | Medium | `已刷` | 40.2% | 30 | Secondary |
| 1882 | [使用服务器处理任务](../problems/algorithms/1500-1999/1882_process-tasks-using-servers.md) | Medium | `已刷` | 41.4% | 111 | Secondary |
| 1899 | [合并若干三元组以形成目标三元组](../problems/algorithms/1500-1999/1899_merge-triplets-to-form-target-triplet.md) | Medium | `已刷` | 67.6% | 31 | Primary |
| 1903 | [字符串中的最大奇数](../problems/algorithms/1500-1999/1903_largest-odd-number-in-string.md) | Easy | `已刷` | 63.4% | 44 | Primary |
| 1921 | [消灭怪物的最大数量](../problems/algorithms/1500-1999/1921_eliminate-maximum-number-of-monsters.md) | Medium | `已刷` | 49.7% | 123 | Primary |
| 1927 | [求和游戏](../problems/algorithms/1500-1999/1927_sum-game.md) | Medium | `已刷` | 57.1% | 48 | Secondary |
| 1936 | [新增的最少台阶数](../problems/algorithms/1500-1999/1936_add-minimum-number-of-rungs.md) | Medium | `已刷` | 48.0% | 22 | Primary |
| 1946 | [子字符串突变后可能得到的最大整数](../problems/algorithms/1500-1999/1946_largest-number-after-mutating-substring.md) | Medium | `已刷` | 35.2% | 18 | Primary |
| 1953 | [你可以工作的最大周数](../problems/algorithms/1500-1999/1953_maximum-number-of-weeks-for-which-you-can-work.md) | Medium | `已刷` | 51.0% | 123 | Primary |
| 1962 | [移除石子使总数最小](../problems/algorithms/1500-1999/1962_remove-stones-to-minimize-the-total.md) | Medium | `已刷` | 62.6% | 66 | Primary |
| 1963 | [使字符串平衡的最小交换次数](../problems/algorithms/1500-1999/1963_minimum-number-of-swaps-to-make-the-string-balanced.md) | Medium | `已刷` | 75.2% | 113 | Secondary |
| 1968 | [构造元素不等于两相邻元素平均值的数组](../problems/algorithms/1500-1999/1968_array-with-elements-not-equal-to-average-of-neighbors.md) | Medium | `已刷` | 43.5% | 30 | Primary |
| 1969 | [数组元素的最小非零乘积](../problems/algorithms/1500-1999/1969_minimum-non-zero-product-of-the-array-elements.md) | Medium | `已刷` | 43.1% | 91 | Primary |
| 1974 | [使用特殊打字机键入单词的最少时间](../problems/algorithms/1500-1999/1974_minimum-time-to-type-word-using-special-typewriter.md) | Easy | `已刷` | 73.4% | 23 | Primary |
| 1975 | [最大方阵和](../problems/algorithms/1500-1999/1975_maximum-matrix-sum.md) | Medium | `已刷` | 53.4% | 68 | Secondary |
| 1996 | [游戏中弱角色的数量](../problems/algorithms/1500-1999/1996_the-number-of-weak-characters-in-the-game.md) | Medium | `已刷` | 42.3% | 213 | Secondary |
| 2007 | [从双倍数组中还原原数组](../problems/algorithms/2000-2499/2007_find-original-array-from-doubled-array.md) | Medium | `已刷` | 42.6% | 81 | Primary |
| 2027 | [转换字符串的最少操作次数](../problems/algorithms/2000-2499/2027_minimum-moves-to-convert-string.md) | Easy | `已刷` | 66.9% | 73 | Primary |
| 2030 | [含特定字母的最小子序列](../problems/algorithms/2000-2499/2030_smallest-k-length-subsequence-with-occurrences-of-a-letter.md) | Hard | `已刷` | 38.9% | 45 | Secondary |
| 2037 | [使每位学生都有座位的最少移动次数](../problems/algorithms/2000-2499/2037_minimum-number-of-moves-to-seat-everyone.md) | Easy | `已刷` | 85.3% | 77 | Primary |
| 2038 | [如果相邻两个颜色均相同则删除当前颜色](../problems/algorithms/2000-2499/2038_remove-colored-pieces-if-both-neighbors-are-the-same-color.md) | Medium | `已刷` | 63.9% | 99 | Secondary |
| 2071 | [你可以安排的最多任务数目](../problems/algorithms/2000-2499/2071_maximum-number-of-tasks-you-can-assign.md) | Hard | `已刷` | 43.3% | 176 | Primary |
| 2078 | [两栋颜色不同且距离最远的房子](../problems/algorithms/2000-2499/2078_two-furthest-houses-with-different-colors.md) | Easy | `已刷` | 73.9% | 63 | Primary |
| 2086 | [喂食仓鼠的最小食物桶数](../problems/algorithms/2000-2499/2086_minimum-number-of-food-buckets-to-feed-the-hamsters.md) | Medium | `已刷` | 55.0% | 63 | Secondary |
| 2087 | [网格图中机器人回家的最小代价](../problems/algorithms/2000-2499/2087_minimum-cost-homecoming-of-a-robot-in-a-grid.md) | Medium | `已刷` | 59.3% | 38 | Primary |
| 2091 | [从数组中移除最大值和最小值](../problems/algorithms/2000-2499/2091_removing-minimum-and-maximum-from-array.md) | Medium | `已刷` | 63.9% | 35 | Primary |
| 2116 | [判断一个括号字符串是否有效](../problems/algorithms/2000-2499/2116_check-if-a-parentheses-string-can-be-valid.md) | Medium | `已刷` | 45.6% | 104 | Secondary |
| 2126 | [摧毁小行星](../problems/algorithms/2000-2499/2126_destroying-asteroids.md) | Medium | `已刷` | 56.7% | 52 | Primary |
| 2131 | [连接两字母单词得到的最长回文串](../problems/algorithms/2000-2499/2131_longest-palindrome-by-concatenating-two-letter-words.md) | Medium | `已刷` | 51.4% | 87 | Primary |
| 2132 | [用邮票贴满网格图](../problems/algorithms/2000-2499/2132_stamping-the-grid.md) | Hard | `已刷` | 52.1% | 178 | Secondary |
| 2136 | [全部开花的最早一天](../problems/algorithms/2000-2499/2136_earliest-possible-day-of-full-bloom.md) | Hard | `已刷` | 71.5% | 137 | Primary |
| 2139 | [得到目标值的最少行动次数](../problems/algorithms/2000-2499/2139_minimum-moves-to-reach-target-score.md) | Medium | `已刷` | 54.1% | 38 | Primary |
| 2141 | [同时运行 N 台电脑的最长时间](../problems/algorithms/2000-2499/2141_maximum-running-time-of-n-computers.md) | Hard | `已刷` | 51.2% | 152 | Primary |
| 2144 | [打折购买糖果的最小开销](../problems/algorithms/2000-2499/2144_minimum-cost-of-buying-candies-with-discount.md) | Easy | `已刷` | 71.7% | 53 | Primary |
| 2160 | [拆分数位后四位数字的最小和](../problems/algorithms/2000-2499/2160_minimum-sum-of-four-digit-number-after-splitting-digits.md) | Easy | `已刷` | 81.0% | 44 | Primary |
| 2170 | [使数组变成交替数组的最少操作数](../problems/algorithms/2000-2499/2170_minimum-operations-to-make-the-array-alternating.md) | Medium | `已刷` | 33.1% | 62 | Primary |
| 2171 | [拿出最少数目的魔法豆](../problems/algorithms/2000-2499/2171_removing-minimum-number-of-magic-beans.md) | Medium | `已刷` | 49.2% | 134 | Secondary |
| 2178 | [拆分成最多数目的正偶数之和](../problems/algorithms/2000-2499/2178_maximum-split-of-positive-even-integers.md) | Medium | `已刷` | 64.8% | 116 | Primary |
| 2182 | [构造限制重复的字符串](../problems/algorithms/2000-2499/2182_construct-string-with-repeat-limit.md) | Medium | `已刷` | 60.7% | 93 | Primary |
| 2193 | [得到回文串的最少操作次数](../problems/algorithms/2000-2499/2193_minimum-number-of-moves-to-make-palindrome.md) | Hard | `已刷` | 52.4% | 70 | Secondary |
| 2195 | [向数组中追加 K 个整数](../problems/algorithms/2000-2499/2195_append-k-integers-with-minimal-sum.md) | Medium | `已刷` | 26.1% | 60 | Primary |
| 2202 | [K 次操作后最大化顶端元素](../problems/algorithms/2000-2499/2202_maximize-the-topmost-element-after-k-moves.md) | Medium | `已刷` | 23.5% | 39 | Primary |
| 2207 | [字符串中最多数目的子序列](../problems/algorithms/2000-2499/2207_maximize-number-of-subsequences-in-a-string.md) | Medium | `已刷` | 41.2% | 65 | Secondary |
| 2208 | [将数组和减半的最少操作次数](../problems/algorithms/2000-2499/2208_minimum-operations-to-halve-array-sum.md) | Medium | `已刷` | 47.8% | 104 | Primary |
| 2216 | [美化数组的最少删除数](../problems/algorithms/2000-2499/2216_minimum-deletions-to-make-array-beautiful.md) | Medium | `已刷` | 63.4% | 126 | Primary |
| 2224 | [转化时间需要的最少操作数](../problems/algorithms/2000-2499/2224_minimum-number-of-operations-to-convert-time.md) | Easy | `已刷` | 70.2% | 18 | Primary |
| 2233 | [K 次增加后的最大乘积](../problems/algorithms/2000-2499/2233_maximum-product-after-k-increments.md) | Medium | `已刷` | 40.5% | 45 | Primary |
| 2241 | [设计一个 ATM 机器](../problems/algorithms/2000-2499/2241_design-an-atm-machine.md) | Medium | `已刷` | 52.1% | 45 | Primary |
| 2244 | [完成所有任务需要的最少轮数](../problems/algorithms/2000-2499/2244_minimum-rounds-to-complete-all-tasks.md) | Medium | `已刷` | 65.6% | 60 | Secondary |
| 2259 | [移除指定数字得到的最大结果](../problems/algorithms/2000-2499/2259_remove-digit-from-number-to-maximize-result.md) | Easy | `已刷` | 52.5% | 41 | Primary |
| 2279 | [装满石头的背包的最大数量](../problems/algorithms/2000-2499/2279_maximum-bags-with-full-capacity-of-rocks.md) | Medium | `已刷` | 63.6% | 66 | Primary |
| 2285 | [道路的最大总重要性](../problems/algorithms/2000-2499/2285_maximum-total-importance-of-roads.md) | Medium | `已刷` | 59.6% | 30 | Secondary |
| 2294 | [划分数组使最大差为 K](../problems/algorithms/2000-2499/2294_partition-array-such-that-maximum-difference-is-k.md) | Medium | `已刷` | 76.7% | 43 | Primary |
| 2305 | [公平分发饼干](../problems/algorithms/2000-2499/2305_fair-distribution-of-cookies.md) | Medium | `已刷` | 74.3% | 121 | Secondary |
| 2310 | [个位数字为 K 的整数之和](../problems/algorithms/2000-2499/2310_sum-of-numbers-with-units-digit-k.md) | Medium | `已刷` | 29.8% | 41 | Secondary |
| 2311 | [小于等于 K 的最长二进制子序列](../problems/algorithms/2000-2499/2311_longest-binary-subsequence-less-than-or-equal-to-k.md) | Medium | `已刷` | 47.1% | 67 | Secondary |
| 2335 | [装满杯子需要的最短总时长](../problems/algorithms/2000-2499/2335_minimum-amount-of-time-to-fill-cups.md) | Easy | `已刷` | 65.0% | 134 | Primary |
| 2350 | [不可能得到的最短骰子序列](../problems/algorithms/2000-2499/2350_shortest-impossible-sequence-of-rolls.md) | Hard | `已刷` | 66.8% | 66 | Primary |
| 2357 | [使数组中所有元素都等于零](../problems/algorithms/2000-2499/2357_make-array-zero-by-subtracting-equal-amounts.md) | Easy | `已刷` | 75.2% | 122 | Primary |
| 2366 | [将数组排序的最少替换次数](../problems/algorithms/2000-2499/2366_minimum-replacements-to-sort-the-array.md) | Hard | `已刷` | 46.8% | 54 | Primary |
| 2375 | [根据模式串构造最小数字](../problems/algorithms/2000-2499/2375_construct-smallest-number-from-di-string.md) | Medium | `已刷` | 71.6% | 57 | Primary |
| 2383 | [赢得比赛需要的最少训练时长](../problems/algorithms/2000-2499/2383_minimum-hours-of-training-to-win-a-competition.md) | Easy | `未刷` | 47.1% | 92 | Primary |
| 2384 | [最大回文数字](../problems/algorithms/2000-2499/2384_largest-palindromic-number.md) | Medium | `未刷` | 33.9% | 41 | Primary |
| 2405 | [子字符串的最优划分](../problems/algorithms/2000-2499/2405_optimal-partition-of-string.md) | Medium | `已刷` | 75.6% | 42 | Primary |
| 2406 | [将区间分为最少组数](../problems/algorithms/2000-2499/2406_divide-intervals-into-minimum-number-of-groups.md) | Medium | `已刷` | 54.1% | 109 | Secondary |
| 2410 | [运动员和训练师的最大匹配数](../problems/algorithms/2000-2499/2410_maximum-matching-of-players-with-trainers.md) | Medium | `已刷` | 73.8% | 47 | Primary |
| 2412 | [完成所有交易的初始最少钱数](../problems/algorithms/2000-2499/2412_minimum-money-required-before-transactions.md) | Hard | `已刷` | 61.0% | 90 | Primary |
| 2429 | [最小异或](../problems/algorithms/2000-2499/2429_minimize-xor.md) | Medium | `已刷` | 49.9% | 42 | Secondary |
| 2434 | [使用机器人打印字典序最小的字符串](../problems/algorithms/2000-2499/2434_using-a-robot-to-print-the-lexicographically-smallest-string.md) | Medium | `已刷` | 55.7% | 106 | Primary |
| 2449 | [使数组相似的最少操作次数](../problems/algorithms/2000-2499/2449_minimum-number-of-operations-to-make-arrays-similar.md) | Hard | `已刷` | 65.2% | 42 | Primary |
| 2457 | [美丽整数的最小增量](../problems/algorithms/2000-2499/2457_minimum-addition-to-make-integer-beautiful.md) | Medium | `已刷` | 40.6% | 34 | Primary |
| 2472 | [不重叠回文子字符串的最大数目](../problems/algorithms/2000-2499/2472_maximum-number-of-non-overlapping-palindrome-substrings.md) | Hard | `已刷` | 54.7% | 68 | Secondary |
| 2486 | [追加字符以获得子序列](../problems/algorithms/2000-2499/2486_append-characters-to-string-to-make-subsequence.md) | Medium | `已刷` | 70.6% | 34 | Primary |
| 2497 | [图中最大星和](../problems/algorithms/2000-2499/2497_maximum-star-sum-of-a-graph.md) | Medium | `已刷` | 40.6% | 15 | Secondary |
| 2499 | [让数组不相等的最小总代价](../problems/algorithms/2000-2499/2499_minimum-total-cost-to-make-arrays-unequal.md) | Hard | `已刷` | 43.7% | 31 | Primary |
| 2522 | [将字符串分割成值不超过 K 的子字符串](../problems/algorithms/2500-2999/2522_partition-string-into-substrings-with-values-at-most-k.md) | Medium | `已刷` | 51.6% | 19 | Secondary |
| 2528 | [最大化城市的最小电量](../problems/algorithms/2500-2999/2528_maximize-the-minimum-powered-city.md) | Hard | `已刷` | 51.4% | 98 | Primary |
| 2530 | [执行 K 次操作后的最大分数](../problems/algorithms/2500-2999/2530_maximal-score-after-applying-k-operations.md) | Medium | `已刷` | 55.8% | 102 | Primary |
| 2541 | [使数组中所有元素相等的最小操作数 II](../problems/algorithms/2500-2999/2541_minimum-operations-to-make-array-equal-ii.md) | Medium | `已刷` | 33.7% | 12 | Primary |
| 2542 | [最大子序列的分数](../problems/algorithms/2500-2999/2542_maximum-subsequence-score.md) | Medium | `已刷` | 54.3% | 133 | Primary |
| 2551 | [将珠子放入背包中](../problems/algorithms/2500-2999/2551_put-marbles-in-bags.md) | Hard | `已刷` | 55.6% | 87 | Primary |
| 2561 | [重排水果](../problems/algorithms/2500-2999/2561_rearranging-fruits.md) | Hard | `已刷` | 48.6% | 67 | Primary |
| 2566 | [替换一个数字后的最大差值](../problems/algorithms/2500-2999/2566_maximum-difference-by-remapping-a-digit.md) | Easy | `已刷` | 68.9% | 42 | Primary |
| 2567 | [修改两个元素的最小分数](../problems/algorithms/2500-2999/2567_minimum-score-by-changing-two-elements.md) | Medium | `已刷` | 62.2% | 51 | Primary |
| 2571 | [将整数减少到零需要的最少操作数](../problems/algorithms/2500-2999/2571_minimum-operations-to-reduce-an-integer-to-0.md) | Medium | `已刷` | 59.5% | 62 | Secondary |
| 2578 | [最小和分割](../problems/algorithms/2500-2999/2578_split-with-minimum-sum.md) | Easy | `未刷` | 80.8% | 96 | Primary |
| 2587 | [重排数组以得到最大前缀分数](../problems/algorithms/2500-2999/2587_rearrange-array-to-maximize-prefix-score.md) | Medium | `未刷` | 45.0% | 24 | Secondary |
| 2591 | [将钱分给最多的儿童](../problems/algorithms/2500-2999/2591_distribute-money-to-maximum-children.md) | Easy | `未刷` | 26.8% | 132 | Primary |
| 2592 | [最大化数组的伟大值](../problems/algorithms/2500-2999/2592_maximize-greatness-of-an-array.md) | Medium | `未刷` | 63.4% | 35 | Primary |
| 2598 | [执行操作后的最大 MEX](../problems/algorithms/2500-2999/2598_smallest-missing-non-negative-integer-after-operations.md) | Medium | `未刷` | 49.5% | 49 | Primary |
| 2600 | [K 件物品的最大和](../problems/algorithms/2500-2999/2600_k-items-with-the-maximum-sum.md) | Easy | `已刷` | 67.8% | 47 | Primary |
| 2607 | [使子数组元素和相等](../problems/algorithms/2500-2999/2607_make-k-subarray-sums-equal.md) | Medium | `已刷` | 43.4% | 43 | Secondary |
| 2611 | [老鼠和奶酪](../problems/algorithms/2500-2999/2611_mice-and-cheese.md) | Medium | `已刷` | 58.7% | 119 | Primary |
| 2645 | [构造有效字符串的最少插入数](../problems/algorithms/2500-2999/2645_minimum-additions-to-make-valid-string.md) | Medium | `已刷` | 67.2% | 91 | Secondary |
| 2656 | [K 个元素的最大和](../problems/algorithms/2500-2999/2656_maximum-sum-with-exactly-k-elements.md) | Easy | `已刷` | 85.1% | 57 | Primary |
| 2663 | [字典序最小的美丽字符串](../problems/algorithms/2500-2999/2663_lexicographically-smallest-beautiful-string.md) | Hard | `已刷` | 60.8% | 47 | Primary |
| 2673 | [使二叉树所有路径值相等的最小代价](../problems/algorithms/2500-2999/2673_make-costs-of-paths-equal-in-a-binary-tree.md) | Medium | `已刷` | 71.1% | 96 | Secondary |
| 2680 | [最大或值](../problems/algorithms/2500-2999/2680_maximum-or.md) | Medium | `已刷` | 58.2% | 87 | Secondary |
| 2697 | [字典序最小回文串](../problems/algorithms/2500-2999/2697_lexicographically-smallest-palindrome.md) | Easy | `已刷` | 86.5% | 74 | Primary |
| 2706 | [购买两块巧克力](../problems/algorithms/2500-2999/2706_buy-two-chocolates.md) | Easy | `已刷` | 75.7% | 57 | Primary |
| 2708 | [一个小组的最大实力值](../problems/algorithms/2500-2999/2708_maximum-strength-of-a-group.md) | Medium | `已刷` | 33.6% | 82 | Secondary |
| 2712 | [使所有字符相等的最小成本](../problems/algorithms/2500-2999/2712_minimum-cost-to-make-all-characters-equal.md) | Medium | `已刷` | 68.7% | 106 | Secondary |
| 2734 | [执行子串操作后的字典序最小字符串](../problems/algorithms/2500-2999/2734_lexicographically-smallest-string-after-substring-operation.md) | Medium | `已刷` | 56.1% | 45 | Primary |
| 2745 | [构造最长的新字符串](../problems/algorithms/2500-2999/2745_construct-the-longest-new-string.md) | Medium | `已刷` | 60.8% | 39 | Secondary |
| 2789 | [合并后数组中的最大元素](../problems/algorithms/2500-2999/2789_largest-element-in-an-array-after-merge-operations.md) | Medium | `新题2023+` | 57.7% | 96 | Primary |
| 2800 | [包含三个字符串的最短字符串](../problems/algorithms/2500-2999/2800_shortest-string-that-contains-three-strings.md) | Medium | `新题2023+` | 37.3% | 25 | Primary |
| 2811 | [判断是否能拆分数组](../problems/algorithms/2500-2999/2811_check-if-it-is-possible-to-split-array.md) | Medium | `已刷` | 34.5% | 41 | Secondary |
| 2813 | [子序列最大优雅度](../problems/algorithms/2500-2999/2813_maximum-elegance-of-a-k-length-subsequence.md) | Hard | `已刷` | 53.2% | 75 | Primary |
| 2818 | [操作使得分最大](../problems/algorithms/2500-2999/2818_apply-operations-to-maximize-score.md) | Hard | `新题2023+` | 46.3% | 51 | Secondary |
| 2829 | [k-avoiding 数组的最小总和](../problems/algorithms/2500-2999/2829_determine-the-minimum-sum-of-a-k-avoiding-array.md) | Medium | `新题2023+` | 67.9% | 52 | Primary |
| 2834 | [找出美丽数组的最小和](../problems/algorithms/2500-2999/2834_find-the-minimum-possible-sum-of-a-beautiful-array.md) | Medium | `新题2023+` | 35.6% | 62 | Primary |
| 2835 | [使子序列的和等于目标的最少操作次数](../problems/algorithms/2500-2999/2835_minimum-operations-to-form-subsequence-with-target-sum.md) | Hard | `新题2023+` | 37.6% | 56 | Secondary |
| 2842 | [统计一个字符串的 k 子序列美丽值最大的数目](../problems/algorithms/2500-2999/2842_count-k-subsequences-of-a-string-with-maximum-beauty.md) | Hard | `新题2023+` | 32.8% | 12 | Secondary |
| 2844 | [生成特殊数字的最少操作](../problems/algorithms/2500-2999/2844_minimum-operations-to-make-a-special-number.md) | Medium | `新题2023+` | 52.5% | 62 | Primary |
| 2864 | [最大二进制奇数](../problems/algorithms/2500-2999/2864_maximum-odd-binary-number.md) | Easy | `新题2023+` | 84.0% | 32 | Primary |
| 2870 | [使数组为空的最少操作次数](../problems/algorithms/2500-2999/2870_minimum-number-of-operations-to-make-array-empty.md) | Medium | `新题2023+` | 66.8% | 20 | Primary |
| 2871 | [将数组分割成最多数目的子数组](../problems/algorithms/2500-2999/2871_split-array-into-maximum-number-of-subarrays.md) | Medium | `新题2023+` | 55.6% | 23 | Secondary |
| 2895 | [最小处理时间](../problems/algorithms/2500-2999/2895_minimum-processing-time.md) | Medium | `新题2023+` | 77.3% | 18 | Primary |
| 2897 | [对数组执行操作使平方和最大](../problems/algorithms/2500-2999/2897_apply-operations-on-array-to-maximize-sum-of-squares.md) | Hard | `新题2023+` | 67.9% | 33 | Secondary |
| 2900 | [最长相邻不相等子序列 I](../problems/algorithms/2500-2999/2900_longest-unequal-adjacent-groups-subsequence-i.md) | Easy | `新题2023+` | 69.8% | 34 | Secondary |
| 2910 | [合法分组的最少组数](../problems/algorithms/2500-2999/2910_minimum-number-of-groups-to-create-a-valid-assignment.md) | Medium | `新题2023+` | 31.2% | 35 | Primary |
| 2918 | [数组的最小相等和](../problems/algorithms/2500-2999/2918_minimum-equal-sum-of-two-arrays-after-replacing-zeros.md) | Medium | `新题2023+` | 48.7% | 47 | Primary |
| 2931 | [购买物品的最大开销](../problems/algorithms/2500-2999/2931_maximum-spending-after-buying-items.md) | Hard | `新题2023+` | 71.8% | 37 | Secondary |
| 2938 | [区分黑球与白球](../problems/algorithms/2500-2999/2938_separate-black-and-white-balls.md) | Medium | `新题2023+` | 65.2% | 56 | Primary |
| 2939 | [最大异或乘积](../problems/algorithms/2500-2999/2939_maximum-xor-product.md) | Medium | `新题2023+` | 33.9% | 21 | Secondary |
| 2952 | [需要添加的硬币的最小数量](../problems/algorithms/2500-2999/2952_minimum-number-of-coins-to-be-added.md) | Medium | `新题2023+` | 64.7% | 109 | Primary |
| 2957 | [消除相邻近似相等字符](../problems/algorithms/2500-2999/2957_remove-adjacent-almost-equal-characters.md) | Medium | `新题2023+` | 62.1% | 20 | Secondary |
| 2966 | [划分数组并满足最大差限制](../problems/algorithms/2500-2999/2966_divide-array-into-arrays-with-max-difference.md) | Medium | `新题2023+` | 81.4% | 20 | Secondary |
| 2971 | [找到最大周长的多边形](../problems/algorithms/2500-2999/2971_find-polygon-with-the-largest-perimeter.md) | Medium | `新题2023+` | 69.8% | 25 | Secondary |
| 3002 | [移除后集合的最多元素数](../problems/algorithms/3000-3499/3002_maximum-size-of-a-set-after-removals.md) | Medium | `新题2023+` | 44.0% | 18 | Primary |
| 3012 | [通过操作使数组长度最小](../problems/algorithms/3000-3499/3012_minimize-length-of-array-using-operations.md) | Medium | `新题2023+` | 33.7% | 20 | Secondary |
| 3014 | [输入单词需要的最少按键次数 I](../problems/algorithms/3000-3499/3014_minimum-number-of-pushes-to-type-word-i.md) | Easy | `新题2023+` | 69.3% | 19 | Primary |
| 3016 | [输入单词需要的最少按键次数 II](../problems/algorithms/3000-3499/3016_minimum-number-of-pushes-to-type-word-ii.md) | Medium | `新题2023+` | 78.6% | 20 | Primary |
| 3022 | [给定操作次数内使剩余元素的或值最小](../problems/algorithms/3000-3499/3022_minimize-or-of-remaining-elements-using-operations.md) | Hard | `新题2023+` | 41.0% | 26 | Secondary |
| 3035 | [回文字符串的最大数量](../problems/algorithms/3000-3499/3035_maximum-palindromes-after-operations.md) | Medium | `新题2023+` | 48.1% | 22 | Primary |
| 3074 | [重新分装苹果](../problems/algorithms/3000-3499/3074_apple-redistribution-into-boxes.md) | Easy | `新题2023+` | 76.2% | 45 | Primary |
| 3075 | [幸福值最大化的选择方案](../problems/algorithms/3000-3499/3075_maximize-happiness-of-selected-children.md) | Medium | `新题2023+` | 56.6% | 31 | Primary |
| 3081 | [替换字符串中的问号使分数最小](../problems/algorithms/3000-3499/3081_replace-question-marks-in-string-to-minimize-its-value.md) | Medium | `新题2023+` | 38.2% | 21 | Primary |
| 3085 | [成为 K 特殊字符串需要删除的最少字符数](../problems/algorithms/3000-3499/3085_minimum-deletions-to-make-string-k-special.md) | Medium | `新题2023+` | 57.6% | 43 | Primary |
| 3086 | [拾起 K 个 1 需要的最少行动次数](../problems/algorithms/3000-3499/3086_minimum-moves-to-pick-k-ones.md) | Hard | `新题2023+` | 42.7% | 40 | Secondary |
| 3091 | [执行操作使数据元素之和大于等于 K](../problems/algorithms/3000-3499/3091_apply-operations-to-make-sum-of-array-greater-than-or-equal-to-k.md) | Medium | `新题2023+` | 51.3% | 11 | Primary |
| 3106 | [满足距离约束且字典序最小的字符串](../problems/algorithms/3000-3499/3106_lexicographically-smallest-string-after-operations-with-constraint.md) | Medium | `新题2023+` | 75.4% | 36 | Primary |
| 3107 | [使数组中位数等于 K 的最少操作数](../problems/algorithms/3000-3499/3107_minimum-operations-to-make-median-of-array-equal-to-k.md) | Medium | `新题2023+` | 51.2% | 14 | Primary |
| 3111 | [覆盖所有点的最少矩形数目](../problems/algorithms/3000-3499/3111_minimum-rectangles-to-cover-points.md) | Medium | `新题2023+` | 78.1% | 28 | Primary |
| 3139 | [使数组中所有元素相等的最小开销](../problems/algorithms/3000-3499/3139_minimum-cost-to-equalize-array.md) | Hard | `新题2023+` | 22.9% | 11 | Primary |
| 3170 | [删除星号以后字典序最小的字符串](../problems/algorithms/3000-3499/3170_lexicographically-minimum-string-after-removing-stars.md) | Medium | `新题2023+` | 51.1% | 58 | Primary |
| 3192 | [使二进制数组全部等于 1 的最少操作次数 II](../problems/algorithms/3000-3499/3192_minimum-operations-to-make-binary-array-elements-equal-to-one-ii.md) | Medium | `新题2023+` | 76.2% | 31 | Secondary |
| 3207 | [与敌人战斗后的最大分数](../problems/algorithms/3000-3499/3207_maximum-points-after-enemy-battles.md) | Medium | `新题2023+` | 33.0% | 7 | Primary |
| 3216 | [交换后字典序最小的字符串](../problems/algorithms/3000-3499/3216_lexicographically-smallest-string-after-a-swap.md) | Easy | `新题2023+` | 70.8% | 34 | Primary |
| 3218 | [切蛋糕的最小总开销 I](../problems/algorithms/3000-3499/3218_minimum-cost-for-cutting-cake-i.md) | Medium | `新题2023+` | 66.7% | 48 | Secondary |
| 3219 | [切蛋糕的最小总开销 II](../problems/algorithms/3000-3499/3219_minimum-cost-for-cutting-cake-ii.md) | Hard | `新题2023+` | 63.8% | 41 | Primary |
| 3228 | [将 1 移动到末尾的最大操作次数](../problems/algorithms/3000-3499/3228_maximum-number-of-operations-to-move-ones-to-the-end.md) | Medium | `新题2023+` | 62.1% | 31 | Primary |
| 3244 | [新增道路查询后的最短距离 II](../problems/algorithms/3000-3499/3244_shortest-distance-after-road-addition-queries-ii.md) | Hard | `新题2023+` | 47.5% | 52 | Secondary |
| 3260 | [找出最大的 N 位 K 回文数](../problems/algorithms/3000-3499/3260_find-the-largest-palindrome-divisible-by-k.md) | Hard | `新题2023+` | 30.4% | 12 | Secondary |
| 3273 | [对 Bob 造成的最少伤害](../problems/algorithms/3000-3499/3273_minimum-amount-of-damage-dealt-to-bob.md) | Hard | `新题2023+` | 50.3% | 12 | Primary |
| 3282 | [到达数组末尾的最大得分](../problems/algorithms/3000-3499/3282_reach-end-of-array-with-max-score.md) | Medium | `新题2023+` | 38.9% | 11 | Primary |
| 3301 | [高度互不相同的最大塔高和](../problems/algorithms/3000-3499/3301_maximize-the-total-height-of-unique-towers.md) | Medium | `新题2023+` | 46.9% | 14 | Primary |
| 3302 | [字典序最小的合法序列](../problems/algorithms/3000-3499/3302_find-the-lexicographically-smallest-valid-sequence.md) | Medium | `新题2023+` | 48.5% | 30 | Secondary |
| 3326 | [使数组非递减的最少除法操作次数](../problems/algorithms/3000-3499/3326_minimum-division-operations-to-make-array-non-decreasing.md) | Medium | `新题2023+` | 32.7% | 18 | Secondary |
| 3348 | [最小可整除数位乘积 II](../problems/algorithms/3000-3499/3348_smallest-divisible-digit-product-ii.md) | Hard | `新题2023+` | 45.7% | 20 | Secondary |
| 3362 | [零数组变换 III](../problems/algorithms/3000-3499/3362_zero-array-transformation-iii.md) | Medium | `新题2023+` | 59.0% | 57 | Secondary |
| 3397 | [执行操作后不同元素的最大数量](../problems/algorithms/3000-3499/3397_maximum-number-of-distinct-elements-after-operations.md) | Medium | `新题2023+` | 54.4% | 39 | Primary |
| 3402 | [使每一列严格递增的最少操作次数](../problems/algorithms/3000-3499/3402_minimum-operations-to-make-columns-strictly-increasing.md) | Easy | `新题2023+` | 73.9% | 6 | Secondary |
| 3424 | [将数组变相同的最小代价](../problems/algorithms/3000-3499/3424_minimum-cost-to-make-arrays-identical.md) | Medium | `新题2023+` | 56.4% | 4 | Primary |
| 3434 | [子数组操作后的最大频率](../problems/algorithms/3000-3499/3434_maximum-frequency-after-subarray-operation.md) | Medium | `新题2023+` | 43.6% | 15 | Secondary |
| 3439 | [重新安排会议得到最多空余时间 I](../problems/algorithms/3000-3499/3439_reschedule-meetings-for-maximum-free-time-i.md) | Medium | `新题2023+` | 60.1% | 106 | Secondary |
| 3440 | [重新安排会议得到最多空余时间 II](../problems/algorithms/3000-3499/3440_reschedule-meetings-for-maximum-free-time-ii.md) | Medium | `新题2023+` | 60.9% | 30 | Secondary |
| 3457 | [吃披萨](../problems/algorithms/3000-3499/3457_eat-pizzas.md) | Medium | `新题2023+` | 42.1% | 25 | Primary |
| 3458 | [选择 K 个互不重叠的特殊子字符串](../problems/algorithms/3000-3499/3458_select-k-disjoint-special-substrings.md) | Medium | `新题2023+` | 23.5% | 17 | Secondary |
| 3462 | [提取至多 K 个元素的最大总和](../problems/algorithms/3000-3499/3462_maximum-sum-with-at-most-k-elements.md) | Medium | `新题2023+` | 60.6% | 14 | Secondary |
| 3474 | [字典序最小的生成字符串](../problems/algorithms/3000-3499/3474_lexicographically-smallest-generated-string.md) | Hard | `新题2023+` | 48.9% | 25 | Secondary |
| 3487 | [删除后的最大子数组元素和](../problems/algorithms/3000-3499/3487_maximum-unique-subarray-sum-after-deletion.md) | Easy | `新题2023+` | 49.0% | 28 | Primary |
| 3523 | [非递减数组的最大长度](../problems/algorithms/3500-3999/3523_make-array-non-decreasing.md) | Medium | `新题2023+` | 64.9% | 9 | Secondary |
| 3542 | [将所有元素变为 0 的最少操作次数](../problems/algorithms/3500-3999/3542_minimum-operations-to-convert-all-elements-to-zero.md) | Medium | `新题2023+` | 57.0% | 72 | Secondary |
| 3545 | [不同字符数量最多为 K 时的最少删除数](../problems/algorithms/3500-3999/3545_minimum-deletions-for-at-most-k-distinct-characters.md) | Easy | `新题2023+` | 75.9% | 15 | Primary |
| 3547 | [图中边值的最大和](../problems/algorithms/3500-3999/3547_maximum-sum-of-edge-values-in-a-graph.md) | Hard | `新题2023+` | 49.7% | 1 | Secondary |
| 3557 | [不相交子字符串的最大数量](../problems/algorithms/3500-3999/3557_find-maximum-number-of-non-intersecting-substrings.md) | Medium | `新题2023+` | 48.6% | 5 | Secondary |
| 3572 | [选择不同 X 值三元组使 Y 值之和最大](../problems/algorithms/3500-3999/3572_maximize-ysum-by-picking-a-triplet-of-distinct-xvalues.md) | Medium | `新题2023+` | 65.1% | 5 | Primary |
| 3576 | [数组元素相等转换](../problems/algorithms/3500-3999/3576_transform-array-to-all-equal-elements.md) | Medium | `新题2023+` | 45.4% | 2 | Primary |
| 3587 | [最小相邻交换至奇偶交替](../problems/algorithms/3500-3999/3587_minimum-adjacent-swaps-to-alternate-parity.md) | Medium | `新题2023+` | 48.2% | 9 | Primary |
| 3588 | [找到最大三角形面积](../problems/algorithms/3500-3999/3588_find-maximum-area-of-a-triangle.md) | Medium | `新题2023+` | 46.9% | 2 | Secondary |
| 3628 | [插入一个字母的最大子序列数](../problems/algorithms/3500-3999/3628_maximum-number-of-subsequences-after-one-inserting.md) | Medium | `新题2023+` | 40.4% | 17 | Secondary |
| 3630 | [划分数组得到最大异或运算和与运算之和](../problems/algorithms/3500-3999/3630_partition-array-for-maximum-xor-and-and.md) | Hard | `新题2023+` | 44.3% | 8 | Secondary |
| 3638 | [平衡装运的最大数量](../problems/algorithms/3500-3999/3638_maximum-balanced-shipments.md) | Medium | `新题2023+` | 62.0% | 3 | Secondary |
| 3645 | [最优激活顺序得到的最大总和](../problems/algorithms/3500-3999/3645_maximum-total-from-optimal-activation-order.md) | Medium | `新题2023+` | 55.0% | 12 | Primary |
| 3675 | [转换字符串的最小操作次数](../problems/algorithms/3500-3999/3675_minimum-operations-to-transform-string.md) | Medium | `新题2023+` | 64.3% | 2 | Primary |
| 3680 | [生成赛程](../problems/algorithms/3500-3999/3680_generate-schedule.md) | Medium | `新题2023+` | 46.2% | 8 | Secondary |
| 3681 | [子序列最大 XOR 值](../problems/algorithms/3500-3999/3681_maximum-xor-of-subsequences.md) | Hard | `新题2023+` | 63.1% | 7 | Secondary |
| 3684 | [至多 K 个不同元素的最大和](../problems/algorithms/3500-3999/3684_maximize-sum-of-at-most-k-distinct-elements.md) | Easy | `新题2023+` | 72.4% | 4 | Primary |
| 3689 | [最大子数组总值 I](../problems/algorithms/3500-3999/3689_maximum-total-subarray-value-i.md) | Medium | `新题2023+` | 72.4% | 23 | Primary |
| 3691 | [最大子数组总值 II](../problems/algorithms/3500-3999/3691_maximum-total-subarray-value-ii.md) | Hard | `新题2023+` | 51.7% | 39 | Secondary |
| 3695 | [交换元素后的最大交替和](../problems/algorithms/3500-3999/3695_maximize-alternating-sum-using-swaps.md) | Hard | `新题2023+` | 72.2% | 4 | Secondary |
| 3720 | [大于目标字符串的最小字典序排列](../problems/algorithms/3500-3999/3720_lexicographically-smallest-permutation-greater-than-target.md) | Medium | `新题2023+` | 49.3% | 22 | Primary |
| 3723 | [数位平方和的最大值](../problems/algorithms/3500-3999/3723_maximize-sum-of-squares-of-digits.md) | Medium | `新题2023+` | 66.6% | 13 | Primary |
| 3724 | [转换数组的最少操作次数](../problems/algorithms/3500-3999/3724_minimum-operations-to-transform-array.md) | Medium | `新题2023+` | 54.1% | 5 | Primary |
| 3727 | [最大交替平方和](../problems/algorithms/3500-3999/3727_maximum-alternating-sum-of-squares.md) | Medium | `新题2023+` | 76.9% | 13 | Primary |
| 3732 | [一次替换后的三元素最大乘积](../problems/algorithms/3500-3999/3732_maximum-product-of-three-elements-after-one-replacement.md) | Medium | `新题2023+` | 62.0% | 4 | Primary |
| 3745 | [三元素表达式的最大值](../problems/algorithms/3500-3999/3745_maximize-expression-of-three-elements.md) | Easy | `新题2023+` | 79.1% | 1 | Primary |
| 3752 | [字典序最小和为目标值且绝对值是排列的数组](../problems/algorithms/3500-3999/3752_lexicographically-smallest-negated-permutation-that-sums-to-target.md) | Medium | `新题2023+` | 38.6% | 7 | Primary |
| 3767 | [选择 K 个任务的最大总分数](../problems/algorithms/3500-3999/3767_maximize-points-after-choosing-k-tasks.md) | Medium | `新题2023+` | 66.7% | 4 | Primary |
| 3776 | [使循环数组余额非负的最少移动次数](../problems/algorithms/3500-3999/3776_minimum-moves-to-balance-circular-array.md) | Medium | `新题2023+` | 43.8% | 7 | Primary |
| 3780 | [能被 3 整除的三元组最大和](../problems/algorithms/3500-3999/3780_maximum-sum-of-three-numbers-divisible-by-three.md) | Medium | `新题2023+` | 55.6% | 7 | Primary |
| 3781 | [二进制交换后的最大分数](../problems/algorithms/3500-3999/3781_maximum-score-after-binary-swaps.md) | Medium | `新题2023+` | 46.6% | 5 | Primary |
| 3785 | [避免禁用值的最小交换次数](../problems/algorithms/3500-3999/3785_minimum-swaps-to-avoid-forbidden-values.md) | Hard | `新题2023+` | 35.6% | 7 | Primary |
| 3789 | [采购的最小花费](../problems/algorithms/3500-3999/3789_minimum-cost-to-acquire-required-items.md) | Medium | `新题2023+` | 52.0% | 17 | Primary |
| 3796 | [找到带限制序列的最大值](../problems/algorithms/3500-3999/3796_find-maximum-value-in-a-constrained-sequence.md) | Medium | `新题2023+` | 64.3% | 15 | Primary |
| 3800 | [使二进制字符串相等的最小成本](../problems/algorithms/3500-3999/3800_minimum-cost-to-make-two-binary-strings-equal.md) | Medium | `新题2023+` | 48.6% | 11 | Primary |
| 3806 | [增加操作后最大按位与的结果](../problems/algorithms/3500-3999/3806_maximum-bitwise-and-after-increment-operations.md) | Hard | `新题2023+` | 46.7% | 7 | Secondary |
| 3810 | [变成目标数组的最少操作次数](../problems/algorithms/3500-3999/3810_minimum-operations-to-reach-target-array.md) | Medium | `新题2023+` | 80.1% | 2 | Primary |
| 3816 | [删除重复字符后的字典序最小字符串](../problems/algorithms/3500-3999/3816_lexicographically-smallest-string-after-deleting-duplicate-characters.md) | Hard | `新题2023+` | 36.6% | 7 | Secondary |
| 3849 | [重新排列后的最大按位异或值](../problems/algorithms/3500-3999/3849_maximum-bitwise-xor-after-rearrangement.md) | Medium | `新题2023+` | 77.6% | 7 | Secondary |
| 3854 | [使数组奇偶交替的最少操作](../problems/algorithms/3500-3999/3854_minimum-operations-to-make-array-parity-alternating.md) | Medium | `新题2023+` | 34.1% | 5 | Primary |
| 3868 | [通过交换使数组相等的最小花费](../problems/algorithms/3500-3999/3868_minimum-cost-to-equalize-arrays-using-swaps.md) | Medium | `新题2023+` | 54.8% | 0 | Primary |
| 3891 | [最大化特殊下标数目的最少增加次数](../problems/algorithms/3500-3999/3891_minimum-increase-to-maximize-special-indices.md) | Medium | `新题2023+` | 31.9% | 6 | Secondary |
| 3897 | [连接二进制片段得到的最大值](../problems/algorithms/3500-3999/3897_maximum-value-of-concatenated-binary-segments.md) | Hard | `新题2023+` | 39.4% | 3 | Primary |
| 3914 | [使数组非递减需要的最小累计值](../problems/algorithms/3500-3999/3914_minimum-operations-to-make-array-non-decreasing.md) | Medium | `新题2023+` | 66.7% | 4 | Secondary |
| 3919 | [在下标间移动的最小代价](../problems/algorithms/3500-3999/3919_minimum-cost-to-move-between-indices.md) | Medium | `新题2023+` | 55.3% | 2 | Secondary |
| 3927 | [可整除替换后的数组最小元素和](../problems/algorithms/3500-3999/3927_minimize-array-sum-using-divisible-replacements.md) | Medium | `新题2023+` | 42.1% | 4 | Secondary |
| 3946 | [购买最多物品数目 I](../problems/algorithms/3500-3999/3946_maximum-number-of-items-from-sale-i.md) | Medium | `新题2023+` | 57.6% | 14 | Secondary |
| 3947 | [购买最多物品数目 II](../problems/algorithms/3500-3999/3947_maximum-number-of-items-from-sale-ii.md) | Medium | `新题2023+` | 58.4% | 9 | Primary |
| 3948 | [字典序最大的 MEX 数组](../problems/algorithms/3500-3999/3948_lexicographically-maximum-mex-array.md) | Hard | `新题2023+` | 63.4% | 2 | Primary |
| 3952 | [下标覆盖处的最大总和](../problems/algorithms/3500-3999/3952_maximum-total-value-of-covered-indices.md) | Medium | `新题2023+` | 48.4% | 1 | Secondary |
| 3962 | [至多 K 次交换后最大子数组和](../problems/algorithms/3500-3999/3962_maximum-subarray-sum-after-at-most-k-swaps.md) | Hard | `新题2023+` | 50.5% | 2 | Secondary |
| 3974 | [K 个元素的最大总和](../problems/algorithms/3500-3999/3974_maximum-total-sum-of-k-selected-elements.md) | Medium | `新题2023+` | 60.5% | 1 | Primary |
| 3980 | [变换二进制字符串的最少操作次数](../problems/algorithms/3500-3999/3980_minimum-operations-to-transform-binary-string.md) | Medium | `新题2023+` | 48.0% | 5 | Secondary |
| 3993 | [交替数列的最大元素](../problems/algorithms/3500-3999/3993_maximum-value-of-an-alternating-sequence.md) | Medium | `新题2023+` | 43.3% | 0 | Primary |
| 3994 | [划分数组的最少相邻交换次数](../problems/algorithms/3500-3999/3994_minimum-adjacent-swaps-to-partition-array.md) | Medium | `新题2023+` | 68.0% | 1 | Primary |
| 4000 | [给定数位和的最大整数](../problems/algorithms/4000-4499/4000_largest-integer-with-given-digit-sum.md) | Easy | `新题2023+` | 60.5% | 1 | Primary |
| 4026 | [工位的最大间隔](../problems/algorithms/4000-4499/4026_maximum-gap-between-stations.md) | Medium | `新题2023+` | 51.4% | 3 | Primary |
| 4036 | [字符对转换后字典序最大的字符串](../problems/algorithms/4000-4499/4036_lexicographically-largest-string-after-pair-transformations.md) | Medium | `新题2023+` | 57.1% | 0 | Secondary |
| 4059 | [字典序最大的答案数组](../problems/algorithms/4000-4499/4059_lexicographically-largest-power-array.md) | Hard | `新题2023+` | 44.3% | 1 | Secondary |
| 4099 | [将锁定数组排序的最少操作次数](../problems/algorithms/4000-4499/4099_minimum-operations-to-sort-with-locked-indices.md) | Medium | `新题2023+` | 49.8% | 2 | Secondary |
| LCP 15 | [游乐园的迷宫](../problems/cn_special/LCP/LCP_15_you-le-yuan-de-mi-gong.md) | Hard | `未刷` | 62.1% | 25 | Secondary |
| LCP 30 | [魔塔游戏](../problems/cn_special/LCP/LCP_30_p0NxJO.md) | Medium | `未刷` | 46.7% | 133 | Primary |
| LCP 32 | [批量处理任务](../problems/cn_special/LCP/LCP_32_t3fKg1.md) | Hard | `未刷` | 40.7% | 55 | Secondary |
| LCP 33 | [蓄水](../problems/cn_special/LCP/LCP_33_o8SXZn.md) | Easy | `未刷` | 35.6% | 225 | Primary |
| LCP 37 | [最小矩形面积](../problems/cn_special/LCP/LCP_37_zui-xiao-ju-xing-mian-ji.md) | Hard | `未刷` | 25.2% | 27 | Secondary |
| LCP 40 | [心算挑战](../problems/cn_special/LCP/LCP_40_uOAnQW.md) | Easy | `未刷` | 40.2% | 142 | Primary |
| LCR 019 | [验证回文串 II](../problems/cn_special/LCR/LCR_019_RQku0D.md) | Easy | `未刷` | 45.8% | 94 | Primary |
| LCR 164 | [破解闯关密码](../problems/cn_special/LCR/LCR_164_ba-shu-zu-pai-cheng-zui-xiao-de-shu-lcof.md) | Medium | `未刷` | 54.8% | 701 | Primary |
| LCS 01 | [下载插件](../problems/cn_special/LCS/LCS_01_Ju9Xwi.md) | Easy | `未刷` | 53.6% | 53 | Secondary |
| LCS 02 | [完成一半题目](../problems/cn_special/LCS/LCS_02_WqXACV.md) | Easy | `未刷` | 65.1% | 26 | Primary |
| 面试题 10.11 | [峰与谷](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_10_11_peaks-and-valleys-lcci.md) | Medium | `未刷` | 66.8% | 64 | Primary |
| 面试题 16.16 | [部分排序](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_16_16_sub-sort-lcci.md) | Medium | `未刷` | 46.2% | 137 | Secondary |

### minimax_and_convex_optimization_tricks

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 292 | [Nim 游戏](../problems/algorithms/0001-0499/0292_nim-game.md) | Easy | `已刷` | 70.7% | 813 | Primary |
| 375 | [猜数字大小 II](../problems/algorithms/0001-0499/0375_guess-number-higher-or-lower-ii.md) | Medium | `未刷` | 64.3% | 661 | Secondary |
| 486 | [预测赢家](../problems/algorithms/0001-0499/0486_predict-the-winner.md) | Medium | `未刷` | 60.5% | 803 | Secondary |
| 778 | [水位上升的泳池中游泳](../problems/algorithms/0500-0999/0778_swim-in-rising-water.md) | Hard | `未刷` | 61.9% | 379 | Secondary |
| 843 | [猜猜这个单词](../problems/algorithms/0500-0999/0843_guess-the-word.md) | Hard | `未刷` | 37.1% | 149 | Primary |
| 877 | [石子游戏](../problems/algorithms/0500-0999/0877_stone-game.md) | Medium | `未刷` | 77.6% | 588 | Primary |
| 913 | [猫和老鼠](../problems/algorithms/0500-0999/0913_cat-and-mouse.md) | Hard | `未刷` | 49.2% | 369 | Secondary |
| 1140 | [石子游戏 II](../problems/algorithms/1000-1499/1140_stone-game-ii.md) | Medium | `已刷` | 71.1% | 343 | Primary |
| 1406 | [石子游戏 III](../problems/algorithms/1000-1499/1406_stone-game-iii.md) | Hard | `已刷` | 65.4% | 159 | Primary |
| 1510 | [石子游戏 IV](../problems/algorithms/1500-1999/1510_stone-game-iv.md) | Hard | `已刷` | 67.2% | 94 | Primary |
| 1686 | [石子游戏 VI](../problems/algorithms/1500-1999/1686_stone-game-vi.md) | Medium | `已刷` | 65.6% | 129 | Primary |
| 1690 | [石子游戏 VII](../problems/algorithms/1500-1999/1690_stone-game-vii.md) | Medium | `已刷` | 65.7% | 153 | Primary |
| 1728 | [猫和老鼠 II](../problems/algorithms/1500-1999/1728_cat-and-mouse-ii.md) | Hard | `已刷` | 65.7% | 200 | Secondary |
| 1872 | [石子游戏 VIII](../problems/algorithms/1500-1999/1872_stone-game-viii.md) | Hard | `已刷` | 70.9% | 71 | Primary |
| 2029 | [石子游戏 IX](../problems/algorithms/2000-2499/2029_stone-game-ix.md) | Medium | `已刷` | 48.9% | 163 | Primary |
| 2513 | [最小化两个数组中的最大值](../problems/algorithms/2500-2999/2513_minimize-the-maximum-of-two-arrays.md) | Medium | `已刷` | 38.6% | 59 | Primary |
| 2616 | [最小化数对的最大差值](../problems/algorithms/2500-2999/2616_minimize-the-maximum-difference-of-pairs.md) | Medium | `已刷` | 52.5% | 98 | Primary |
| 3357 | [最小化相邻元素的最大差值](../problems/algorithms/3000-3499/3357_minimize-the-maximum-adjacent-element-difference.md) | Hard | `新题2023+` | 25.7% | 8 | Primary |
| 3419 | [图的最大边权的最小值](../problems/algorithms/3000-3499/3419_minimize-the-maximum-edge-weight-of-graph.md) | Medium | `新题2023+` | 52.5% | 11 | Secondary |
| 3449 | [最大化游戏分数的最小值](../problems/algorithms/3000-3499/3449_maximize-the-minimum-game-score.md) | Hard | `新题2023+` | 35.2% | 14 | Primary |
| 3500 | [将数组分割为子数组的最小代价](../problems/algorithms/3500-3999/3500_minimum-cost-to-divide-array-into-subarrays.md) | Hard | `新题2023+` | 45.6% | 10 | Secondary |
| 4025 | [交通灯的最大等待时间](../problems/algorithms/4000-4499/4025_minimize-the-maximum-waiting-time-at-synchronized-traffic-lights.md) | Medium | `新题2023+` | 72.6% | 2 | Secondary |
| 4098 | [最小化 GCD 连通数组的最大值](../problems/algorithms/4000-4499/4098_minimize-the-maximum-value-of-gcd-connected-array.md) | Medium | `新题2023+` | 24.8% | 1 | Secondary |

### probability_expectation_and_weighted_sampling

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 380 | [O(1) 时间插入、删除和获取随机元素](../problems/algorithms/0001-0499/0380_insert-delete-getrandom-o1.md) | Medium | `未刷` | 53.0% | 1032 | Primary |
| 381 | [O(1) 时间插入、删除和获取随机元素 - 允许重复](../problems/algorithms/0001-0499/0381_insert-delete-getrandom-o1-duplicates-allowed.md) | Hard | `未刷` | 41.7% | 300 | Primary |
| 382 | [链表随机节点](../problems/algorithms/0001-0499/0382_linked-list-random-node.md) | Medium | `未刷` | 72.7% | 390 | Primary |
| 384 | [打乱数组](../problems/algorithms/0001-0499/0384_shuffle-an-array.md) | Medium | `未刷` | 62.6% | 376 | Primary |
| 398 | [随机数索引](../problems/algorithms/0001-0499/0398_random-pick-index.md) | Medium | `未刷` | 68.0% | 297 | Primary |
| 470 | [用 Rand7() 实现 Rand10()](../problems/algorithms/0001-0499/0470_implement-rand10-using-rand7.md) | Medium | `未刷` | 55.9% | 533 | Primary |
| 478 | [在圆内随机生成点](../problems/algorithms/0001-0499/0478_generate-random-point-in-a-circle.md) | Medium | `未刷` | 49.0% | 179 | Primary |
| 497 | [非重叠矩形中的随机点](../problems/algorithms/0001-0499/0497_random-point-in-non-overlapping-rectangles.md) | Medium | `未刷` | 42.6% | 163 | Primary |
| 519 | [随机翻转矩阵](../problems/algorithms/0500-0999/0519_random-flip-matrix.md) | Medium | `未刷` | 46.7% | 165 | Primary |
| 528 | [按权重随机选择](../problems/algorithms/0500-0999/0528_random-pick-with-weight.md) | Medium | `未刷` | 50.2% | 369 | Primary |
| 710 | [黑名单中的随机数](../problems/algorithms/0500-0999/0710_random-pick-with-blacklist.md) | Hard | `未刷` | 43.4% | 259 | Primary |
| 808 | [分汤](../problems/algorithms/0500-0999/0808_soup-servings.md) | Medium | `未刷` | 58.8% | 295 | Primary |
| 837 | [新 21 点](../problems/algorithms/0500-0999/0837_new-21-game.md) | Medium | `未刷` | 42.8% | 460 | Secondary |
| 1093 | [大样本统计](../problems/algorithms/1000-1499/1093_statistics-from-a-large-sample.md) | Medium | `已刷` | 42.1% | 76 | Primary |
| 1227 | [飞机座位分配概率](../problems/algorithms/1000-1499/1227_airplane-seat-assignment-probability.md) | Medium | `未刷` | 70.2% | 185 | Primary |
| 1467 | [两个盒子中球的颜色数相同的概率](../problems/algorithms/1000-1499/1467_probability-of-a-two-boxes-having-the-same-number-of-distinct-balls.md) | Hard | `已刷` | 62.2% | 66 | Primary |
| 1515 | [服务中心的最佳位置](../problems/algorithms/1500-1999/1515_best-position-for-a-service-centre.md) | Hard | `已刷` | 36.3% | 73 | Secondary |
| 2408 | [设计 SQL](../problems/algorithms/2000-2499/2408_design-sql.md) | Medium | `未刷` | 32.8% | 2 | Primary |
| LCP 11 | [期望个数统计](../problems/cn_special/LCP/LCP_11_qi-wang-ge-shu-tong-ji.md) | Easy | `未刷` | 73.0% | 42 | Primary |
| LCR 030 | [O(1) 时间插入、删除和获取随机元素](../problems/cn_special/LCR/LCR_030_FortPu.md) | Medium | `未刷` | 54.1% | 83 | Primary |
| LCR 071 | [按权重随机选择](../problems/cn_special/LCR/LCR_071_cuyjEf.md) | Medium | `未刷` | 51.1% | 63 | Primary |
| LCR 185 | [统计结果概率](../problems/cn_special/LCR/LCR_185_nge-tou-zi-de-dian-shu-lcof.md) | Medium | `未刷` | 58.1% | 608 | Primary |
