# D08 — 线段树、树状数组、ST 表与海量波形/标注动态区间查询

[Taxonomy index](README.md)

## Domain Engineering Rationale & Project Mapping

把大量区间读写聚合成可复用的索引节点，或重排离线操作以避免重复扫描。

- [`Tools/BIT.py`](../../Tools/BIT.py)
- [`Tools/FenwickTree.py`](../../Tools/FenwickTree.py)
- [`Tools/SegmentTree.py`](../../Tools/SegmentTree.py)
- `Large-Scale Offline Waveform Indexing`

## Subpattern Summary

| Subpattern | Primary | Secondary | Solved | New & unsolved |
| --- | --- | --- | --- | --- |
| `fenwick_bit_and_order_statistics` | 30 | 44 | 32 | 31 |
| `segment_tree_and_lazy_propagation` | 20 | 28 | 9 | 29 |
| `offline_queries_mo_and_coordinate_compression` | 0 | 1 | 1 | 0 |

## Top 25 Post-2023 Unsolved Gems

60 in this domain (front-end numeric ID > 2750).

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 3624 | [位计数深度为 K 的整数数目 II](../problems/algorithms/3500-3999/3624_number-of-integers-with-popcount-depth-equal-to-k-ii.md) | Hard | `新题2023+` | 51.0% | 11 | Primary |
| 3117 | [划分数组得到最小的值之和](../problems/algorithms/3000-3499/3117_minimum-sum-of-values-by-dividing-array.md) | Hard | `新题2023+` | 47.3% | 43 | Secondary |
| 3171 | [找到按位或最接近 K 的子数组](../problems/algorithms/3000-3499/3171_find-subarray-with-bitwise-or-closest-to-k.md) | Hard | `新题2023+` | 45.4% | 67 | Secondary |
| 3161 | [物块放置查询](../problems/algorithms/3000-3499/3161_block-placement-queries.md) | Hard | `新题2023+` | 35.2% | 38 | Primary |
| 3525 | [求出数组的 X 值 II](../problems/algorithms/3500-3999/3525_find-x-value-of-array-ii.md) | Hard | `新题2023+` | 62.9% | 26 | Primary |
| 2926 | [平衡子序列的最大和](../problems/algorithms/2500-2999/2926_maximum-balanced-subsequence-sum.md) | Hard | `新题2023+` | 41.8% | 24 | Primary |
| 3454 | [分割正方形 II](../problems/algorithms/3000-3499/3454_separate-squares-ii.md) | Hard | `新题2023+` | 61.2% | 24 | Secondary |
| 3187 | [数组中的峰值](../problems/algorithms/3000-3499/3187_peaks-in-array.md) | Hard | `新题2023+` | 31.8% | 19 | Primary |
| 4013 | [按奇偶比统计子数组 II](../problems/algorithms/4000-4499/4013_count-subarrays-with-even-odd-ratio-ii.md) | Hard | `新题2023+` | 67.7% | 2 | Secondary |
| 4011 | [按奇偶比统计子数组 I](../problems/algorithms/4000-4499/4011_count-subarrays-with-even-odd-ratio-i.md) | Medium | `新题2023+` | 77.9% | 1 | Secondary |
| 3479 | [水果成篮 III](../problems/algorithms/3000-3499/3479_fruits-into-baskets-iii.md) | Medium | `新题2023+` | 46.5% | 67 | Primary |
| 3072 | [将元素分配到两个数组中 II](../problems/algorithms/3000-3499/3072_distribute-elements-into-two-arrays-ii.md) | Hard | `新题2023+` | 51.8% | 67 | Primary |
| 2940 | [找到 Alice 和 Bob 可以相遇的建筑](../problems/algorithms/2500-2999/2940_find-building-where-alice-and-bob-can-meet.md) | Hard | `新题2023+` | 53.2% | 64 | Secondary |
| 3165 | [不包含相邻元素的子序列的最大和](../problems/algorithms/3000-3499/3165_maximum-sum-of-subsequence-with-non-adjacent-elements.md) | Hard | `新题2023+` | 37.2% | 53 | Primary |
| 3291 | [形成目标字符串需要的最少字符串数 I](../problems/algorithms/3000-3499/3291_minimum-number-of-valid-strings-to-form-target-i.md) | Medium | `新题2023+` | 39.4% | 48 | Secondary |
| 3691 | [最大子数组总值 II](../problems/algorithms/3500-3999/3691_maximum-total-subarray-value-ii.md) | Hard | `新题2023+` | 51.7% | 39 | Primary |
| 3292 | [形成目标字符串需要的最少字符串数 II](../problems/algorithms/3000-3499/3292_minimum-number-of-valid-strings-to-form-target-ii.md) | Hard | `新题2023+` | 56.8% | 38 | Secondary |
| 3480 | [删除一个冲突对后最大子数组数目](../problems/algorithms/3000-3499/3480_maximize-subarrays-after-removing-one-conflicting-pair.md) | Hard | `新题2023+` | 65.3% | 34 | Secondary |
| 2916 | [子数组不同元素数目的平方和 II](../problems/algorithms/2500-2999/2916_subarrays-distinct-element-sum-of-squares-ii.md) | Hard | `新题2023+` | 53.0% | 32 | Primary |
| 3721 | [最长平衡子数组 II](../problems/algorithms/3500-3999/3721_longest-balanced-subarray-ii.md) | Hard | `新题2023+` | 53.0% | 29 | Secondary |
| 2913 | [子数组不同元素数目的平方和 I](../problems/algorithms/2500-2999/2913_subarrays-distinct-element-sum-of-squares-i.md) | Easy | `新题2023+` | 83.1% | 28 | Primary |
| 3739 | [统计主要元素子数组数目 II](../problems/algorithms/3500-3999/3739_count-subarrays-with-majority-element-ii.md) | Hard | `新题2023+` | 73.0% | 27 | Secondary |
| 3209 | [子数组按位与值为 K 的数目](../problems/algorithms/3000-3499/3209_number-of-subarrays-with-and-value-of-k.md) | Hard | `新题2023+` | 36.3% | 25 | Secondary |
| 3420 | [统计 K 次操作以内得到非递减子数组的数目](../problems/algorithms/3000-3499/3420_count-non-decreasing-subarrays-after-k-operations.md) | Hard | `新题2023+` | 54.1% | 25 | Secondary |
| 3719 | [最长平衡子数组 I](../problems/algorithms/3500-3999/3719_longest-balanced-subarray-i.md) | Medium | `新题2023+` | 59.9% | 25 | Secondary |

## Canonical Classics

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 307 | [区域和检索 - 数组可修改](../problems/algorithms/0001-0499/0307_range-sum-query-mutable.md) | Medium | `未刷` | 54.5% | 805 | Primary |
| 315 | [计算右侧小于当前元素的个数](../problems/algorithms/0001-0499/0315_count-of-smaller-numbers-after-self.md) | Hard | `已刷` | 44.8% | 1186 | Primary |
| 3624 | [位计数深度为 K 的整数数目 II](../problems/algorithms/3500-3999/3624_number-of-integers-with-popcount-depth-equal-to-k-ii.md) | Hard | `新题2023+` | 51.0% | 11 | Primary |
| 327 | [区间和的个数](../problems/algorithms/0001-0499/0327_count-of-range-sum.md) | Hard | `已刷` | 41.2% | 624 | Secondary |
| 493 | [翻转对](../problems/algorithms/0001-0499/0493_reverse-pairs.md) | Hard | `未刷` | 39.2% | 510 | Primary |
| 729 | [我的日程安排表 I](../problems/algorithms/0500-0999/0729_my-calendar-i.md) | Medium | `未刷` | 59.6% | 348 | Secondary |
| 731 | [我的日程安排表 II](../problems/algorithms/0500-0999/0731_my-calendar-ii.md) | Medium | `未刷` | 64.8% | 284 | Secondary |
| 732 | [我的日程安排表 III](../problems/algorithms/0500-0999/0732_my-calendar-iii.md) | Hard | `未刷` | 72.9% | 265 | Secondary |
| 2179 | [统计数组中好三元组数目](../problems/algorithms/2000-2499/2179_count-good-triplets-in-an-array.md) | Hard | `已刷` | 54.4% | 112 | Primary |
| 2407 | [最长递增子序列 II](../problems/algorithms/2000-2499/2407_longest-increasing-subsequence-ii.md) | Hard | `已刷` | 33.7% | 107 | Primary |
| 3117 | [划分数组得到最小的值之和](../problems/algorithms/3000-3499/3117_minimum-sum-of-values-by-dividing-array.md) | Hard | `新题2023+` | 47.3% | 43 | Secondary |
| 406 | [根据身高重建队列](../problems/algorithms/0001-0499/0406_queue-reconstruction-by-height.md) | Medium | `已刷` | 76.9% | 1994 | Primary |
| 673 | [最长递增子序列的个数](../problems/algorithms/0500-0999/0673_number-of-longest-increasing-subsequence.md) | Medium | `未刷` | 46.2% | 1009 | Secondary |
| 218 | [天际线问题](../problems/algorithms/0001-0499/0218_the-skyline-problem.md) | Hard | `已刷` | 56.1% | 928 | Secondary |
| 850 | [矩形面积 II](../problems/algorithms/0500-0999/0850_rectangle-area-ii.md) | Hard | `未刷` | 63.2% | 299 | Secondary |
| 2213 | [由单个字符重复的最长子字符串](../problems/algorithms/2000-2499/2213_longest-substring-of-one-repeating-character.md) | Hard | `已刷` | 53.9% | 61 | Primary |
| 2276 | [统计区间中的整数数目](../problems/algorithms/2000-2499/2276_count-integers-in-intervals.md) | Hard | `已刷` | 49.7% | 113 | Secondary |
| 2552 | [统计上升四元组](../problems/algorithms/2500-2999/2552_count-increasing-quadruplets.md) | Hard | `已刷` | 50.4% | 91 | Primary |
| 2286 | [以组为单位订音乐会的门票](../problems/algorithms/2000-2499/2286_booking-concert-tickets-in-groups.md) | Hard | `已刷` | 37.6% | 79 | Secondary |
| 3171 | [找到按位或最接近 K 的子数组](../problems/algorithms/3000-3499/3171_find-subarray-with-bitwise-or-closest-to-k.md) | Hard | `新题2023+` | 45.4% | 67 | Secondary |
| 1649 | [通过指令创建有序数组](../problems/algorithms/1500-1999/1649_create-sorted-array-through-instructions.md) | Hard | `已刷` | 53.7% | 65 | Primary |
| 3161 | [物块放置查询](../problems/algorithms/3000-3499/3161_block-placement-queries.md) | Hard | `新题2023+` | 35.2% | 38 | Primary |
| 2426 | [满足不等式的数对数目](../problems/algorithms/2000-2499/2426_number-of-pairs-satisfying-inequality.md) | Hard | `已刷` | 49.4% | 30 | Primary |
| 2424 | [最长上传前缀](../problems/algorithms/2000-2499/2424_longest-uploaded-prefix.md) | Medium | `已刷` | 58.5% | 26 | Primary |
| 3525 | [求出数组的 X 值 II](../problems/algorithms/3500-3999/3525_find-x-value-of-array-ii.md) | Hard | `新题2023+` | 62.9% | 26 | Primary |

## Complete Problem Index

### fenwick_bit_and_order_statistics

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 315 | [计算右侧小于当前元素的个数](../problems/algorithms/0001-0499/0315_count-of-smaller-numbers-after-self.md) | Hard | `已刷` | 44.8% | 1186 | Primary |
| 327 | [区间和的个数](../problems/algorithms/0001-0499/0327_count-of-range-sum.md) | Hard | `已刷` | 41.2% | 624 | Secondary |
| 406 | [根据身高重建队列](../problems/algorithms/0001-0499/0406_queue-reconstruction-by-height.md) | Medium | `已刷` | 76.9% | 1994 | Primary |
| 456 | [132 模式](../problems/algorithms/0001-0499/0456_132-pattern.md) | Medium | `未刷` | 37.2% | 960 | Secondary |
| 493 | [翻转对](../problems/algorithms/0001-0499/0493_reverse-pairs.md) | Hard | `未刷` | 39.2% | 510 | Primary |
| 497 | [非重叠矩形中的随机点](../problems/algorithms/0001-0499/0497_random-point-in-non-overlapping-rectangles.md) | Medium | `未刷` | 42.6% | 163 | Secondary |
| 673 | [最长递增子序列的个数](../problems/algorithms/0500-0999/0673_number-of-longest-increasing-subsequence.md) | Medium | `未刷` | 46.2% | 1009 | Secondary |
| 699 | [掉落的方块](../problems/algorithms/0500-0999/0699_falling-squares.md) | Hard | `未刷` | 55.8% | 245 | Primary |
| 855 | [考场就座](../problems/algorithms/0500-0999/0855_exam-room.md) | Medium | `未刷` | 49.6% | 310 | Secondary |
| 895 | [最大频率栈](../problems/algorithms/0500-0999/0895_maximum-frequency-stack.md) | Hard | `未刷` | 64.7% | 455 | Secondary |
| 975 | [奇偶跳](../problems/algorithms/0500-0999/0975_odd-even-jump.md) | Hard | `未刷` | 51.0% | 199 | Secondary |
| 1157 | [子数组中占绝大多数的元素](../problems/algorithms/1000-1499/1157_online-majority-element-in-subarray.md) | Hard | `已刷` | 47.4% | 182 | Primary |
| 1395 | [统计作战单位数](../problems/algorithms/1000-1499/1395_count-number-of-teams.md) | Medium | `已刷` | 70.2% | 172 | Primary |
| 1409 | [查询带键的排列](../problems/algorithms/1000-1499/1409_queries-on-a-permutation-with-key.md) | Medium | `已刷` | 82.5% | 67 | Primary |
| 1418 | [点菜展示表](../problems/algorithms/1000-1499/1418_display-table-of-food-orders-in-a-restaurant.md) | Medium | `已刷` | 73.2% | 94 | Primary |
| 1505 | [最多 K 次交换相邻数位后得到的最小整数](../problems/algorithms/1500-1999/1505_minimum-possible-integer-after-at-most-k-adjacent-swaps-on-digits.md) | Hard | `已刷` | 43.3% | 95 | Primary |
| 1606 | [找到处理最多请求的服务器](../problems/algorithms/1500-1999/1606_find-servers-that-handled-most-number-of-requests.md) | Hard | `已刷` | 51.0% | 195 | Secondary |
| 1649 | [通过指令创建有序数组](../problems/algorithms/1500-1999/1649_create-sorted-array-through-instructions.md) | Hard | `已刷` | 53.7% | 65 | Primary |
| 1675 | [数组的最小偏移量](../problems/algorithms/1500-1999/1675_minimize-deviation-in-array.md) | Hard | `已刷` | 47.6% | 130 | Secondary |
| 1818 | [绝对差值和](../problems/algorithms/1500-1999/1818_minimum-absolute-sum-difference.md) | Medium | `已刷` | 38.6% | 198 | Secondary |
| 1847 | [最近的房间](../problems/algorithms/1500-1999/1847_closest-room.md) | Hard | `已刷` | 51.1% | 88 | Secondary |
| 1912 | [设计电影租借系统](../problems/algorithms/1500-1999/1912_design-movie-rental-system.md) | Hard | `已刷` | 38.5% | 84 | Secondary |
| 1964 | [找出到每个位置为止最长的有效障碍赛跑路线](../problems/algorithms/1500-1999/1964_find-the-longest-valid-obstacle-course-at-each-position.md) | Hard | `已刷` | 51.4% | 102 | Secondary |
| 2179 | [统计数组中好三元组数目](../problems/algorithms/2000-2499/2179_count-good-triplets-in-an-array.md) | Hard | `已刷` | 54.4% | 112 | Primary |
| 2193 | [得到回文串的最少操作次数](../problems/algorithms/2000-2499/2193_minimum-number-of-moves-to-make-palindrome.md) | Hard | `已刷` | 52.4% | 70 | Primary |
| 2213 | [由单个字符重复的最长子字符串](../problems/algorithms/2000-2499/2213_longest-substring-of-one-repeating-character.md) | Hard | `已刷` | 53.9% | 61 | Primary |
| 2250 | [统计包含每个点的矩形数目](../problems/algorithms/2000-2499/2250_count-number-of-rectangles-containing-each-point.md) | Medium | `已刷` | 38.2% | 60 | Primary |
| 2251 | [花期内花的数目](../problems/algorithms/2000-2499/2251_number-of-flowers-in-full-bloom.md) | Hard | `已刷` | 52.9% | 170 | Secondary |
| 2286 | [以组为单位订音乐会的门票](../problems/algorithms/2000-2499/2286_booking-concert-tickets-in-groups.md) | Hard | `已刷` | 37.6% | 79 | Secondary |
| 2336 | [无限集中的最小数字](../problems/algorithms/2000-2499/2336_smallest-number-in-infinite-set.md) | Medium | `已刷` | 71.2% | 113 | Secondary |
| 2349 | [设计数字容器系统](../problems/algorithms/2000-2499/2349_design-a-number-container-system.md) | Medium | `已刷` | 49.8% | 62 | Secondary |
| 2353 | [设计食物评分系统](../problems/algorithms/2000-2499/2353_design-a-food-rating-system.md) | Medium | `已刷` | 42.6% | 67 | Secondary |
| 2363 | [合并相似的物品](../problems/algorithms/2000-2499/2363_merge-similar-items.md) | Easy | `已刷` | 78.4% | 87 | Primary |
| 2382 | [删除操作后的最大子段和](../problems/algorithms/2000-2499/2382_maximum-segment-sum-after-removals.md) | Hard | `已刷` | 57.9% | 43 | Secondary |
| 2407 | [最长递增子序列 II](../problems/algorithms/2000-2499/2407_longest-increasing-subsequence-ii.md) | Hard | `已刷` | 33.7% | 107 | Primary |
| 2426 | [满足不等式的数对数目](../problems/algorithms/2000-2499/2426_number-of-pairs-satisfying-inequality.md) | Hard | `已刷` | 49.4% | 30 | Primary |
| 2552 | [统计上升四元组](../problems/algorithms/2500-2999/2552_count-increasing-quadruplets.md) | Hard | `已刷` | 50.4% | 91 | Primary |
| 2612 | [最少翻转操作数](../problems/algorithms/2500-2999/2612_minimum-reverse-operations.md) | Hard | `已刷` | 36.9% | 72 | Secondary |
| 2659 | [将数组清空](../problems/algorithms/2500-2999/2659_make-array-empty.md) | Hard | `已刷` | 42.8% | 46 | Primary |
| 2736 | [最大和查询](../problems/algorithms/2500-2999/2736_maximum-sum-queries.md) | Hard | `已刷` | 52.1% | 131 | Secondary |
| 2817 | [限制条件下元素之间的最小绝对差](../problems/algorithms/2500-2999/2817_minimum-absolute-difference-between-elements-with-constraint.md) | Medium | `新题2023+` | 34.3% | 35 | Secondary |
| 2913 | [子数组不同元素数目的平方和 I](../problems/algorithms/2500-2999/2913_subarrays-distinct-element-sum-of-squares-i.md) | Easy | `新题2023+` | 83.1% | 28 | Primary |
| 2916 | [子数组不同元素数目的平方和 II](../problems/algorithms/2500-2999/2916_subarrays-distinct-element-sum-of-squares-ii.md) | Hard | `新题2023+` | 53.0% | 32 | Primary |
| 2926 | [平衡子序列的最大和](../problems/algorithms/2500-2999/2926_maximum-balanced-subsequence-sum.md) | Hard | `新题2023+` | 41.8% | 24 | Primary |
| 2940 | [找到 Alice 和 Bob 可以相遇的建筑](../problems/algorithms/2500-2999/2940_find-building-where-alice-and-bob-can-meet.md) | Hard | `新题2023+` | 53.2% | 64 | Secondary |
| 3072 | [将元素分配到两个数组中 II](../problems/algorithms/3000-3499/3072_distribute-elements-into-two-arrays-ii.md) | Hard | `新题2023+` | 51.8% | 67 | Primary |
| 3092 | [最高频率的 ID](../problems/algorithms/3000-3499/3092_most-frequent-ids.md) | Medium | `新题2023+` | 44.2% | 17 | Secondary |
| 3102 | [最小化曼哈顿距离](../problems/algorithms/3000-3499/3102_minimize-manhattan-distances.md) | Hard | `新题2023+` | 53.8% | 57 | Secondary |
| 3244 | [新增道路查询后的最短距离 II](../problems/algorithms/3000-3499/3244_shortest-distance-after-road-addition-queries-ii.md) | Hard | `新题2023+` | 47.5% | 52 | Secondary |
| 3245 | [交替组 III](../problems/algorithms/3000-3499/3245_alternating-groups-iii.md) | Hard | `新题2023+` | 26.6% | 14 | Primary |
| 3380 | [用点构造面积最大的矩形 I](../problems/algorithms/3000-3499/3380_maximum-area-rectangle-with-point-constraints-i.md) | Medium | `新题2023+` | 54.0% | 3 | Secondary |
| 3382 | [用点构造面积最大的矩形 II](../problems/algorithms/3000-3499/3382_maximum-area-rectangle-with-point-constraints-ii.md) | Hard | `新题2023+` | 28.8% | 9 | Secondary |
| 3408 | [设计任务管理器](../problems/algorithms/3000-3499/3408_design-task-manager.md) | Medium | `新题2023+` | 45.3% | 28 | Secondary |
| 3479 | [水果成篮 III](../problems/algorithms/3000-3499/3479_fruits-into-baskets-iii.md) | Medium | `新题2023+` | 46.5% | 67 | Primary |
| 3507 | [移除最小数对使数组有序 I](../problems/algorithms/3500-3999/3507_minimum-pair-removal-to-sort-array-i.md) | Easy | `新题2023+` | 59.8% | 34 | Secondary |
| 3510 | [移除最小数对使数组有序 II](../problems/algorithms/3500-3999/3510_minimum-pair-removal-to-sort-array-ii.md) | Hard | `新题2023+` | 46.9% | 40 | Secondary |
| 3515 | [带权树中的最短路径](../problems/algorithms/3500-3999/3515_shortest-path-in-a-weighted-tree.md) | Hard | `新题2023+` | 52.1% | 14 | Secondary |
| 3590 | [第 K 小的路径异或和](../problems/algorithms/3500-3999/3590_kth-smallest-path-xor-sum.md) | Hard | `新题2023+` | 55.5% | 4 | Secondary |
| 3666 | [使二进制字符串全为 1 的最少操作次数](../problems/algorithms/3500-3999/3666_minimum-operations-to-equalize-binary-string.md) | Hard | `新题2023+` | 44.7% | 28 | Secondary |
| 3671 | [子序列美丽值求和](../problems/algorithms/3500-3999/3671_sum-of-beautiful-subsequences.md) | Hard | `新题2023+` | 43.3% | 6 | Secondary |
| 3762 | [使数组元素相等的最小操作次数](../problems/algorithms/3500-3999/3762_minimum-operations-to-equalize-subarrays.md) | Hard | `新题2023+` | 47.3% | 11 | Primary |
| 3841 | [查询树上回文路径](../problems/algorithms/3500-3999/3841_palindromic-path-queries-in-a-tree.md) | Hard | `新题2023+` | 70.7% | 22 | Secondary |
| 3885 | [设计事件管理器](../problems/algorithms/3500-3999/3885_design-event-manager.md) | Medium | `新题2023+` | 45.7% | 5 | Secondary |
| 3962 | [至多 K 次交换后最大子数组和](../problems/algorithms/3500-3999/3962_maximum-subarray-sum-after-at-most-k-swaps.md) | Hard | `新题2023+` | 50.5% | 2 | Primary |
| 4011 | [按奇偶比统计子数组 I](../problems/algorithms/4000-4499/4011_count-subarrays-with-even-odd-ratio-i.md) | Medium | `新题2023+` | 77.9% | 1 | Secondary |
| 4013 | [按奇偶比统计子数组 II](../problems/algorithms/4000-4499/4013_count-subarrays-with-even-odd-ratio-ii.md) | Hard | `新题2023+` | 67.7% | 2 | Secondary |
| 4033 | [有效 K 个不同元素子数组 I](../problems/algorithms/4000-4499/4033_valid-k-unique-subarrays-i.md) | Hard | `新题2023+` | 56.4% | 3 | Secondary |
| 4051 | [统计遥远子数组的数目](../problems/algorithms/4000-4499/4051_count-subarrays-with-distant-sums.md) | Hard | `新题2023+` | 50.7% | 1 | Secondary |
| 4055 | [统计影子数对 II](../problems/algorithms/4000-4499/4055_count-shadow-pairs-ii.md) | Hard | `新题2023+` | 54.1% | 1 | Secondary |
| 4065 | [移除不同值重排数组](../problems/algorithms/4000-4499/4065_rearrange-array-by-removing-distinct-values.md) | Easy | `新题2023+` | 82.1% | 2 | Secondary |
| 4099 | [将锁定数组排序的最少操作次数](../problems/algorithms/4000-4499/4099_minimum-operations-to-sort-with-locked-indices.md) | Medium | `新题2023+` | 49.8% | 2 | Primary |
| LCP 05 | [发 LeetCoin](../problems/cn_special/LCP/LCP_05_coin-bonus.md) | Hard | `未刷` | 25.3% | 74 | Primary |
| LCR 170 | [交易逆序对的总数](../problems/cn_special/LCR/LCR_170_shu-zu-zhong-de-ni-xu-dui-lcof.md) | Hard | `未刷` | 50.0% | 1169 | Primary |
| 面试题 10.10 | [数字流的秩](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_10_10_rank-from-stream-lcci.md) | Medium | `未刷` | 62.9% | 50 | Secondary |

### segment_tree_and_lazy_propagation

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 84 | [柱状图中最大的矩形](../problems/algorithms/0001-0499/0084_largest-rectangle-in-histogram.md) | Hard | `已刷` | 50.2% | 3231 | Secondary |
| 218 | [天际线问题](../problems/algorithms/0001-0499/0218_the-skyline-problem.md) | Hard | `已刷` | 56.1% | 928 | Secondary |
| 239 | [滑动窗口最大值](../problems/algorithms/0001-0499/0239_sliding-window-maximum.md) | Hard | `已刷` | 50.4% | 3622 | Secondary |
| 307 | [区域和检索 - 数组可修改](../problems/algorithms/0001-0499/0307_range-sum-query-mutable.md) | Medium | `未刷` | 54.5% | 805 | Primary |
| 715 | [Range 模块](../problems/algorithms/0500-0999/0715_range-module.md) | Hard | `未刷` | 55.0% | 305 | Secondary |
| 729 | [我的日程安排表 I](../problems/algorithms/0500-0999/0729_my-calendar-i.md) | Medium | `未刷` | 59.6% | 348 | Secondary |
| 731 | [我的日程安排表 II](../problems/algorithms/0500-0999/0731_my-calendar-ii.md) | Medium | `未刷` | 64.8% | 284 | Secondary |
| 732 | [我的日程安排表 III](../problems/algorithms/0500-0999/0732_my-calendar-iii.md) | Hard | `未刷` | 72.9% | 265 | Secondary |
| 850 | [矩形面积 II](../problems/algorithms/0500-0999/0850_rectangle-area-ii.md) | Hard | `未刷` | 63.2% | 299 | Secondary |
| 1622 | [奇妙序列](../problems/algorithms/1500-1999/1622_fancy-sequence.md) | Hard | `已刷` | 29.7% | 117 | Primary |
| 1687 | [从仓库到码头运输箱子](../problems/algorithms/1500-1999/1687_delivering-boxes-from-storage-to-ports.md) | Hard | `已刷` | 57.1% | 165 | Secondary |
| 2080 | [区间内查询数字的频率](../problems/algorithms/2000-2499/2080_range-frequency-queries.md) | Medium | `已刷` | 45.2% | 152 | Secondary |
| 2276 | [统计区间中的整数数目](../problems/algorithms/2000-2499/2276_count-integers-in-intervals.md) | Hard | `已刷` | 49.7% | 113 | Secondary |
| 2424 | [最长上传前缀](../problems/algorithms/2000-2499/2424_longest-uploaded-prefix.md) | Medium | `已刷` | 58.5% | 26 | Primary |
| 2569 | [更新数组后处理求和查询](../problems/algorithms/2500-2999/2569_handling-sum-queries-after-update.md) | Hard | `已刷` | 43.0% | 120 | Primary |
| 3117 | [划分数组得到最小的值之和](../problems/algorithms/3000-3499/3117_minimum-sum-of-values-by-dividing-array.md) | Hard | `新题2023+` | 47.3% | 43 | Secondary |
| 3161 | [物块放置查询](../problems/algorithms/3000-3499/3161_block-placement-queries.md) | Hard | `新题2023+` | 35.2% | 38 | Primary |
| 3165 | [不包含相邻元素的子序列的最大和](../problems/algorithms/3000-3499/3165_maximum-sum-of-subsequence-with-non-adjacent-elements.md) | Hard | `新题2023+` | 37.2% | 53 | Primary |
| 3171 | [找到按位或最接近 K 的子数组](../problems/algorithms/3000-3499/3171_find-subarray-with-bitwise-or-closest-to-k.md) | Hard | `新题2023+` | 45.4% | 67 | Secondary |
| 3187 | [数组中的峰值](../problems/algorithms/3000-3499/3187_peaks-in-array.md) | Hard | `新题2023+` | 31.8% | 19 | Primary |
| 3209 | [子数组按位与值为 K 的数目](../problems/algorithms/3000-3499/3209_number-of-subarrays-with-and-value-of-k.md) | Hard | `新题2023+` | 36.3% | 25 | Secondary |
| 3291 | [形成目标字符串需要的最少字符串数 I](../problems/algorithms/3000-3499/3291_minimum-number-of-valid-strings-to-form-target-i.md) | Medium | `新题2023+` | 39.4% | 48 | Secondary |
| 3292 | [形成目标字符串需要的最少字符串数 II](../problems/algorithms/3000-3499/3292_minimum-number-of-valid-strings-to-form-target-ii.md) | Hard | `新题2023+` | 56.8% | 38 | Secondary |
| 3410 | [删除所有值为某个元素后的最大子数组和](../problems/algorithms/3000-3499/3410_maximize-subarray-sum-after-removing-all-occurrences-of-one-element.md) | Hard | `新题2023+` | 41.5% | 9 | Secondary |
| 3420 | [统计 K 次操作以内得到非递减子数组的数目](../problems/algorithms/3000-3499/3420_count-non-decreasing-subarrays-after-k-operations.md) | Hard | `新题2023+` | 54.1% | 25 | Secondary |
| 3454 | [分割正方形 II](../problems/algorithms/3000-3499/3454_separate-squares-ii.md) | Hard | `新题2023+` | 61.2% | 24 | Secondary |
| 3477 | [水果成篮 II](../problems/algorithms/3000-3499/3477_fruits-into-baskets-ii.md) | Easy | `新题2023+` | 73.1% | 24 | Primary |
| 3480 | [删除一个冲突对后最大子数组数目](../problems/algorithms/3000-3499/3480_maximize-subarrays-after-removing-one-conflicting-pair.md) | Hard | `新题2023+` | 65.3% | 34 | Secondary |
| 3501 | [操作后最大活跃区段数 II](../problems/algorithms/3500-3999/3501_maximize-active-section-with-trade-ii.md) | Hard | `新题2023+` | 62.6% | 13 | Primary |
| 3525 | [求出数组的 X 值 II](../problems/algorithms/3500-3999/3525_find-x-value-of-array-ii.md) | Hard | `新题2023+` | 62.9% | 26 | Primary |
| 3569 | [分割数组后不同质数的最大数目](../problems/algorithms/3500-3999/3569_maximize-count-of-distinct-primes-after-split.md) | Hard | `新题2023+` | 46.6% | 5 | Secondary |
| 3605 | [数组的最小稳定性因子](../problems/algorithms/3500-3999/3605_minimum-stability-factor-of-array.md) | Hard | `新题2023+` | 45.0% | 2 | Primary |
| 3624 | [位计数深度为 K 的整数数目 II](../problems/algorithms/3500-3999/3624_number-of-integers-with-popcount-depth-equal-to-k-ii.md) | Hard | `新题2023+` | 51.0% | 11 | Primary |
| 3691 | [最大子数组总值 II](../problems/algorithms/3500-3999/3691_maximum-total-subarray-value-ii.md) | Hard | `新题2023+` | 51.7% | 39 | Primary |
| 3719 | [最长平衡子数组 I](../problems/algorithms/3500-3999/3719_longest-balanced-subarray-i.md) | Medium | `新题2023+` | 59.9% | 25 | Secondary |
| 3721 | [最长平衡子数组 II](../problems/algorithms/3500-3999/3721_longest-balanced-subarray-ii.md) | Hard | `新题2023+` | 53.0% | 29 | Secondary |
| 3737 | [统计主要元素子数组数目 I](../problems/algorithms/3500-3999/3737_count-subarrays-with-majority-element-i.md) | Medium | `新题2023+` | 78.6% | 19 | Secondary |
| 3739 | [统计主要元素子数组数目 II](../problems/algorithms/3500-3999/3739_count-subarrays-with-majority-element-ii.md) | Hard | `新题2023+` | 73.0% | 27 | Secondary |
| 3768 | [固定长度子数组中的最小逆序对数目](../problems/algorithms/3500-3999/3768_minimum-inversion-count-in-subarrays-of-fixed-length.md) | Hard | `新题2023+` | 55.3% | 2 | Secondary |
| 3777 | [使子字符串变交替的最少删除次数](../problems/algorithms/3500-3999/3777_minimum-deletions-to-make-alternating-substring.md) | Hard | `新题2023+` | 55.4% | 8 | Primary |
| 3901 | [好子序列查询](../problems/algorithms/3500-3999/3901_good-subsequence-queries.md) | Hard | `新题2023+` | 41.1% | 5 | Secondary |
| 3915 | [距离至少为 K 的交替子序列的最大和](../problems/algorithms/3500-3999/3915_maximum-sum-of-alternating-subsequence-with-distance-at-least-k.md) | Hard | `新题2023+` | 52.2% | 0 | Primary |
| 4017 | [数组中的峰值 II](../problems/algorithms/4000-4499/4017_peaks-in-array-ii.md) | Hard | `新题2023+` | 64.3% | 1 | Primary |
| 4128 | [查询子数组加权和](../problems/algorithms/4000-4499/4128_weighted-range-sum-queries.md) | Hard | `新题2023+` | 65.0% | 2 | Primary |
| LCP 09 | [最小跳跃次数](../problems/cn_special/LCP/LCP_09_zui-xiao-tiao-yue-ci-shu.md) | Hard | `未刷` | 32.9% | 104 | Primary |
| LCP 27 | [黑盒光线反射](../problems/cn_special/LCP/LCP_27_IQvJ9i.md) | Hard | `未刷` | 36.3% | 22 | Primary |
| LCP 52 | [二叉搜索树染色](../problems/cn_special/LCP/LCP_52_QO5KpG.md) | Medium | `未刷` | 31.9% | 35 | Primary |
| LCR 058 | [我的日程安排表 I](../problems/cn_special/LCR/LCR_058_fi9suh.md) | Medium | `未刷` | 61.1% | 71 | Secondary |

### offline_queries_mo_and_coordinate_compression

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 1521 | [找到最接近目标值的函数值](../problems/algorithms/1500-1999/1521_find-a-value-of-a-mysterious-function-closest-to-target.md) | Hard | `已刷` | 50.4% | 78 | Secondary |
