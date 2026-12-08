# D01 — 实时流式信号处理、SWAG 双栈与滑窗原语

[Taxonomy index](README.md)

## Domain Engineering Rationale & Project Mapping

把在线信号压缩成可增删的窗口状态；利用结合律、单调性或有序结构控制延迟与内存。

- `Wearable IMU Micro-Gesture (Sliding Twist / SWAG)`
- `AR Glasses Streaming Gesture TCN`
- `Multi-Channel EMG Envelope`
- `Wearable PPG Heart-Rate Filtering`

## Subpattern Summary

| Subpattern | Primary | Secondary | Solved | New & unsolved |
| --- | --- | --- | --- | --- |
| `swag_semigroup_and_bitwise_window` | 27 | 6 | 8 | 22 |
| `monotonic_deque_and_stack` | 69 | 12 | 37 | 20 |
| `sliding_median_and_top_k` | 18 | 2 | 10 | 4 |
| `variable_sliding_window_and_two_pointers` | 133 | 39 | 73 | 63 |
| `prefix_sum_and_subarray_constraints` | 186 | 50 | 97 | 104 |
| `streaming_stats_and_sampling` | 10 | 1 | 6 | 1 |

## Top 25 Post-2023 Unsolved Gems

214 in this domain (front-end numeric ID > 2750).

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 3171 | [找到按位或最接近 K 的子数组](../problems/algorithms/3000-3499/3171_find-subarray-with-bitwise-or-closest-to-k.md) | Hard | `新题2023+` | 45.4% | 67 | Primary |
| 3117 | [划分数组得到最小的值之和](../problems/algorithms/3000-3499/3117_minimum-sum-of-values-by-dividing-array.md) | Hard | `新题2023+` | 47.3% | 43 | Primary |
| 3578 | [统计极差最大为 K 的分割方式数](../problems/algorithms/3500-3999/3578_count-partitions-with-max-min-difference-at-most-k.md) | Medium | `新题2023+` | 57.4% | 61 | Primary |
| 3097 | [或值至少为 K 的最短子数组 II](../problems/algorithms/3000-3499/3097_shortest-subarray-with-or-at-least-k-ii.md) | Medium | `新题2023+` | 51.8% | 55 | Primary |
| 3095 | [或值至少为 K 的最短子数组 I](../problems/algorithms/3000-3499/3095_shortest-subarray-with-or-at-least-k-i.md) | Easy | `新题2023+` | 59.2% | 43 | Primary |
| 3411 | [最长乘积等价子数组](../problems/algorithms/3000-3499/3411_maximum-subarray-with-equal-products.md) | Easy | `新题2023+` | 63.8% | 28 | Primary |
| 3209 | [子数组按位与值为 K 的数目](../problems/algorithms/3000-3499/3209_number-of-subarrays-with-and-value-of-k.md) | Hard | `新题2023+` | 36.3% | 25 | Primary |
| 2871 | [将数组分割成最多数目的子数组](../problems/algorithms/2500-2999/2871_split-array-into-maximum-number-of-subarrays.md) | Medium | `新题2023+` | 55.6% | 23 | Primary |
| 2935 | [找出强数对的最大异或值 II](../problems/algorithms/2500-2999/2935_maximum-strong-pair-xor-ii.md) | Hard | `新题2023+` | 43.3% | 20 | Primary |
| 3755 | [最大平衡异或子数组的长度](../problems/algorithms/3500-3999/3755_find-maximum-balanced-xor-subarray-length.md) | Medium | `新题2023+` | 52.6% | 16 | Primary |
| 3599 | [划分数组得到最小 XOR](../problems/algorithms/3500-3999/3599_partition-array-to-minimize-xor.md) | Medium | `新题2023+` | 57.2% | 14 | Primary |
| 2932 | [找出强数对的最大异或值 I](../problems/algorithms/2500-2999/2932_maximum-strong-pair-xor-i.md) | Easy | `新题2023+` | 76.5% | 11 | Primary |
| 3589 | [计数质数间隔平衡子数组](../problems/algorithms/3500-3999/3589_count-prime-gap-balanced-subarrays.md) | Medium | `新题2023+` | 48.6% | 8 | Primary |
| 3845 | [最大子数组异或值](../problems/algorithms/3500-3999/3845_maximum-subarray-xor-with-bounded-range.md) | Hard | `新题2023+` | 52.6% | 8 | Primary |
| 3878 | [统计好子数组](../problems/algorithms/3500-3999/3878_count-good-subarrays.md) | Hard | `新题2023+` | 42.5% | 6 | Primary |
| 3674 | [数组元素相等的最小操作次数](../problems/algorithms/3500-3999/3674_minimum-operations-to-equalize-array.md) | Easy | `新题2023+` | 75.9% | 5 | Primary |
| 3321 | [计算子数组的 x-sum II](../problems/algorithms/3000-3499/3321_find-x-sum-of-all-k-long-subarrays-ii.md) | Hard | `新题2023+` | 44.0% | 44 | Primary |
| 3013 | [将数组分成最小总代价的子数组 II](../problems/algorithms/3000-3499/3013_divide-an-array-into-subarrays-with-minimum-cost-ii.md) | Hard | `新题2023+` | 53.1% | 38 | Primary |
| 3318 | [计算子数组的 x-sum I](../problems/algorithms/3000-3499/3318_find-x-sum-of-all-k-long-subarrays-i.md) | Easy | `新题2023+` | 71.5% | 27 | Primary |
| 4111 | [统计一致子数组数目 I](../problems/algorithms/4000-4499/4111_count-consistent-subarrays-i.md) | Easy | `新题2023+` | 75.6% | 3 | Primary |
| 2982 | [找出出现至少三次的最长特殊子字符串 II](../problems/algorithms/2500-2999/2982_find-longest-special-substring-that-occurs-thrice-ii.md) | Medium | `新题2023+` | 51.9% | 63 | Primary |
| 4114 | [统计一致子数组数目 II](../problems/algorithms/4000-4499/4114_count-consistent-subarrays-ii.md) | Hard | `新题2023+` | 50.4% | 2 | Primary |
| 2981 | [找出出现至少三次的最长特殊子字符串 I](../problems/algorithms/2500-2999/2981_find-longest-special-substring-that-occurs-thrice-i.md) | Medium | `新题2023+` | 58.8% | 55 | Primary |
| 3743 | [循环划分的最大得分](../problems/algorithms/3500-3999/3743_maximize-cyclic-partition-score.md) | Hard | `新题2023+` | 31.4% | 12 | Primary |
| 2958 | [最多 K 个重复元素的最长子数组](../problems/algorithms/2500-2999/2958_length-of-longest-subarray-with-at-most-k-frequency.md) | Medium | `新题2023+` | 67.1% | 80 | Primary |

## Canonical Classics

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 480 | [滑动窗口中位数](../problems/algorithms/0001-0499/0480_sliding-window-median.md) | Hard | `未刷` | 40.9% | 544 | Primary |
| 295 | [数据流的中位数](../problems/algorithms/0001-0499/0295_find-median-from-data-stream.md) | Hard | `已刷` | 60.1% | 1313 | Primary |
| 703 | [数据流中的第 K 大元素](../problems/algorithms/0500-0999/0703_kth-largest-element-in-a-stream.md) | Easy | `未刷` | 53.7% | 542 | Primary |
| LCR 160 | [数据流中的中位数](../problems/cn_special/LCR/LCR_160_shu-ju-liu-zhong-de-zhong-wei-shu-lcof.md) | Hard | `未刷` | 58.2% | 484 | Primary |
| LCR 059 | [数据流中的第 K 大元素](../problems/cn_special/LCR/LCR_059_jBjn9C.md) | Easy | `未刷` | 62.3% | 65 | Primary |
| 面试题 17.20 | [连续中值](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_17_20_continuous-median-lcci.md) | Hard | `未刷` | 59.9% | 42 | Primary |
| 898 | [子数组按位或操作](../problems/algorithms/0500-0999/0898_bitwise-ors-of-subarrays.md) | Medium | `未刷` | 44.9% | 174 | Primary |
| 2411 | [按位或最大的最小子数组长度](../problems/algorithms/2000-2499/2411_smallest-subarrays-with-maximum-bitwise-or.md) | Medium | `已刷` | 54.9% | 83 | Primary |
| 2401 | [最长优雅子数组](../problems/algorithms/2000-2499/2401_longest-nice-subarray.md) | Medium | `已刷` | 58.4% | 103 | Primary |
| 3171 | [找到按位或最接近 K 的子数组](../problems/algorithms/3000-3499/3171_find-subarray-with-bitwise-or-closest-to-k.md) | Hard | `新题2023+` | 45.4% | 67 | Primary |
| 2419 | [按位与最大的最长子数组](../problems/algorithms/2000-2499/2419_longest-subarray-with-maximum-bitwise-and.md) | Medium | `已刷` | 51.6% | 52 | Primary |
| 3117 | [划分数组得到最小的值之和](../problems/algorithms/3000-3499/3117_minimum-sum-of-values-by-dividing-array.md) | Hard | `新题2023+` | 47.3% | 43 | Primary |
| 1825 | [求出 MK 平均值](../problems/algorithms/1500-1999/1825_finding-mk-average.md) | Hard | `已刷` | 43.4% | 112 | Primary |
| 2102 | [序列顺序查询](../problems/algorithms/2000-2499/2102_sequentially-ordinal-rank-tracker.md) | Hard | `已刷` | 58.2% | 37 | Primary |
| 1521 | [找到最接近目标值的函数值](../problems/algorithms/1500-1999/1521_find-a-value-of-a-mysterious-function-closest-to-target.md) | Hard | `已刷` | 50.4% | 78 | Primary |
| 3578 | [统计极差最大为 K 的分割方式数](../problems/algorithms/3500-3999/3578_count-partitions-with-max-min-difference-at-most-k.md) | Medium | `新题2023+` | 57.4% | 61 | Primary |
| 3097 | [或值至少为 K 的最短子数组 II](../problems/algorithms/3000-3499/3097_shortest-subarray-with-or-at-least-k-ii.md) | Medium | `新题2023+` | 51.8% | 55 | Primary |
| 3095 | [或值至少为 K 的最短子数组 I](../problems/algorithms/3000-3499/3095_shortest-subarray-with-or-at-least-k-i.md) | Easy | `新题2023+` | 59.2% | 43 | Primary |
| 3411 | [最长乘积等价子数组](../problems/algorithms/3000-3499/3411_maximum-subarray-with-equal-products.md) | Easy | `新题2023+` | 63.8% | 28 | Primary |
| 3209 | [子数组按位与值为 K 的数目](../problems/algorithms/3000-3499/3209_number-of-subarrays-with-and-value-of-k.md) | Hard | `新题2023+` | 36.3% | 25 | Primary |
| 2871 | [将数组分割成最多数目的子数组](../problems/algorithms/2500-2999/2871_split-array-into-maximum-number-of-subarrays.md) | Medium | `新题2023+` | 55.6% | 23 | Primary |
| 2935 | [找出强数对的最大异或值 II](../problems/algorithms/2500-2999/2935_maximum-strong-pair-xor-ii.md) | Hard | `新题2023+` | 43.3% | 20 | Primary |
| 3755 | [最大平衡异或子数组的长度](../problems/algorithms/3500-3999/3755_find-maximum-balanced-xor-subarray-length.md) | Medium | `新题2023+` | 52.6% | 16 | Primary |
| 3599 | [划分数组得到最小 XOR](../problems/algorithms/3500-3999/3599_partition-array-to-minimize-xor.md) | Medium | `新题2023+` | 57.2% | 14 | Primary |
| 2932 | [找出强数对的最大异或值 I](../problems/algorithms/2500-2999/2932_maximum-strong-pair-xor-i.md) | Easy | `新题2023+` | 76.5% | 11 | Primary |

## Complete Problem Index

### swag_semigroup_and_bitwise_window

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 201 | [数字范围按位与](../problems/algorithms/0001-0499/0201_bitwise-and-of-numbers-range.md) | Medium | `已刷` | 56.7% | 603 | Secondary |
| 421 | [数组中两个数的最大异或值](../problems/algorithms/0001-0499/0421_maximum-xor-of-two-numbers-in-an-array.md) | Medium | `未刷` | 58.9% | 752 | Secondary |
| 898 | [子数组按位或操作](../problems/algorithms/0500-0999/0898_bitwise-ors-of-subarrays.md) | Medium | `未刷` | 44.9% | 174 | Primary |
| 1521 | [找到最接近目标值的函数值](../problems/algorithms/1500-1999/1521_find-a-value-of-a-mysterious-function-closest-to-target.md) | Hard | `已刷` | 50.4% | 78 | Primary |
| 1707 | [与数组中元素的最大异或值](../problems/algorithms/1500-1999/1707_maximum-xor-with-an-element-from-array.md) | Hard | `已刷` | 51.7% | 161 | Secondary |
| 2044 | [统计按位或能得到最大值的子集数目](../problems/algorithms/2000-2499/2044_count-number-of-maximum-bitwise-or-subsets.md) | Medium | `已刷` | 83.6% | 180 | Secondary |
| 2401 | [最长优雅子数组](../problems/algorithms/2000-2499/2401_longest-nice-subarray.md) | Medium | `已刷` | 58.4% | 103 | Primary |
| 2411 | [按位或最大的最小子数组长度](../problems/algorithms/2000-2499/2411_smallest-subarrays-with-maximum-bitwise-or.md) | Medium | `已刷` | 54.9% | 83 | Primary |
| 2419 | [按位与最大的最长子数组](../problems/algorithms/2000-2499/2419_longest-subarray-with-maximum-bitwise-and.md) | Medium | `已刷` | 51.6% | 52 | Primary |
| 2447 | [最大公因数等于 K 的子数组数目](../problems/algorithms/2000-2499/2447_number-of-subarrays-with-gcd-equal-to-k.md) | Medium | `已刷` | 46.9% | 52 | Secondary |
| 2871 | [将数组分割成最多数目的子数组](../problems/algorithms/2500-2999/2871_split-array-into-maximum-number-of-subarrays.md) | Medium | `新题2023+` | 55.6% | 23 | Primary |
| 2932 | [找出强数对的最大异或值 I](../problems/algorithms/2500-2999/2932_maximum-strong-pair-xor-i.md) | Easy | `新题2023+` | 76.5% | 11 | Primary |
| 2935 | [找出强数对的最大异或值 II](../problems/algorithms/2500-2999/2935_maximum-strong-pair-xor-ii.md) | Hard | `新题2023+` | 43.3% | 20 | Primary |
| 3095 | [或值至少为 K 的最短子数组 I](../problems/algorithms/3000-3499/3095_shortest-subarray-with-or-at-least-k-i.md) | Easy | `新题2023+` | 59.2% | 43 | Primary |
| 3097 | [或值至少为 K 的最短子数组 II](../problems/algorithms/3000-3499/3097_shortest-subarray-with-or-at-least-k-ii.md) | Medium | `新题2023+` | 51.8% | 55 | Primary |
| 3117 | [划分数组得到最小的值之和](../problems/algorithms/3000-3499/3117_minimum-sum-of-values-by-dividing-array.md) | Hard | `新题2023+` | 47.3% | 43 | Primary |
| 3171 | [找到按位或最接近 K 的子数组](../problems/algorithms/3000-3499/3171_find-subarray-with-bitwise-or-closest-to-k.md) | Hard | `新题2023+` | 45.4% | 67 | Primary |
| 3209 | [子数组按位与值为 K 的数目](../problems/algorithms/3000-3499/3209_number-of-subarrays-with-and-value-of-k.md) | Hard | `新题2023+` | 36.3% | 25 | Primary |
| 3287 | [求出数组中最大序列值](../problems/algorithms/3000-3499/3287_find-the-maximum-sequence-value-of-array.md) | Hard | `新题2023+` | 66.6% | 52 | Secondary |
| 3411 | [最长乘积等价子数组](../problems/algorithms/3000-3499/3411_maximum-subarray-with-equal-products.md) | Easy | `新题2023+` | 63.8% | 28 | Primary |
| 3574 | [最大子数组 GCD 分数](../problems/algorithms/3500-3999/3574_maximize-subarray-gcd-score.md) | Hard | `新题2023+` | 46.6% | 2 | Primary |
| 3578 | [统计极差最大为 K 的分割方式数](../problems/algorithms/3500-3999/3578_count-partitions-with-max-min-difference-at-most-k.md) | Medium | `新题2023+` | 57.4% | 61 | Primary |
| 3589 | [计数质数间隔平衡子数组](../problems/algorithms/3500-3999/3589_count-prime-gap-balanced-subarrays.md) | Medium | `新题2023+` | 48.6% | 8 | Primary |
| 3599 | [划分数组得到最小 XOR](../problems/algorithms/3500-3999/3599_partition-array-to-minimize-xor.md) | Medium | `新题2023+` | 57.2% | 14 | Primary |
| 3674 | [数组元素相等的最小操作次数](../problems/algorithms/3500-3999/3674_minimum-operations-to-equalize-array.md) | Easy | `新题2023+` | 75.9% | 5 | Primary |
| 3743 | [循环划分的最大得分](../problems/algorithms/3500-3999/3743_maximize-cyclic-partition-score.md) | Hard | `新题2023+` | 31.4% | 12 | Primary |
| 3755 | [最大平衡异或子数组的长度](../problems/algorithms/3500-3999/3755_find-maximum-balanced-xor-subarray-length.md) | Medium | `新题2023+` | 52.6% | 16 | Primary |
| 3845 | [最大子数组异或值](../problems/algorithms/3500-3999/3845_maximum-subarray-xor-with-bounded-range.md) | Hard | `新题2023+` | 52.6% | 8 | Primary |
| 3878 | [统计好子数组](../problems/algorithms/3500-3999/3878_count-good-subarrays.md) | Hard | `新题2023+` | 42.5% | 6 | Primary |
| 4111 | [统计一致子数组数目 I](../problems/algorithms/4000-4499/4111_count-consistent-subarrays-i.md) | Easy | `新题2023+` | 75.6% | 3 | Primary |
| 4114 | [统计一致子数组数目 II](../problems/algorithms/4000-4499/4114_count-consistent-subarrays-ii.md) | Hard | `新题2023+` | 50.4% | 2 | Primary |
| 4119 | [有效整数中最少置位数目](../problems/algorithms/4000-4499/4119_minimum-set-bits-in-a-valid-integer.md) | Hard | `新题2023+` | 56.8% | 1 | Primary |
| LCP 14 | [切分数组](../problems/cn_special/LCP/LCP_14_qie-fen-shu-zu.md) | Hard | `未刷` | 26.7% | 66 | Primary |

### monotonic_deque_and_stack

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 42 | [接雨水](../problems/algorithms/0001-0499/0042_trapping-rain-water.md) | Hard | `已刷` | 66.2% | 6500 | Primary |
| 84 | [柱状图中最大的矩形](../problems/algorithms/0001-0499/0084_largest-rectangle-in-histogram.md) | Hard | `已刷` | 50.2% | 3231 | Primary |
| 85 | [最大矩形](../problems/algorithms/0001-0499/0085_maximal-rectangle.md) | Hard | `已刷` | 57.1% | 1863 | Secondary |
| 239 | [滑动窗口最大值](../problems/algorithms/0001-0499/0239_sliding-window-maximum.md) | Hard | `已刷` | 50.4% | 3622 | Primary |
| 316 | [去除重复字母](../problems/algorithms/0001-0499/0316_remove-duplicate-letters.md) | Medium | `已刷` | 50.7% | 1208 | Primary |
| 321 | [拼接最大数](../problems/algorithms/0001-0499/0321_create-maximum-number.md) | Hard | `已刷` | 43.4% | 635 | Primary |
| 402 | [移掉 K 位数字](../problems/algorithms/0001-0499/0402_remove-k-digits.md) | Medium | `未刷` | 33.2% | 1188 | Primary |
| 456 | [132 模式](../problems/algorithms/0001-0499/0456_132-pattern.md) | Medium | `未刷` | 37.2% | 960 | Primary |
| 496 | [下一个更大元素 I](../problems/algorithms/0001-0499/0496_next-greater-element-i.md) | Easy | `已刷` | 72.6% | 1346 | Primary |
| 503 | [下一个更大元素 II](../problems/algorithms/0500-0999/0503_next-greater-element-ii.md) | Medium | `未刷` | 69.3% | 1128 | Primary |
| 556 | [下一个更大元素 III](../problems/algorithms/0500-0999/0556_next-greater-element-iii.md) | Medium | `未刷` | 37.1% | 388 | Primary |
| 654 | [最大二叉树](../problems/algorithms/0500-0999/0654_maximum-binary-tree.md) | Medium | `未刷` | 82.2% | 909 | Primary |
| 739 | [每日温度](../problems/algorithms/0500-0999/0739_daily-temperatures.md) | Medium | `未刷` | 69.7% | 2238 | Primary |
| 768 | [最多能完成排序的块 II](../problems/algorithms/0500-0999/0768_max-chunks-to-make-sorted-ii.md) | Hard | `未刷` | 57.6% | 343 | Primary |
| 769 | [最多能完成排序的块](../problems/algorithms/0500-0999/0769_max-chunks-to-make-sorted.md) | Medium | `未刷` | 59.6% | 437 | Primary |
| 853 | [车队](../problems/algorithms/0500-0999/0853_car-fleet.md) | Medium | `未刷` | 47.7% | 264 | Primary |
| 901 | [股票价格跨度](../problems/algorithms/0500-0999/0901_online-stock-span.md) | Medium | `未刷` | 64.5% | 532 | Primary |
| 907 | [子数组的最小值之和](../problems/algorithms/0500-0999/0907_sum-of-subarray-minimums.md) | Medium | `未刷` | 41.0% | 924 | Primary |
| 918 | [环形子数组的最大和](../problems/algorithms/0500-0999/0918_maximum-sum-circular-subarray.md) | Medium | `未刷` | 47.2% | 917 | Primary |
| 962 | [最大宽度坡](../problems/algorithms/0500-0999/0962_maximum-width-ramp.md) | Medium | `未刷` | 52.8% | 345 | Primary |
| 975 | [奇偶跳](../problems/algorithms/0500-0999/0975_odd-even-jump.md) | Hard | `未刷` | 51.0% | 199 | Primary |
| 1008 | [前序遍历构造二叉搜索树](../problems/algorithms/1000-1499/1008_construct-binary-search-tree-from-preorder-traversal.md) | Medium | `未刷` | 72.3% | 331 | Primary |
| 1019 | [链表中的下一个更大节点](../problems/algorithms/1000-1499/1019_next-greater-node-in-linked-list.md) | Medium | `未刷` | 67.3% | 387 | Primary |
| 1081 | [不同字符的最小子序列](../problems/algorithms/1000-1499/1081_smallest-subsequence-of-distinct-characters.md) | Medium | `已刷` | 61.6% | 249 | Primary |
| 1124 | [表现良好的最长时间段](../problems/algorithms/1000-1499/1124_longest-well-performing-interval.md) | Medium | `已刷` | 42.4% | 599 | Secondary |
| 1130 | [叶值的最小代价生成树](../problems/algorithms/1000-1499/1130_minimum-cost-tree-from-leaf-values.md) | Medium | `已刷` | 71.6% | 436 | Primary |
| 1425 | [带限制的子序列和](../problems/algorithms/1000-1499/1425_constrained-subsequence-sum.md) | Hard | `已刷` | 50.3% | 153 | Primary |
| 1475 | [商品折扣后的最终价格](../problems/algorithms/1000-1499/1475_final-prices-with-a-special-discount-in-a-shop.md) | Easy | `已刷` | 75.6% | 286 | Primary |
| 1499 | [满足不等式的最大值](../problems/algorithms/1000-1499/1499_max-value-of-equation.md) | Hard | `已刷` | 49.1% | 197 | Primary |
| 1504 | [统计全 1 子矩形](../problems/algorithms/1500-1999/1504_count-submatrices-with-all-ones.md) | Medium | `已刷` | 69.8% | 281 | Secondary |
| 1526 | [形成目标数组的子数组最少增加次数](../problems/algorithms/1500-1999/1526_minimum-number-of-increments-on-subarrays-to-form-a-target-array.md) | Hard | `已刷` | 73.8% | 132 | Primary |
| 1673 | [找出最具竞争力的子序列](../problems/algorithms/1500-1999/1673_find-the-most-competitive-subsequence.md) | Medium | `已刷` | 51.6% | 201 | Primary |
| 1687 | [从仓库到码头运输箱子](../problems/algorithms/1500-1999/1687_delivering-boxes-from-storage-to-ports.md) | Hard | `已刷` | 57.1% | 165 | Primary |
| 1696 | [跳跃游戏 VI](../problems/algorithms/1500-1999/1696_jump-game-vi.md) | Medium | `已刷` | 44.8% | 262 | Primary |
| 1776 | [车队 II](../problems/algorithms/1500-1999/1776_car-fleet-ii.md) | Hard | `已刷` | 54.2% | 94 | Primary |
| 1793 | [好子数组的最大分数](../problems/algorithms/1500-1999/1793_maximum-score-of-a-good-subarray.md) | Hard | `已刷` | 57.1% | 191 | Primary |
| 1856 | [子数组最小乘积的最大值](../problems/algorithms/1500-1999/1856_maximum-subarray-min-product.md) | Medium | `已刷` | 40.2% | 156 | Primary |
| 1944 | [队列中可以看到的人数](../problems/algorithms/1500-1999/1944_number-of-visible-people-in-a-queue.md) | Hard | `已刷` | 69.9% | 186 | Primary |
| 1996 | [游戏中弱角色的数量](../problems/algorithms/1500-1999/1996_the-number-of-weak-characters-in-the-game.md) | Medium | `已刷` | 42.3% | 213 | Primary |
| 2030 | [含特定字母的最小子序列](../problems/algorithms/2000-2499/2030_smallest-k-length-subsequence-with-occurrences-of-a-letter.md) | Hard | `已刷` | 38.9% | 45 | Primary |
| 2048 | [下一个更大的数值平衡数](../problems/algorithms/2000-2499/2048_next-greater-numerically-balanced-number.md) | Medium | `已刷` | 60.7% | 98 | Secondary |
| 2071 | [你可以安排的最多任务数目](../problems/algorithms/2000-2499/2071_maximum-number-of-tasks-you-can-assign.md) | Hard | `已刷` | 43.3% | 176 | Secondary |
| 2104 | [子数组范围和](../problems/algorithms/2000-2499/2104_sum-of-subarray-ranges.md) | Medium | `已刷` | 64.0% | 348 | Primary |
| 2281 | [巫师的总力量和](../problems/algorithms/2000-2499/2281_sum-of-total-strength-of-wizards.md) | Hard | `已刷` | 31.5% | 140 | Primary |
| 2289 | [使数组按非递减顺序排列](../problems/algorithms/2000-2499/2289_steps-to-make-array-non-decreasing.md) | Medium | `已刷` | 27.0% | 172 | Primary |
| 2334 | [元素值大于变化阈值的子数组](../problems/algorithms/2000-2499/2334_subarray-with-elements-greater-than-varying-threshold.md) | Hard | `已刷` | 49.7% | 48 | Primary |
| 2398 | [预算内的最多机器人数目](../problems/algorithms/2000-2499/2398_maximum-number-of-robots-within-budget.md) | Hard | `已刷` | 45.3% | 94 | Primary |
| 2407 | [最长递增子序列 II](../problems/algorithms/2000-2499/2407_longest-increasing-subsequence-ii.md) | Hard | `已刷` | 33.7% | 107 | Secondary |
| 2444 | [统计定界子数组的数目](../problems/algorithms/2000-2499/2444_count-subarrays-with-fixed-bounds.md) | Hard | `已刷` | 59.4% | 168 | Primary |
| 2454 | [下一个更大元素 IV](../problems/algorithms/2000-2499/2454_next-greater-element-iv.md) | Hard | `已刷` | 55.0% | 161 | Primary |
| 2487 | [从链表中移除节点](../problems/algorithms/2000-2499/2487_remove-nodes-from-linked-list.md) | Medium | `已刷` | 75.5% | 161 | Primary |
| 2617 | [网格图中最少访问的格子数](../problems/algorithms/2500-2999/2617_minimum-number-of-visited-cells-in-a-grid.md) | Hard | `已刷` | 37.0% | 82 | Secondary |
| 2736 | [最大和查询](../problems/algorithms/2500-2999/2736_maximum-sum-queries.md) | Hard | `已刷` | 52.1% | 131 | Primary |
| 2818 | [操作使得分最大](../problems/algorithms/2500-2999/2818_apply-operations-to-maximize-score.md) | Hard | `新题2023+` | 46.3% | 51 | Secondary |
| 2865 | [美丽塔 I](../problems/algorithms/2500-2999/2865_beautiful-towers-i.md) | Medium | `新题2023+` | 59.2% | 84 | Primary |
| 2866 | [美丽塔 II](../problems/algorithms/2500-2999/2866_beautiful-towers-ii.md) | Medium | `新题2023+` | 47.2% | 160 | Primary |
| 2940 | [找到 Alice 和 Bob 可以相遇的建筑](../problems/algorithms/2500-2999/2940_find-building-where-alice-and-bob-can-meet.md) | Hard | `新题2023+` | 53.2% | 64 | Primary |
| 2944 | [购买水果需要的最少金币数](../problems/algorithms/2500-2999/2944_minimum-number-of-coins-for-fruits.md) | Medium | `新题2023+` | 70.8% | 80 | Primary |
| 3113 | [边界元素是最大值的子数组数目](../problems/algorithms/3000-3499/3113_find-the-number-of-subarrays-where-boundary-elements-are-maximum.md) | Hard | `新题2023+` | 50.0% | 26 | Primary |
| 3229 | [使数组等于目标数组所需的最少操作次数](../problems/algorithms/3000-3499/3229_minimum-operations-to-make-array-equal-to-target.md) | Hard | `新题2023+` | 36.1% | 22 | Secondary |
| 3420 | [统计 K 次操作以内得到非递减子数组的数目](../problems/algorithms/3000-3499/3420_count-non-decreasing-subarrays-after-k-operations.md) | Hard | `新题2023+` | 54.1% | 25 | Primary |
| 3430 | [最多 K 个元素的子数组的最值之和](../problems/algorithms/3000-3499/3430_maximum-and-minimum-sums-of-at-most-size-k-subarrays.md) | Hard | `新题2023+` | 41.3% | 12 | Primary |
| 3523 | [非递减数组的最大长度](../problems/algorithms/3500-3999/3523_make-array-non-decreasing.md) | Medium | `新题2023+` | 64.9% | 9 | Primary |
| 3542 | [将所有元素变为 0 的最少操作次数](../problems/algorithms/3500-3999/3542_minimum-operations-to-convert-all-elements-to-zero.md) | Medium | `新题2023+` | 57.0% | 72 | Primary |
| 3638 | [平衡装运的最大数量](../problems/algorithms/3500-3999/3638_maximum-balanced-shipments.md) | Medium | `新题2023+` | 62.0% | 3 | Secondary |
| 3676 | [碗子数组的数目](../problems/algorithms/3500-3999/3676_count-bowl-subarrays.md) | Medium | `新题2023+` | 50.9% | 17 | Primary |
| 3816 | [删除重复字符后的字典序最小字符串](../problems/algorithms/3500-3999/3816_lexicographically-smallest-string-after-deleting-duplicate-characters.md) | Hard | `新题2023+` | 36.6% | 7 | Primary |
| 3826 | [最小分割分数](../problems/algorithms/3500-3999/3826_minimum-partition-score.md) | Hard | `新题2023+` | 47.0% | 5 | Secondary |
| 3835 | [开销小于等于 K 的子数组数目](../problems/algorithms/3500-3999/3835_count-subarrays-with-cost-less-than-or-equal-to-k.md) | Medium | `新题2023+` | 54.2% | 10 | Primary |
| 3956 | [M 个非重叠子数组最大和 I](../problems/algorithms/3500-3999/3956_maximum-sum-of-m-non-overlapping-subarrays-i.md) | Hard | `新题2023+` | 41.1% | 5 | Primary |
| 3957 | [M 个非重叠子数组最大和 II](../problems/algorithms/3500-3999/3957_maximum-sum-of-m-non-overlapping-subarrays-ii.md) | Hard | `新题2023+` | 38.8% | 0 | Primary |
| 4045 | [统计机器人组数](../problems/algorithms/4000-4499/4045_count-robot-groups.md) | Medium | `新题2023+` | 43.4% | 2 | Primary |
| 4055 | [统计影子数对 II](../problems/algorithms/4000-4499/4055_count-shadow-pairs-ii.md) | Hard | `新题2023+` | 54.1% | 1 | Primary |
| LCR 038 | [每日温度](../problems/cn_special/LCR/LCR_038_iIQa4I.md) | Medium | `未刷` | 74.7% | 112 | Primary |
| LCR 039 | [柱状图中最大的矩形](../problems/cn_special/LCR/LCR_039_0ynMMM.md) | Hard | `未刷` | 49.9% | 132 | Primary |
| LCR 040 | [最大矩形](../problems/cn_special/LCR/LCR_040_PLYXKQ.md) | Hard | `未刷` | 59.2% | 104 | Secondary |
| LCR 152 | [验证二叉搜索树的后序遍历序列](../problems/cn_special/LCR/LCR_152_er-cha-sou-suo-shu-de-hou-xu-bian-li-xu-lie-lcof.md) | Medium | `未刷` | 57.1% | 794 | Primary |
| LCR 184 | [设计自助结算系统](../problems/cn_special/LCR/LCR_184_dui-lie-de-zui-da-zhi-lcof.md) | Medium | `未刷` | 48.1% | 541 | Primary |
| 面试题 03.05 | [栈排序](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_03_05_sort-of-stacks-lcci.md) | Medium | `未刷` | 54.2% | 114 | Primary |
| 面试题 16.16 | [部分排序](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_16_16_sub-sort-lcci.md) | Medium | `未刷` | 46.2% | 137 | Primary |
| 面试题 17.21 | [直方图的水量](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_17_21_volume-of-histogram-lcci.md) | Hard | `未刷` | 63.6% | 295 | Primary |

### sliding_median_and_top_k

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 215 | [数组中的第K个最大元素](../problems/algorithms/0001-0499/0215_kth-largest-element-in-an-array.md) | Medium | `已刷` | 60.0% | 3105 | Secondary |
| 220 | [存在重复元素 III](../problems/algorithms/0001-0499/0220_contains-duplicate-iii.md) | Hard | `已刷` | 32.0% | 799 | Primary |
| 295 | [数据流的中位数](../problems/algorithms/0001-0499/0295_find-median-from-data-stream.md) | Hard | `已刷` | 60.1% | 1313 | Primary |
| 352 | [将数据流变为多个不相交区间](../problems/algorithms/0001-0499/0352_data-stream-as-disjoint-intervals.md) | Hard | `已刷` | 66.5% | 210 | Secondary |
| 480 | [滑动窗口中位数](../problems/algorithms/0001-0499/0480_sliding-window-median.md) | Hard | `未刷` | 40.9% | 544 | Primary |
| 703 | [数据流中的第 K 大元素](../problems/algorithms/0500-0999/0703_kth-largest-element-in-a-stream.md) | Easy | `未刷` | 53.7% | 542 | Primary |
| 1438 | [绝对差不超过限制的最长连续子数组](../problems/algorithms/1000-1499/1438_longest-continuous-subarray-with-absolute-diff-less-than-or-equal-to-limit.md) | Medium | `已刷` | 54.5% | 474 | Primary |
| 1825 | [求出 MK 平均值](../problems/algorithms/1500-1999/1825_finding-mk-average.md) | Hard | `已刷` | 43.4% | 112 | Primary |
| 2034 | [股票价格波动](../problems/algorithms/2000-2499/2034_stock-price-fluctuation.md) | Medium | `已刷` | 48.6% | 207 | Primary |
| 2102 | [序列顺序查询](../problems/algorithms/2000-2499/2102_sequentially-ordinal-rank-tracker.md) | Hard | `已刷` | 58.2% | 37 | Primary |
| 2653 | [滑动子数组的美丽值](../problems/algorithms/2500-2999/2653_sliding-subarray-beauty.md) | Medium | `已刷` | 47.9% | 113 | Primary |
| 2762 | [不间断子数组](../problems/algorithms/2500-2999/2762_continuous-subarrays.md) | Medium | `已刷` | 58.1% | 95 | Primary |
| 3013 | [将数组分成最小总代价的子数组 II](../problems/algorithms/3000-3499/3013_divide-an-array-into-subarrays-with-minimum-cost-ii.md) | Hard | `新题2023+` | 53.1% | 38 | Primary |
| 3134 | [找出唯一性数组的中位数](../problems/algorithms/3000-3499/3134_find-the-median-of-the-uniqueness-array.md) | Hard | `新题2023+` | 50.4% | 60 | Primary |
| 3318 | [计算子数组的 x-sum I](../problems/algorithms/3000-3499/3318_find-x-sum-of-all-k-long-subarrays-i.md) | Easy | `新题2023+` | 71.5% | 27 | Primary |
| 3321 | [计算子数组的 x-sum II](../problems/algorithms/3000-3499/3321_find-x-sum-of-all-k-long-subarrays-ii.md) | Hard | `新题2023+` | 44.0% | 44 | Primary |
| LCR 057 | [存在重复元素 III](../problems/cn_special/LCR/LCR_057_7WqeDu.md) | Medium | `未刷` | 34.0% | 101 | Primary |
| LCR 059 | [数据流中的第 K 大元素](../problems/cn_special/LCR/LCR_059_jBjn9C.md) | Easy | `未刷` | 62.3% | 65 | Primary |
| LCR 160 | [数据流中的中位数](../problems/cn_special/LCR/LCR_160_shu-ju-liu-zhong-de-zhong-wei-shu-lcof.md) | Hard | `未刷` | 58.2% | 484 | Primary |
| 面试题 17.20 | [连续中值](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_17_20_continuous-median-lcci.md) | Hard | `未刷` | 59.9% | 42 | Primary |

### variable_sliding_window_and_two_pointers

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 3 | [无重复字符的最长子串](../problems/algorithms/0001-0499/0003_longest-substring-without-repeating-characters.md) | Medium | `已刷` | 43.1% | 11733 | Primary |
| 5 | [最长回文子串](../problems/algorithms/0001-0499/0005_longest-palindromic-substring.md) | Medium | `已刷` | 41.4% | 8220 | Primary |
| 30 | [串联所有单词的子串](../problems/algorithms/0001-0499/0030_substring-with-concatenation-of-all-words.md) | Hard | `已刷` | 38.4% | 1370 | Primary |
| 32 | [最长有效括号](../problems/algorithms/0001-0499/0032_longest-valid-parentheses.md) | Hard | `已刷` | 43.2% | 2961 | Secondary |
| 76 | [最小覆盖子串](../problems/algorithms/0001-0499/0076_minimum-window-substring.md) | Hard | `已刷` | 49.8% | 3738 | Primary |
| 88 | [合并两个有序数组](../problems/algorithms/0001-0499/0088_merge-sorted-array.md) | Easy | `已刷` | 55.1% | 3074 | Secondary |
| 143 | [重排链表](../problems/algorithms/0001-0499/0143_reorder-list.md) | Medium | `已刷` | 68.0% | 1714 | Secondary |
| 187 | [重复的DNA序列](../problems/algorithms/0001-0499/0187_repeated-dna-sequences.md) | Medium | `已刷` | 55.7% | 638 | Secondary |
| 209 | [长度最小的子数组](../problems/algorithms/0001-0499/0209_minimum-size-subarray-sum.md) | Medium | `已刷` | 47.6% | 2768 | Primary |
| 219 | [存在重复元素 II](../problems/algorithms/0001-0499/0219_contains-duplicate-ii.md) | Easy | `已刷` | 51.4% | 888 | Primary |
| 395 | [至少有 K 个重复字符的最长子串](../problems/algorithms/0001-0499/0395_longest-substring-with-at-least-k-repeating-characters.md) | Medium | `未刷` | 53.3% | 1025 | Primary |
| 413 | [等差数列划分](../problems/algorithms/0001-0499/0413_arithmetic-slices.md) | Medium | `已刷` | 69.3% | 620 | Primary |
| 424 | [替换后的最长重复字符](../problems/algorithms/0001-0499/0424_longest-repeating-character-replacement.md) | Medium | `未刷` | 56.9% | 967 | Primary |
| 438 | [找到字符串中所有字母异位词](../problems/algorithms/0001-0499/0438_find-all-anagrams-in-a-string.md) | Medium | `已刷` | 54.6% | 2069 | Primary |
| 567 | [字符串的排列](../problems/algorithms/0500-0999/0567_permutation-in-string.md) | Medium | `未刷` | 46.8% | 1127 | Primary |
| 581 | [最短无序连续子数组](../problems/algorithms/0500-0999/0581_shortest-unsorted-continuous-subarray.md) | Medium | `未刷` | 43.4% | 1262 | Primary |
| 594 | [最长和谐子序列](../problems/algorithms/0500-0999/0594_longest-harmonious-subsequence.md) | Easy | `未刷` | 58.7% | 457 | Primary |
| 632 | [最小区间](../problems/algorithms/0500-0999/0632_smallest-range-covering-elements-from-k-lists.md) | Hard | `未刷` | 64.5% | 567 | Secondary |
| 643 | [子数组最大平均数 I](../problems/algorithms/0500-0999/0643_maximum-average-subarray-i.md) | Easy | `未刷` | 44.5% | 463 | Primary |
| 647 | [回文子串](../problems/algorithms/0500-0999/0647_palindromic-substrings.md) | Medium | `未刷` | 68.3% | 1535 | Secondary |
| 658 | [找到 K 个最接近的元素](../problems/algorithms/0500-0999/0658_find-k-closest-elements.md) | Medium | `未刷` | 49.0% | 684 | Primary |
| 674 | [最长连续递增序列](../problems/algorithms/0500-0999/0674_longest-continuous-increasing-subsequence.md) | Easy | `未刷` | 59.7% | 518 | Secondary |
| 697 | [数组的度](../problems/algorithms/0500-0999/0697_degree-of-an-array.md) | Easy | `未刷` | 59.4% | 539 | Secondary |
| 718 | [最长重复子数组](../problems/algorithms/0500-0999/0718_maximum-length-of-repeated-subarray.md) | Medium | `未刷` | 57.0% | 1265 | Primary |
| 719 | [找出第 K 小的数对距离](../problems/algorithms/0500-0999/0719_find-k-th-smallest-pair-distance.md) | Hard | `未刷` | 49.7% | 507 | Secondary |
| 795 | [区间子数组个数](../problems/algorithms/0500-0999/0795_number-of-subarrays-with-bounded-maximum.md) | Medium | `未刷` | 58.6% | 417 | Secondary |
| 820 | [单词的压缩编码](../problems/algorithms/0500-0999/0820_short-encoding-of-words.md) | Medium | `未刷` | 53.0% | 344 | Secondary |
| 837 | [新 21 点](../problems/algorithms/0500-0999/0837_new-21-game.md) | Medium | `未刷` | 42.8% | 460 | Primary |
| 845 | [数组中的最长山脉](../problems/algorithms/0500-0999/0845_longest-mountain-in-array.md) | Medium | `未刷` | 43.6% | 318 | Primary |
| 862 | [和至少为 K 的最短子数组](../problems/algorithms/0500-0999/0862_shortest-subarray-with-sum-at-least-k.md) | Hard | `未刷` | 29.4% | 823 | Primary |
| 904 | [水果成篮](../problems/algorithms/0500-0999/0904_fruit-into-baskets.md) | Medium | `未刷` | 48.3% | 870 | Primary |
| 943 | [最短超级串](../problems/algorithms/0500-0999/0943_find-the-shortest-superstring.md) | Hard | `未刷` | 53.7% | 170 | Secondary |
| 969 | [煎饼排序](../problems/algorithms/0500-0999/0969_pancake-sorting.md) | Medium | `未刷` | 68.2% | 351 | Primary |
| 978 | [最长湍流子数组](../problems/algorithms/0500-0999/0978_longest-turbulent-subarray.md) | Medium | `未刷` | 48.3% | 280 | Primary |
| 992 | [K 个不同整数的子数组](../problems/algorithms/0500-0999/0992_subarrays-with-k-different-integers.md) | Hard | `未刷` | 53.1% | 564 | Primary |
| 1004 | [最大连续1的个数 III](../problems/algorithms/1000-1499/1004_max-consecutive-ones-iii.md) | Medium | `未刷` | 62.3% | 870 | Primary |
| 1016 | [子串能表示从 1 到 N 数字的二进制串](../problems/algorithms/1000-1499/1016_binary-string-with-substrings-representing-1-to-n.md) | Medium | `未刷` | 63.3% | 150 | Primary |
| 1031 | [两个无重叠子数组的最大和](../problems/algorithms/1000-1499/1031_maximum-sum-of-two-non-overlapping-subarrays.md) | Medium | `已刷` | 67.1% | 330 | Primary |
| 1040 | [移动石子直到连续 II](../problems/algorithms/1000-1499/1040_moving-stones-until-consecutive-ii.md) | Medium | `已刷` | 65.5% | 243 | Primary |
| 1044 | [最长重复子串](../problems/algorithms/1000-1499/1044_longest-duplicate-substring.md) | Hard | `已刷` | 35.4% | 442 | Secondary |
| 1052 | [爱生气的书店老板](../problems/algorithms/1000-1499/1052_grumpy-bookstore-owner.md) | Medium | `已刷` | 60.9% | 462 | Primary |
| 1092 | [最短公共超序列](../problems/algorithms/1000-1499/1092_shortest-common-supersequence.md) | Hard | `已刷` | 55.5% | 304 | Secondary |
| 1156 | [单字符重复子串的最大长度](../problems/algorithms/1000-1499/1156_swap-for-longest-repeated-character-substring.md) | Medium | `已刷` | 51.7% | 233 | Primary |
| 1208 | [尽可能使字符串相等](../problems/algorithms/1000-1499/1208_get-equal-substrings-within-budget.md) | Medium | `已刷` | 54.7% | 286 | Primary |
| 1224 | [最大相等频率](../problems/algorithms/1000-1499/1224_maximum-equal-frequency.md) | Hard | `已刷` | 43.4% | 221 | Secondary |
| 1234 | [替换子串得到平衡字符串](../problems/algorithms/1000-1499/1234_replace-the-substring-for-balanced-string.md) | Medium | `已刷` | 49.9% | 394 | Primary |
| 1293 | [网格中的最短路径](../problems/algorithms/1000-1499/1293_shortest-path-in-a-grid-with-obstacles-elimination.md) | Hard | `已刷` | 41.2% | 322 | Secondary |
| 1297 | [子串的最大出现次数](../problems/algorithms/1000-1499/1297_maximum-number-of-occurrences-of-a-substring.md) | Medium | `已刷` | 56.3% | 170 | Primary |
| 1343 | [大小为 K 且平均值大于等于阈值的子数组数目](../problems/algorithms/1000-1499/1343_number-of-sub-arrays-of-size-k-and-average-greater-than-or-equal-to-threshold.md) | Medium | `已刷` | 73.8% | 130 | Primary |
| 1358 | [包含所有三种字符的子字符串数目](../problems/algorithms/1000-1499/1358_number-of-substrings-containing-all-three-characters.md) | Medium | `已刷` | 69.2% | 198 | Primary |
| 1403 | [非递增顺序的最小子序列](../problems/algorithms/1000-1499/1403_minimum-subsequence-in-non-increasing-order.md) | Easy | `已刷` | 74.0% | 131 | Secondary |
| 1405 | [最长快乐字符串](../problems/algorithms/1000-1499/1405_longest-happy-string.md) | Medium | `已刷` | 63.5% | 246 | Secondary |
| 1423 | [可获得的最大点数](../problems/algorithms/1000-1499/1423_maximum-points-you-can-obtain-from-cards.md) | Medium | `已刷` | 58.9% | 538 | Primary |
| 1446 | [连续字符](../problems/algorithms/1000-1499/1446_consecutive-characters.md) | Easy | `已刷` | 60.6% | 157 | Secondary |
| 1456 | [定长子串中元音的最大数目](../problems/algorithms/1000-1499/1456_maximum-number-of-vowels-in-a-substring-of-given-length.md) | Medium | `已刷` | 62.1% | 258 | Primary |
| 1477 | [找两个和为目标值且不重叠的子数组](../problems/algorithms/1000-1499/1477_find-two-non-overlapping-sub-arrays-each-with-target-sum.md) | Medium | `已刷` | 41.2% | 203 | Primary |
| 1493 | [删掉一个元素以后全为 1 的最长子数组](../problems/algorithms/1000-1499/1493_longest-subarray-of-1s-after-deleting-one-element.md) | Medium | `已刷` | 68.7% | 252 | Primary |
| 1531 | [压缩字符串 II](../problems/algorithms/1500-1999/1531_string-compression-ii.md) | Hard | `已刷` | 43.3% | 128 | Secondary |
| 1542 | [找出最长的超赞子字符串](../problems/algorithms/1500-1999/1542_find-longest-awesome-substring.md) | Hard | `已刷` | 53.8% | 158 | Secondary |
| 1567 | [乘积为正数的最长子数组长度](../problems/algorithms/1500-1999/1567_maximum-length-of-subarray-with-positive-product.md) | Medium | `已刷` | 45.3% | 270 | Primary |
| 1574 | [删除最短的子数组使剩余数组有序](../problems/algorithms/1500-1999/1574_shortest-subarray-to-be-removed-to-make-array-sorted.md) | Medium | `已刷` | 44.6% | 295 | Primary |
| 1610 | [可见点的最大数目](../problems/algorithms/1500-1999/1610_maximum-number-of-visible-points.md) | Hard | `已刷` | 44.5% | 145 | Primary |
| 1624 | [两个相同字符之间的最长子字符串](../problems/algorithms/1500-1999/1624_largest-substring-between-two-equal-characters.md) | Easy | `已刷` | 64.9% | 99 | Primary |
| 1652 | [拆炸弹](../problems/algorithms/1500-1999/1652_defuse-the-bomb.md) | Easy | `已刷` | 71.3% | 224 | Primary |
| 1695 | [删除子数组的最大得分](../problems/algorithms/1500-1999/1695_maximum-erasure-value.md) | Medium | `已刷` | 66.0% | 158 | Primary |
| 1703 | [得到连续 K 个 1 的最少相邻交换次数](../problems/algorithms/1500-1999/1703_minimum-adjacent-swaps-for-k-consecutive-ones.md) | Hard | `已刷` | 55.5% | 178 | Primary |
| 1763 | [最长的美好子字符串](../problems/algorithms/1500-1999/1763_longest-nice-substring.md) | Easy | `已刷` | 67.0% | 253 | Primary |
| 1764 | [通过连接另一个数组的子数组得到一个数组](../problems/algorithms/1500-1999/1764_form-array-by-concatenating-subarrays-of-another-array.md) | Medium | `已刷` | 56.2% | 63 | Primary |
| 1839 | [所有元音按顺序排布的最长子字符串](../problems/algorithms/1500-1999/1839_longest-substring-of-all-vowels-in-order.md) | Medium | `已刷` | 49.9% | 58 | Primary |
| 1876 | [长度为三且各字符不同的子字符串](../problems/algorithms/1500-1999/1876_substrings-of-size-three-with-distinct-characters.md) | Easy | `已刷` | 70.3% | 38 | Primary |
| 1888 | [使二进制字符串字符交替的最少反转次数](../problems/algorithms/1500-1999/1888_minimum-number-of-flips-to-make-the-binary-string-alternating.md) | Medium | `已刷` | 49.8% | 179 | Primary |
| 1984 | [学生分数的最小差值](../problems/algorithms/1500-1999/1984_minimum-difference-between-highest-and-lowest-of-k-scores.md) | Easy | `已刷` | 65.3% | 152 | Primary |
| 2009 | [使数组连续的最少操作数](../problems/algorithms/2000-2499/2009_minimum-number-of-operations-to-make-array-continuous.md) | Hard | `已刷` | 51.8% | 110 | Primary |
| 2014 | [重复 K 次的最长子序列](../problems/algorithms/2000-2499/2014_longest-subsequence-repeated-k-times.md) | Hard | `已刷` | 68.7% | 53 | Secondary |
| 2024 | [考试的最大困扰度](../problems/algorithms/2000-2499/2024_maximize-the-confusion-of-an-exam.md) | Medium | `已刷` | 65.3% | 360 | Primary |
| 2090 | [半径为 k 的子数组平均值](../problems/algorithms/2000-2499/2090_k-radius-subarray-averages.md) | Medium | `已刷` | 46.3% | 147 | Primary |
| 2110 | [股票平滑下跌阶段的数目](../problems/algorithms/2000-2499/2110_number-of-smooth-descent-periods-of-a-stock.md) | Medium | `已刷` | 61.5% | 64 | Primary |
| 2134 | [最少交换次数来组合所有的 1 II](../problems/algorithms/2000-2499/2134_minimum-swaps-to-group-all-1s-together-ii.md) | Medium | `已刷` | 59.1% | 140 | Primary |
| 2156 | [查找给定哈希值的子串](../problems/algorithms/2000-2499/2156_find-substring-with-given-hash-value.md) | Hard | `已刷` | 31.9% | 93 | Secondary |
| 2213 | [由单个字符重复的最长子字符串](../problems/algorithms/2000-2499/2213_longest-substring-of-one-repeating-character.md) | Hard | `已刷` | 53.9% | 61 | Secondary |
| 2260 | [必须拿起的最小连续卡牌数](../problems/algorithms/2000-2499/2260_minimum-consecutive-cards-to-pick-up.md) | Medium | `已刷` | 56.7% | 48 | Primary |
| 2269 | [找到一个数字的 K 美丽值](../problems/algorithms/2000-2499/2269_find-the-k-beauty-of-a-number.md) | Easy | `已刷` | 68.2% | 70 | Primary |
| 2271 | [毯子覆盖的最多白色砖块数](../problems/algorithms/2000-2499/2271_maximum-white-tiles-covered-by-a-carpet.md) | Medium | `已刷` | 40.7% | 96 | Primary |
| 2379 | [得到 K 个黑块的最少涂色次数](../problems/algorithms/2000-2499/2379_minimum-recolors-to-get-k-consecutive-black-blocks.md) | Easy | `已刷` | 64.6% | 204 | Primary |
| 2414 | [最长的字母序连续子字符串的长度](../problems/algorithms/2000-2499/2414_length-of-the-longest-alphabetical-continuous-substring.md) | Medium | `已刷` | 69.3% | 58 | Primary |
| 2461 | [长度为 K 子数组中的最大和](../problems/algorithms/2000-2499/2461_maximum-sum-of-distinct-subarrays-with-length-k.md) | Medium | `已刷` | 49.1% | 121 | Primary |
| 2472 | [不重叠回文子字符串的最大数目](../problems/algorithms/2000-2499/2472_maximum-number-of-non-overlapping-palindrome-substrings.md) | Hard | `已刷` | 54.7% | 68 | Secondary |
| 2511 | [最多可以摧毁的敌人城堡数目](../problems/algorithms/2500-2999/2511_maximum-enemy-forts-that-can-be-captured.md) | Easy | `已刷` | 55.2% | 98 | Secondary |
| 2516 | [每种字符至少取 K 个](../problems/algorithms/2500-2999/2516_take-k-of-each-character-from-left-and-right.md) | Medium | `已刷` | 51.1% | 136 | Primary |
| 2537 | [统计好子数组的数目](../problems/algorithms/2500-2999/2537_count-the-number-of-good-subarrays.md) | Medium | `已刷` | 63.9% | 138 | Primary |
| 2555 | [两个线段获得的最多奖品](../problems/algorithms/2500-2999/2555_maximize-win-from-two-segments.md) | Medium | `已刷` | 53.3% | 141 | Secondary |
| 2564 | [子字符串异或查询](../problems/algorithms/2500-2999/2564_substring-xor-queries.md) | Medium | `已刷` | 41.0% | 34 | Secondary |
| 2609 | [最长平衡子字符串](../problems/algorithms/2500-2999/2609_find-the-longest-balanced-substring-of-a-binary-string.md) | Easy | `已刷` | 57.7% | 93 | Primary |
| 2696 | [删除子串后的字符串最小长度](../problems/algorithms/2500-2999/2696_minimum-string-length-after-removing-substrings.md) | Easy | `已刷` | 77.0% | 68 | Primary |
| 2730 | [找到最长的半重复子字符串](../problems/algorithms/2500-2999/2730_find-the-longest-semi-repetitive-substring.md) | Medium | `已刷` | 51.9% | 71 | Primary |
| 2747 | [统计没有收到请求的服务器数目](../problems/algorithms/2500-2999/2747_count-zero-request-servers.md) | Medium | `已刷` | 50.2% | 39 | Secondary |
| 2760 | [最长奇偶子数组](../problems/algorithms/2500-2999/2760_longest-even-odd-subarray-with-threshold.md) | Easy | `已刷` | 46.4% | 112 | Primary |
| 2765 | [最长交替子数组](../problems/algorithms/2500-2999/2765_longest-alternating-subarray.md) | Easy | `已刷` | 49.8% | 69 | Primary |
| 2771 | [构造最长非递减子数组](../problems/algorithms/2500-2999/2771_longest-non-decreasing-subarray-from-two-arrays.md) | Medium | `新题2023+` | 39.2% | 50 | Secondary |
| 2779 | [数组的最大美丽值](../problems/algorithms/2500-2999/2779_maximum-beauty-of-an-array-after-applying-operation.md) | Medium | `新题2023+` | 59.7% | 171 | Primary |
| 2781 | [最长合法子字符串的长度](../problems/algorithms/2500-2999/2781_length-of-the-longest-valid-substring.md) | Hard | `新题2023+` | 44.5% | 49 | Primary |
| 2799 | [统计完全子数组的数目](../problems/algorithms/2500-2999/2799_count-complete-subarrays-in-an-array.md) | Medium | `新题2023+` | 74.6% | 108 | Primary |
| 2800 | [包含三个字符串的最短字符串](../problems/algorithms/2500-2999/2800_shortest-string-that-contains-three-strings.md) | Medium | `新题2023+` | 37.3% | 25 | Secondary |
| 2831 | [找出最长等值子数组](../problems/algorithms/2500-2999/2831_find-the-longest-equal-subarray.md) | Medium | `新题2023+` | 49.4% | 164 | Primary |
| 2841 | [几乎唯一子数组的最大和](../problems/algorithms/2500-2999/2841_maximum-sum-of-almost-unique-subarray.md) | Medium | `新题2023+` | 45.7% | 134 | Primary |
| 2875 | [无限数组的最短子数组](../problems/algorithms/2500-2999/2875_minimum-size-subarray-in-infinite-array.md) | Medium | `新题2023+` | 38.3% | 77 | Primary |
| 2902 | [和带限制的子多重集合的数目](../problems/algorithms/2500-2999/2902_count-of-sub-multisets-with-bounded-sum.md) | Hard | `新题2023+` | 35.0% | 33 | Secondary |
| 2904 | [最短且字典序最小的美丽子字符串](../problems/algorithms/2500-2999/2904_shortest-and-lexicographically-smallest-beautiful-string.md) | Medium | `新题2023+` | 50.1% | 66 | Primary |
| 2953 | [统计完全子字符串](../problems/algorithms/2500-2999/2953_count-complete-substrings.md) | Hard | `新题2023+` | 39.2% | 60 | Primary |
| 2958 | [最多 K 个重复元素的最长子数组](../problems/algorithms/2500-2999/2958_length-of-longest-subarray-with-at-most-k-frequency.md) | Medium | `新题2023+` | 67.1% | 80 | Primary |
| 2962 | [统计最大元素出现至少 K 次的子数组](../problems/algorithms/2500-2999/2962_count-subarrays-where-max-element-appears-at-least-k-times.md) | Medium | `新题2023+` | 60.6% | 127 | Primary |
| 2970 | [统计移除递增子数组的数目 I](../problems/algorithms/2500-2999/2970_count-the-number-of-incremovable-subarrays-i.md) | Easy | `新题2023+` | 74.3% | 58 | Primary |
| 2972 | [统计移除递增子数组的数目 II](../problems/algorithms/2500-2999/2972_count-the-number-of-incremovable-subarrays-ii.md) | Hard | `新题2023+` | 63.0% | 64 | Primary |
| 2981 | [找出出现至少三次的最长特殊子字符串 I](../problems/algorithms/2500-2999/2981_find-longest-special-substring-that-occurs-thrice-i.md) | Medium | `新题2023+` | 58.8% | 55 | Primary |
| 2982 | [找出出现至少三次的最长特殊子字符串 II](../problems/algorithms/2500-2999/2982_find-longest-special-substring-that-occurs-thrice-ii.md) | Medium | `新题2023+` | 51.9% | 63 | Primary |
| 3003 | [执行操作后的最大分割数量](../problems/algorithms/3000-3499/3003_maximize-the-number-of-partitions-after-operations.md) | Hard | `新题2023+` | 46.8% | 39 | Secondary |
| 3076 | [数组中的最短非公共子字符串](../problems/algorithms/3000-3499/3076_shortest-uncommon-substring-in-an-array.md) | Medium | `新题2023+` | 51.3% | 9 | Secondary |
| 3090 | [每个字符最多出现两次的最长子字符串](../problems/algorithms/3000-3499/3090_maximum-length-substring-with-two-occurrences.md) | Easy | `新题2023+` | 73.9% | 57 | Primary |
| 3105 | [最长的严格递增或递减子数组](../problems/algorithms/3000-3499/3105_longest-strictly-increasing-or-strictly-decreasing-subarray.md) | Easy | `新题2023+` | 65.5% | 29 | Primary |
| 3176 | [求出最长好子序列 I](../problems/algorithms/3000-3499/3176_find-the-maximum-length-of-a-good-subsequence-i.md) | Medium | `新题2023+` | 46.4% | 55 | Primary |
| 3177 | [求出最长好子序列 II](../problems/algorithms/3000-3499/3177_find-the-maximum-length-of-a-good-subsequence-ii.md) | Hard | `新题2023+` | 52.5% | 41 | Primary |
| 3206 | [交替组 I](../problems/algorithms/3000-3499/3206_alternating-groups-i.md) | Easy | `新题2023+` | 80.1% | 25 | Primary |
| 3208 | [交替组 II](../problems/algorithms/3000-3499/3208_alternating-groups-ii.md) | Medium | `新题2023+` | 57.0% | 42 | Primary |
| 3254 | [长度为 K 的子数组的能量值 I](../problems/algorithms/3000-3499/3254_find-the-power-of-k-size-subarrays-i.md) | Medium | `新题2023+` | 55.2% | 39 | Primary |
| 3255 | [长度为 K 的子数组的能量值 II](../problems/algorithms/3000-3499/3255_find-the-power-of-k-size-subarrays-ii.md) | Medium | `新题2023+` | 55.6% | 33 | Primary |
| 3258 | [统计满足 K 约束的子字符串数量 I](../problems/algorithms/3000-3499/3258_count-substrings-that-satisfy-k-constraint-i.md) | Easy | `新题2023+` | 82.7% | 78 | Primary |
| 3297 | [统计重新排列后包含另一个字符串的子字符串数目 I](../problems/algorithms/3000-3499/3297_count-substrings-that-can-be-rearranged-to-contain-a-string-i.md) | Medium | `新题2023+` | 55.9% | 39 | Primary |
| 3298 | [统计重新排列后包含另一个字符串的子字符串数目 II](../problems/algorithms/3000-3499/3298_count-substrings-that-can-be-rearranged-to-contain-a-string-ii.md) | Hard | `新题2023+` | 66.5% | 54 | Primary |
| 3305 | [元音辅音字符串计数 I](../problems/algorithms/3000-3499/3305_count-of-substrings-containing-every-vowel-and-k-consonants-i.md) | Medium | `新题2023+` | 50.9% | 53 | Primary |
| 3306 | [元音辅音字符串计数 II](../problems/algorithms/3000-3499/3306_count-of-substrings-containing-every-vowel-and-k-consonants-ii.md) | Medium | `新题2023+` | 53.2% | 51 | Primary |
| 3325 | [字符至少出现 K 次的子字符串 I](../problems/algorithms/3000-3499/3325_count-substrings-with-k-frequency-characters-i.md) | Medium | `新题2023+` | 74.3% | 23 | Primary |
| 3364 | [最小正和子数组](../problems/algorithms/3000-3499/3364_minimum-positive-sum-subarray.md) | Easy | `新题2023+` | 57.4% | 28 | Primary |
| 3398 | [字符相同的最短子字符串 I](../problems/algorithms/3000-3499/3398_smallest-substring-with-identical-characters-i.md) | Hard | `新题2023+` | 23.5% | 1 | Primary |
| 3399 | [字符相同的最短子字符串 II](../problems/algorithms/3000-3499/3399_smallest-substring-with-identical-characters-ii.md) | Hard | `新题2023+` | 46.8% | 7 | Primary |
| 3439 | [重新安排会议得到最多空余时间 I](../problems/algorithms/3000-3499/3439_reschedule-meetings-for-maximum-free-time-i.md) | Medium | `新题2023+` | 60.1% | 106 | Primary |
| 3455 | [最短匹配子字符串](../problems/algorithms/3000-3499/3455_shortest-matching-substring.md) | Hard | `新题2023+` | 37.8% | 12 | Primary |
| 3472 | [至多 K 次操作后的最长回文子序列](../problems/algorithms/3000-3499/3472_longest-palindromic-subsequence-after-at-most-k-operations.md) | Medium | `新题2023+` | 48.3% | 20 | Primary |
| 3503 | [子字符串连接后的最长回文串 I](../problems/algorithms/3500-3999/3503_longest-palindrome-after-substring-concatenation-i.md) | Medium | `新题2023+` | 40.0% | 6 | Primary |
| 3504 | [子字符串连接后的最长回文串 II](../problems/algorithms/3500-3999/3504_longest-palindrome-after-substring-concatenation-ii.md) | Hard | `新题2023+` | 31.3% | 10 | Primary |
| 3505 | [使 K 个子数组内元素相等的最少操作数](../problems/algorithms/3500-3999/3505_minimum-operations-to-make-elements-within-k-subarrays-equal.md) | Hard | `新题2023+` | 58.3% | 18 | Primary |
| 3634 | [使数组平衡的最少移除数目](../problems/algorithms/3500-3999/3634_minimum-removals-to-balance-array.md) | Medium | `新题2023+` | 47.9% | 69 | Primary |
| 3679 | [使库存平衡的最少丢弃次数](../problems/algorithms/3500-3999/3679_minimum-discards-to-balance-inventory.md) | Medium | `新题2023+` | 39.5% | 55 | Primary |
| 3708 | [最长斐波那契子数组](../problems/algorithms/3500-3999/3708_longest-fibonacci-subarray.md) | Medium | `新题2023+` | 73.6% | 4 | Secondary |
| 3713 | [最长的平衡子串 I](../problems/algorithms/3500-3999/3713_longest-balanced-substring-i.md) | Medium | `新题2023+` | 68.1% | 21 | Primary |
| 3738 | [替换至多一个元素后最长非递减子数组](../problems/algorithms/3500-3999/3738_longest-non-decreasing-subarray-after-replacing-at-most-one-element.md) | Medium | `新题2023+` | 34.4% | 8 | Primary |
| 3746 | [等量移除后的字符串最小长度](../problems/algorithms/3500-3999/3746_minimum-string-length-after-balanced-removals.md) | Medium | `新题2023+` | 82.3% | 5 | Secondary |
| 3768 | [固定长度子数组中的最小逆序对数目](../problems/algorithms/3500-3999/3768_minimum-inversion-count-in-subarrays-of-fixed-length.md) | Hard | `新题2023+` | 55.3% | 2 | Primary |
| 3795 | [不同元素和至少为 K 的最短子数组长度](../problems/algorithms/3500-3999/3795_minimum-subarray-length-with-distinct-sum-at-least-k.md) | Medium | `新题2023+` | 36.6% | 27 | Primary |
| 3830 | [移除至多一个元素后的最长交替子数组](../problems/algorithms/3500-3999/3830_longest-alternating-subarray-after-removing-at-most-one-element.md) | Hard | `新题2023+` | 55.1% | 5 | Primary |
| 3844 | [最长的准回文子字符串](../problems/algorithms/3500-3999/3844_longest-almost-palindromic-substring.md) | Medium | `新题2023+` | 38.2% | 9 | Primary |
| 3859 | [统计包含 K 个不同整数的子数组](../problems/algorithms/3500-3999/3859_count-subarrays-with-k-distinct-integers.md) | Hard | `新题2023+` | 37.9% | 16 | Primary |
| 3872 | [替换最多一个元素后的最长等差子数组](../problems/algorithms/3500-3999/3872_longest-arithmetic-sequence-after-changing-at-most-one-element.md) | Medium | `新题2023+` | 27.7% | 9 | Primary |
| 3934 | [最短唯一子数组](../problems/algorithms/3500-3999/3934_smallest-unique-subarray.md) | Hard | `新题2023+` | 64.9% | 21 | Secondary |
| 3960 | [频率平衡子数组](../problems/algorithms/3500-3999/3960_frequency-balance-subarray.md) | Medium | `新题2023+` | 38.8% | 2 | Secondary |
| 3970 | [最多 K 个连续相同字符的最短路径](../problems/algorithms/3500-3999/3970_shortest-path-with-at-most-k-consecutive-identical-characters.md) | Medium | `新题2023+` | 59.7% | 17 | Secondary |
| 4032 | [至多 K 个不同质因数集合的最长子数组](../problems/algorithms/4000-4499/4032_longest-subarray-with-at-most-k-distinct-prime-factors.md) | Medium | `新题2023+` | 57.2% | 8 | Primary |
| 4043 | [恰好有 K 对相等相邻字符的循环移位数量](../problems/algorithms/4000-4499/4043_count-rotations-with-exactly-k-equal-adjacent-pairs.md) | Easy | `新题2023+` | 71.6% | 5 | Primary |
| 4067 | [数对和受限的最长子数组](../problems/algorithms/4000-4499/4067_longest-subarray-with-restricted-pair-sums.md) | Medium | `新题2023+` | 48.4% | 4 | Primary |
| 4075 | [最长有韧性的子数组 I](../problems/algorithms/4000-4499/4075_longest-resilient-subarray-i.md) | Medium | `新题2023+` | 53.5% | 0 | Primary |
| 4076 | [最长有韧性的子数组 II](../problems/algorithms/4000-4499/4076_longest-resilient-subarray-ii.md) | Medium | `新题2023+` | 72.6% | 0 | Primary |
| 4109 | [统计有效后缀排序的数量 II](../problems/algorithms/4000-4499/4109_count-valid-suffix-sorts-ii.md) | Hard | `新题2023+` | 52.5% | 0 | Primary |
| LCP 68 | [美观的花束](../problems/cn_special/LCP/LCP_68_1GxJYY.md) | Medium | `未刷` | 72.2% | 42 | Primary |
| LCR 009 | [乘积小于 K 的子数组](../problems/cn_special/LCR/LCR_009_ZVAVXX.md) | Medium | `未刷` | 53.7% | 169 | Primary |
| LCR 014 | [字符串的排列](../problems/cn_special/LCR/LCR_014_MPnaiL.md) | Medium | `未刷` | 51.8% | 114 | Primary |
| LCR 015 | [找到字符串中所有字母异位词](../problems/cn_special/LCR/LCR_015_VabMRr.md) | Medium | `未刷` | 60.0% | 71 | Primary |
| LCR 016 | [无重复字符的最长子串](../problems/cn_special/LCR/LCR_016_wtcaE1.md) | Medium | `未刷` | 48.5% | 131 | Primary |
| LCR 017 | [最小覆盖子串](../problems/cn_special/LCR/LCR_017_M1oyTv.md) | Hard | `未刷` | 51.1% | 141 | Primary |
| LCR 056 | [两数之和 IV - 输入二叉搜索树](../problems/cn_special/LCR/LCR_056_opLdQZ.md) | Easy | `未刷` | 74.2% | 75 | Primary |
| LCR 167 | [招式拆解 I](../problems/cn_special/LCR/LCR_167_zui-chang-bu-han-zhong-fu-zi-fu-de-zi-zi-fu-chuan-lcof.md) | Medium | `未刷` | 46.0% | 636 | Primary |
| LCR 183 | [望远镜中最高的海拔](../problems/cn_special/LCR/LCR_183_hua-dong-chuang-kou-de-zui-da-zhi-lcof.md) | Hard | `未刷` | 44.6% | 659 | Primary |
| 面试题 17.17 | [多次搜索](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_17_17_multi-search-lcci.md) | Medium | `未刷` | 45.0% | 57 | Primary |
| 面试题 17.18 | [最短超串](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_17_18_shortest-supersequence-lcci.md) | Medium | `未刷` | 45.1% | 79 | Primary |

### prefix_sum_and_subarray_constraints

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 238 | [除了自身以外数组的乘积](../problems/algorithms/0001-0499/0238_product-of-array-except-self.md) | Medium | `未刷` | 77.6% | 2346 | Primary |
| 303 | [区域和检索 - 数组不可变](../problems/algorithms/0001-0499/0303_range-sum-query-immutable.md) | Easy | `已刷` | 79.8% | 759 | Primary |
| 304 | [二维区域和检索 - 矩阵不可变](../problems/algorithms/0001-0499/0304_range-sum-query-2d-immutable.md) | Medium | `未刷` | 64.0% | 661 | Secondary |
| 363 | [矩形区域不超过 K 的最大数值和](../problems/algorithms/0001-0499/0363_max-sum-of-rectangle-no-larger-than-k.md) | Hard | `已刷` | 49.3% | 533 | Secondary |
| 410 | [分割数组的最大值](../problems/algorithms/0001-0499/0410_split-array-largest-sum.md) | Hard | `未刷` | 61.0% | 1148 | Secondary |
| 497 | [非重叠矩形中的随机点](../problems/algorithms/0001-0499/0497_random-point-in-non-overlapping-rectangles.md) | Medium | `未刷` | 42.6% | 163 | Secondary |
| 523 | [连续的子数组和](../problems/algorithms/0500-0999/0523_continuous-subarray-sum.md) | Medium | `未刷` | 30.0% | 669 | Primary |
| 525 | [连续数组](../problems/algorithms/0500-0999/0525_contiguous-array.md) | Medium | `未刷` | 56.6% | 853 | Primary |
| 528 | [按权重随机选择](../problems/algorithms/0500-0999/0528_random-pick-with-weight.md) | Medium | `未刷` | 50.2% | 369 | Secondary |
| 560 | [和为 K 的子数组](../problems/algorithms/0500-0999/0560_subarray-sum-equals-k.md) | Medium | `未刷` | 47.2% | 3320 | Primary |
| 689 | [三个无重叠子数组的最大和](../problems/algorithms/0500-0999/0689_maximum-sum-of-3-non-overlapping-subarrays.md) | Hard | `未刷` | 58.6% | 451 | Primary |
| 713 | [乘积小于 K 的子数组](../problems/algorithms/0500-0999/0713_subarray-product-less-than-k.md) | Medium | `未刷` | 54.4% | 939 | Primary |
| 724 | [寻找数组的中心下标](../problems/algorithms/0500-0999/0724_find-pivot-index.md) | Easy | `未刷` | 55.2% | 740 | Primary |
| 731 | [我的日程安排表 II](../problems/algorithms/0500-0999/0731_my-calendar-ii.md) | Medium | `未刷` | 64.8% | 284 | Secondary |
| 732 | [我的日程安排表 III](../problems/algorithms/0500-0999/0732_my-calendar-iii.md) | Hard | `未刷` | 72.9% | 265 | Secondary |
| 745 | [前缀和后缀搜索](../problems/algorithms/0500-0999/0745_prefix-and-suffix-search.md) | Hard | `未刷` | 43.9% | 223 | Secondary |
| 798 | [得分最高的最小轮调](../problems/algorithms/0500-0999/0798_smallest-rotation-with-highest-score.md) | Hard | `未刷` | 61.7% | 262 | Primary |
| 813 | [最大平均值和的分组](../problems/algorithms/0500-0999/0813_largest-sum-of-averages.md) | Medium | `未刷` | 63.7% | 459 | Primary |
| 848 | [字母移位](../problems/algorithms/0500-0999/0848_shifting-letters.md) | Medium | `未刷` | 48.1% | 91 | Primary |
| 903 | [DI 序列的有效排列](../problems/algorithms/0500-0999/0903_valid-permutations-for-di-sequence.md) | Hard | `未刷` | 60.7% | 164 | Primary |
| 930 | [和相同的二元子数组](../problems/algorithms/0500-0999/0930_binary-subarrays-with-sum.md) | Medium | `未刷` | 61.1% | 402 | Primary |
| 974 | [和可被 K 整除的子数组](../problems/algorithms/0500-0999/0974_subarray-sums-divisible-by-k.md) | Medium | `未刷` | 51.0% | 600 | Primary |
| 995 | [K 连续位的最小翻转次数](../problems/algorithms/0500-0999/0995_minimum-number-of-k-consecutive-bit-flips.md) | Hard | `未刷` | 55.9% | 317 | Secondary |
| 1000 | [合并石头的最低成本](../problems/algorithms/1000-1499/1000_minimum-cost-to-merge-stones.md) | Hard | `未刷` | 55.5% | 438 | Primary |
| 1074 | [元素和为目标值的子矩阵数量](../problems/algorithms/1000-1499/1074_number-of-submatrices-that-sum-to-target.md) | Hard | `已刷` | 68.6% | 262 | Secondary |
| 1094 | [拼车](../problems/algorithms/1000-1499/1094_car-pooling.md) | Medium | `已刷` | 53.9% | 462 | Primary |
| 1109 | [航班预订统计](../problems/algorithms/1000-1499/1109_corporate-flight-bookings.md) | Medium | `已刷` | 66.3% | 581 | Secondary |
| 1140 | [石子游戏 II](../problems/algorithms/1000-1499/1140_stone-game-ii.md) | Medium | `已刷` | 71.1% | 343 | Secondary |
| 1177 | [构建回文串检测](../problems/algorithms/1000-1499/1177_can-make-palindrome-from-substring.md) | Medium | `已刷` | 46.9% | 218 | Primary |
| 1248 | [统计「优美子数组」](../problems/algorithms/1000-1499/1248_count-number-of-nice-subarrays.md) | Medium | `已刷` | 63.2% | 345 | Primary |
| 1292 | [元素和小于等于阈值的正方形的最大边长](../problems/algorithms/1000-1499/1292_maximum-side-length-of-a-square-with-sum-less-than-or-equal-to-threshold.md) | Medium | `已刷` | 59.2% | 160 | Primary |
| 1310 | [子数组异或查询](../problems/algorithms/1000-1499/1310_xor-queries-of-a-subarray.md) | Medium | `已刷` | 73.8% | 195 | Primary |
| 1314 | [矩阵区域和](../problems/algorithms/1000-1499/1314_matrix-block-sum.md) | Medium | `已刷` | 72.9% | 238 | Secondary |
| 1352 | [最后 K 个数的乘积](../problems/algorithms/1000-1499/1352_product-of-the-last-k-numbers.md) | Medium | `已刷` | 56.5% | 144 | Primary |
| 1371 | [每个元音包含偶数次的最长子字符串](../problems/algorithms/1000-1499/1371_find-the-longest-substring-containing-vowels-in-even-counts.md) | Medium | `已刷` | 62.4% | 526 | Primary |
| 1413 | [逐步求和得到正数的最小值](../problems/algorithms/1000-1499/1413_minimum-value-to-get-positive-step-by-step-sum.md) | Easy | `已刷` | 73.5% | 129 | Primary |
| 1420 | [生成数组](../problems/algorithms/1000-1499/1420_build-array-where-you-can-find-the-maximum-exactly-k-comparisons.md) | Hard | `已刷` | 63.9% | 101 | Primary |
| 1422 | [分割字符串的最大得分](../problems/algorithms/1000-1499/1422_maximum-score-after-splitting-a-string.md) | Easy | `已刷` | 57.8% | 191 | Primary |
| 1442 | [形成两个异或相等数组的三元组数目](../problems/algorithms/1000-1499/1442_count-triplets-that-can-form-two-arrays-of-equal-xor.md) | Medium | `已刷` | 80.1% | 262 | Secondary |
| 1444 | [切披萨的方案数](../problems/algorithms/1000-1499/1444_number-of-ways-of-cutting-a-pizza.md) | Hard | `已刷` | 61.6% | 240 | Primary |
| 1480 | [一维数组的动态和](../problems/algorithms/1000-1499/1480_running-sum-of-1d-array.md) | Easy | `已刷` | 76.2% | 563 | Primary |
| 1508 | [子数组和排序后的区间和](../problems/algorithms/1500-1999/1508_range-sum-of-sorted-subarray-sums.md) | Medium | `已刷` | 59.5% | 96 | Secondary |
| 1524 | [和为奇数的子数组数目](../problems/algorithms/1500-1999/1524_number-of-sub-arrays-with-odd-sum.md) | Medium | `已刷` | 56.7% | 140 | Primary |
| 1525 | [字符串的好分割数目](../problems/algorithms/1500-1999/1525_number-of-good-ways-to-split-a-string.md) | Medium | `已刷` | 68.2% | 64 | Secondary |
| 1546 | [和为目标值且不重叠的非空子数组的最大数目](../problems/algorithms/1500-1999/1546_maximum-number-of-non-overlapping-subarrays-with-sum-equals-target.md) | Medium | `已刷` | 51.4% | 119 | Primary |
| 1588 | [所有奇数长度子数组的和](../problems/algorithms/1500-1999/1588_sum-of-all-odd-length-subarrays.md) | Easy | `已刷` | 81.9% | 302 | Primary |
| 1589 | [所有排列中的最大和](../problems/algorithms/1500-1999/1589_maximum-sum-obtained-of-any-permutation.md) | Medium | `已刷` | 38.0% | 81 | Primary |
| 1590 | [使数组和能被 P 整除](../problems/algorithms/1500-1999/1590_make-sum-divisible-by-p.md) | Medium | `已刷` | 39.8% | 311 | Primary |
| 1621 | [大小为 K 的不重叠线段的数目](../problems/algorithms/1500-1999/1621_number-of-sets-of-k-non-overlapping-line-segments.md) | Medium | `已刷` | 62.3% | 86 | Secondary |
| 1658 | [将 x 减到 0 的最小操作数](../problems/algorithms/1500-1999/1658_minimum-operations-to-reduce-x-to-zero.md) | Medium | `已刷` | 41.1% | 519 | Primary |
| 1664 | [生成平衡数组的方案数](../problems/algorithms/1500-1999/1664_ways-to-make-a-fair-array.md) | Medium | `已刷` | 67.6% | 127 | Primary |
| 1674 | [使数组互补的最少操作次数](../problems/algorithms/1500-1999/1674_minimum-moves-to-make-array-complementary.md) | Medium | `已刷` | 56.2% | 178 | Primary |
| 1685 | [有序数组中差绝对值之和](../problems/algorithms/1500-1999/1685_sum-of-absolute-differences-in-a-sorted-array.md) | Medium | `已刷` | 73.7% | 92 | Primary |
| 1712 | [将数组分成三个子数组的方案数](../problems/algorithms/1500-1999/1712_ways-to-split-array-into-three-subarrays.md) | Medium | `已刷` | 31.4% | 147 | Primary |
| 1732 | [找到最高海拔](../problems/algorithms/1500-1999/1732_find-the-highest-altitude.md) | Easy | `已刷` | 82.7% | 132 | Primary |
| 1737 | [满足三条件之一需改变的最少字符数](../problems/algorithms/1500-1999/1737_change-minimum-characters-to-satisfy-one-of-three-conditions.md) | Medium | `已刷` | 38.1% | 69 | Primary |
| 1738 | [找出第 K 大的异或坐标值](../problems/algorithms/1500-1999/1738_find-kth-largest-xor-coordinate-value.md) | Medium | `已刷` | 68.8% | 138 | Primary |
| 1744 | [你能在你最喜欢的那天吃到你最喜欢的糖果吗？](../problems/algorithms/1500-1999/1744_can-you-eat-your-favorite-candy-on-your-favorite-day.md) | Medium | `已刷` | 37.0% | 165 | Primary |
| 1769 | [移动所有球到每个盒子所需的最小操作数](../problems/algorithms/1500-1999/1769_minimum-number-of-operations-to-move-all-balls-to-each-box.md) | Medium | `已刷` | 87.5% | 142 | Primary |
| 1829 | [每个查询的最大异或值](../problems/algorithms/1500-1999/1829_maximum-xor-for-each-query.md) | Medium | `已刷` | 77.1% | 43 | Primary |
| 1838 | [最高频元素的频数](../problems/algorithms/1500-1999/1838_frequency-of-the-most-frequent-element.md) | Medium | `已刷` | 43.4% | 377 | Primary |
| 1854 | [人口最多的年份](../problems/algorithms/1500-1999/1854_maximum-population-year.md) | Easy | `已刷` | 71.3% | 98 | Primary |
| 1862 | [向下取整数对和](../problems/algorithms/1500-1999/1862_sum-of-floored-pairs.md) | Hard | `已刷` | 37.5% | 55 | Primary |
| 1871 | [跳跃游戏 VII](../problems/algorithms/1500-1999/1871_jump-game-vii.md) | Medium | `已刷` | 35.0% | 144 | Primary |
| 1872 | [石子游戏 VIII](../problems/algorithms/1500-1999/1872_stone-game-viii.md) | Hard | `已刷` | 70.9% | 71 | Secondary |
| 1878 | [矩阵中最大的三个菱形和](../problems/algorithms/1500-1999/1878_get-biggest-three-rhombus-sums-in-a-grid.md) | Medium | `已刷` | 62.4% | 55 | Primary |
| 1889 | [装包裹的最小浪费空间](../problems/algorithms/1500-1999/1889_minimum-space-wasted-from-packaging.md) | Hard | `已刷` | 33.1% | 49 | Primary |
| 1893 | [检查是否区域内所有整数都被覆盖](../problems/algorithms/1500-1999/1893_check-if-all-the-integers-in-a-range-are-covered.md) | Easy | `已刷` | 59.6% | 167 | Secondary |
| 1894 | [找到需要补充粉笔的学生编号](../problems/algorithms/1500-1999/1894_find-the-student-that-will-replace-the-chalk.md) | Medium | `已刷` | 46.2% | 111 | Primary |
| 1895 | [最大的幻方](../problems/algorithms/1500-1999/1895_largest-magic-square.md) | Medium | `已刷` | 69.9% | 44 | Secondary |
| 1906 | [查询差绝对值的最小值](../problems/algorithms/1500-1999/1906_minimum-absolute-difference-queries.md) | Medium | `已刷` | 47.8% | 70 | Primary |
| 1915 | [最美子字符串的数目](../problems/algorithms/1500-1999/1915_number-of-wonderful-substrings.md) | Medium | `已刷` | 51.9% | 116 | Primary |
| 1930 | [长度为 3 的不同回文子序列](../problems/algorithms/1500-1999/1930_unique-length-3-palindromic-subsequences.md) | Medium | `已刷` | 66.2% | 115 | Primary |
| 1943 | [描述绘画结果](../problems/algorithms/1500-1999/1943_describe-the-painting.md) | Medium | `已刷` | 50.6% | 48 | Secondary |
| 1959 | [K 次调整数组大小浪费的最小总空间](../problems/algorithms/1500-1999/1959_minimum-total-space-wasted-with-k-resizing-operations.md) | Medium | `已刷` | 52.5% | 53 | Primary |
| 1977 | [划分数字的方案数](../problems/algorithms/1500-1999/1977_number-of-ways-to-separate-numbers.md) | Hard | `已刷` | 25.0% | 51 | Secondary |
| 1991 | [找到数组的中间位置](../problems/algorithms/1500-1999/1991_find-the-middle-index-in-array.md) | Easy | `已刷` | 64.5% | 108 | Primary |
| 2017 | [网格游戏](../problems/algorithms/2000-2499/2017_grid-game.md) | Medium | `已刷` | 41.0% | 54 | Primary |
| 2025 | [分割数组的最多方案数](../problems/algorithms/2000-2499/2025_maximum-number-of-ways-to-partition-an-array.md) | Hard | `已刷` | 35.0% | 47 | Primary |
| 2055 | [蜡烛之间的盘子](../problems/algorithms/2000-2499/2055_plates-between-candles.md) | Medium | `已刷` | 45.2% | 208 | Primary |
| 2100 | [适合野炊的日子](../problems/algorithms/2000-2499/2100_find-good-days-to-rob-the-bank.md) | Medium | `已刷` | 49.1% | 168 | Primary |
| 2106 | [摘水果](../problems/algorithms/2000-2499/2106_maximum-fruits-harvested-after-at-most-k-steps.md) | Hard | `已刷` | 49.1% | 209 | Primary |
| 2121 | [相同元素的间隔之和](../problems/algorithms/2000-2499/2121_intervals-between-identical-elements.md) | Medium | `已刷` | 41.4% | 63 | Secondary |
| 2132 | [用邮票贴满网格图](../problems/algorithms/2000-2499/2132_stamping-the-grid.md) | Hard | `已刷` | 52.1% | 178 | Primary |
| 2145 | [统计隐藏数组数目](../problems/algorithms/2000-2499/2145_count-the-hidden-sequences.md) | Medium | `已刷` | 46.8% | 63 | Primary |
| 2171 | [拿出最少数目的魔法豆](../problems/algorithms/2000-2499/2171_removing-minimum-number-of-magic-beans.md) | Medium | `已刷` | 49.2% | 134 | Primary |
| 2207 | [字符串中最多数目的子序列](../problems/algorithms/2000-2499/2207_maximize-number-of-subsequences-in-a-string.md) | Medium | `已刷` | 41.2% | 65 | Primary |
| 2209 | [用地毯覆盖后的最少白色砖块](../problems/algorithms/2000-2499/2209_minimum-white-tiles-after-covering-with-carpets.md) | Hard | `已刷` | 55.7% | 93 | Primary |
| 2218 | [从栈中取出 K 个硬币的最大面值和](../problems/algorithms/2000-2499/2218_maximum-value-of-k-coins-from-piles.md) | Hard | `已刷` | 67.0% | 163 | Secondary |
| 2222 | [选择建筑的方案数](../problems/algorithms/2000-2499/2222_number-of-ways-to-select-buildings.md) | Medium | `已刷` | 53.4% | 75 | Primary |
| 2234 | [花园的最大总美丽值](../problems/algorithms/2000-2499/2234_maximum-total-beauty-of-the-gardens.md) | Hard | `已刷` | 40.5% | 67 | Primary |
| 2245 | [转角路径的乘积中最多能有几个尾随零](../problems/algorithms/2000-2499/2245_maximum-trailing-zeros-in-a-cornered-path.md) | Medium | `已刷` | 38.9% | 54 | Primary |
| 2251 | [花期内花的数目](../problems/algorithms/2000-2499/2251_number-of-flowers-in-full-bloom.md) | Hard | `已刷` | 52.9% | 170 | Primary |
| 2256 | [最小平均差](../problems/algorithms/2000-2499/2256_minimum-average-difference.md) | Medium | `已刷` | 43.2% | 39 | Primary |
| 2270 | [分割数组的方案数](../problems/algorithms/2000-2499/2270_number-of-ways-to-split-array.md) | Medium | `已刷` | 53.0% | 39 | Primary |
| 2302 | [统计得分小于 K 的子数组数目](../problems/algorithms/2000-2499/2302_count-subarrays-with-score-less-than-k.md) | Hard | `已刷` | 60.6% | 128 | Primary |
| 2381 | [字母移位 II](../problems/algorithms/2000-2499/2381_shifting-letters-ii.md) | Medium | `已刷` | 45.5% | 48 | Secondary |
| 2382 | [删除操作后的最大子段和](../problems/algorithms/2000-2499/2382_maximum-segment-sum-after-removals.md) | Hard | `已刷` | 57.9% | 43 | Primary |
| 2389 | [和有限的最长子序列](../problems/algorithms/2000-2499/2389_longest-subsequence-with-limited-sum.md) | Easy | `未刷` | 73.9% | 211 | Primary |
| 2391 | [收集垃圾的最少总时间](../problems/algorithms/2000-2499/2391_minimum-amount-of-time-to-collect-garbage.md) | Medium | `未刷` | 85.4% | 67 | Primary |
| 2406 | [将区间分为最少组数](../problems/algorithms/2000-2499/2406_divide-intervals-into-minimum-number-of-groups.md) | Medium | `已刷` | 54.1% | 109 | Secondary |
| 2420 | [找到所有好下标](../problems/algorithms/2000-2499/2420_find-all-good-indices.md) | Medium | `已刷` | 34.9% | 53 | Primary |
| 2428 | [沙漏的最大总和](../problems/algorithms/2000-2499/2428_maximum-sum-of-an-hourglass.md) | Medium | `已刷` | 75.4% | 20 | Primary |
| 2438 | [二的幂数组中查询范围内的乘积](../problems/algorithms/2000-2499/2438_range-product-queries-of-powers.md) | Medium | `已刷` | 53.6% | 53 | Primary |
| 2439 | [最小化数组中的最大值](../problems/algorithms/2000-2499/2439_minimize-maximum-of-array.md) | Medium | `已刷` | 47.1% | 124 | Secondary |
| 2448 | [使数组相等的最小开销](../problems/algorithms/2000-2499/2448_minimum-cost-to-make-array-equal.md) | Hard | `已刷` | 39.6% | 63 | Primary |
| 2478 | [完美分割的方案数](../problems/algorithms/2000-2499/2478_number-of-beautiful-partitions.md) | Hard | `已刷` | 41.7% | 41 | Secondary |
| 2483 | [商店的最少代价](../problems/algorithms/2000-2499/2483_minimum-penalty-for-a-shop.md) | Medium | `已刷` | 71.8% | 64 | Primary |
| 2485 | [找出中枢整数](../problems/algorithms/2000-2499/2485_find-the-pivot-integer.md) | Easy | `已刷` | 77.4% | 82 | Primary |
| 2488 | [统计中位数为 K 的子数组](../problems/algorithms/2000-2499/2488_count-subarrays-with-median-k.md) | Hard | `已刷` | 51.5% | 203 | Primary |
| 2528 | [最大化城市的最小电量](../problems/algorithms/2500-2999/2528_maximize-the-minimum-powered-city.md) | Hard | `已刷` | 51.4% | 98 | Secondary |
| 2536 | [子矩阵元素加 1](../problems/algorithms/2500-2999/2536_increment-submatrices-by-one.md) | Medium | `已刷` | 73.5% | 84 | Secondary |
| 2552 | [统计上升四元组](../problems/algorithms/2500-2999/2552_count-increasing-quadruplets.md) | Hard | `已刷` | 50.4% | 91 | Secondary |
| 2559 | [统计范围内的元音字符串数](../problems/algorithms/2500-2999/2559_count-vowel-strings-in-ranges.md) | Medium | `已刷` | 68.3% | 102 | Primary |
| 2574 | [左右元素和的差值](../problems/algorithms/2500-2999/2574_left-and-right-sum-differences.md) | Easy | `已刷` | 85.0% | 40 | Primary |
| 2587 | [重排数组以得到最大前缀分数](../problems/algorithms/2500-2999/2587_rearrange-array-to-maximize-prefix-score.md) | Medium | `未刷` | 45.0% | 24 | Primary |
| 2588 | [统计美丽子数组数目](../problems/algorithms/2500-2999/2588_count-the-number-of-beautiful-subarrays.md) | Medium | `未刷` | 57.9% | 120 | Primary |
| 2602 | [使数组元素全部相等的最少操作次数](../problems/algorithms/2500-2999/2602_minimum-operations-to-make-all-array-elements-equal.md) | Medium | `已刷` | 43.6% | 86 | Primary |
| 2615 | [等值距离和](../problems/algorithms/2500-2999/2615_sum-of-distances.md) | Medium | `已刷` | 50.7% | 79 | Primary |
| 2640 | [一个数组所有前缀的分数](../problems/algorithms/2500-2999/2640_find-the-score-of-all-prefixes-of-an-array.md) | Medium | `已刷` | 77.4% | 9 | Primary |
| 2680 | [最大或值](../problems/algorithms/2500-2999/2680_maximum-or.md) | Medium | `已刷` | 58.2% | 87 | Secondary |
| 2681 | [英雄的力量](../problems/algorithms/2500-2999/2681_power-of-heroes.md) | Hard | `已刷` | 42.1% | 162 | Primary |
| 2731 | [移动机器人](../problems/algorithms/2500-2999/2731_movement-of-robots.md) | Medium | `已刷` | 37.6% | 147 | Primary |
| 2772 | [使数组中的所有元素都等于零](../problems/algorithms/2500-2999/2772_apply-operations-to-make-all-array-elements-equal-to-zero.md) | Medium | `新题2023+` | 38.9% | 54 | Secondary |
| 2845 | [统计趣味子数组的数目](../problems/algorithms/2500-2999/2845_count-of-interesting-subarrays.md) | Medium | `新题2023+` | 50.8% | 99 | Primary |
| 2848 | [与车相交的点](../problems/algorithms/2500-2999/2848_points-that-intersect-with-cars.md) | Easy | `新题2023+` | 76.6% | 66 | Primary |
| 2906 | [构造乘积矩阵](../problems/algorithms/2500-2999/2906_construct-product-matrix.md) | Medium | `新题2023+` | 47.7% | 59 | Primary |
| 2909 | [元素和最小的山形三元组 II](../problems/algorithms/2500-2999/2909_minimum-sum-of-mountain-triplets-ii.md) | Medium | `新题2023+` | 60.3% | 56 | Primary |
| 2945 | [找到最大非递减数组的长度](../problems/algorithms/2500-2999/2945_find-maximum-non-decreasing-array-length.md) | Hard | `新题2023+` | 27.6% | 25 | Primary |
| 2947 | [统计美丽子字符串 I](../problems/algorithms/2500-2999/2947_count-beautiful-substrings-i.md) | Medium | `新题2023+` | 60.6% | 10 | Primary |
| 2949 | [统计美丽子字符串 II](../problems/algorithms/2500-2999/2949_count-beautiful-substrings-ii.md) | Hard | `新题2023+` | 37.0% | 26 | Primary |
| 2968 | [执行操作使频率分数最大](../problems/algorithms/2500-2999/2968_apply-operations-to-maximize-frequency-score.md) | Hard | `新题2023+` | 52.6% | 34 | Primary |
| 2971 | [找到最大周长的多边形](../problems/algorithms/2500-2999/2971_find-polygon-with-the-largest-perimeter.md) | Medium | `新题2023+` | 69.8% | 25 | Primary |
| 2983 | [回文串重新排列查询](../problems/algorithms/2500-2999/2983_palindrome-rearrangement-queries.md) | Hard | `新题2023+` | 33.7% | 14 | Primary |
| 2996 | [大于等于顺序前缀和的最小缺失整数](../problems/algorithms/2500-2999/2996_smallest-missing-integer-greater-than-sequential-prefix-sum.md) | Easy | `新题2023+` | 44.6% | 21 | Secondary |
| 3015 | [按距离统计房屋对数目 I](../problems/algorithms/3000-3499/3015_count-the-number-of-houses-at-a-certain-distance-i.md) | Medium | `新题2023+` | 49.9% | 15 | Secondary |
| 3017 | [按距离统计房屋对数目 II](../problems/algorithms/3000-3499/3017_count-the-number-of-houses-at-a-certain-distance-ii.md) | Hard | `新题2023+` | 28.6% | 11 | Primary |
| 3026 | [最大好子数组和](../problems/algorithms/3000-3499/3026_maximum-good-subarray-sum.md) | Medium | `新题2023+` | 31.0% | 34 | Primary |
| 3028 | [边界上的蚂蚁](../problems/algorithms/3000-3499/3028_ant-on-the-boundary.md) | Easy | `新题2023+` | 83.0% | 10 | Primary |
| 3070 | [元素和小于等于 k 的子矩阵的数目](../problems/algorithms/3000-3499/3070_count-submatrices-with-top-left-element-and-sum-less-than-k.md) | Medium | `新题2023+` | 72.5% | 29 | Secondary |
| 3077 | [K 个不相交子数组的最大能量值](../problems/algorithms/3000-3499/3077_maximum-strength-of-k-disjoint-subarrays.md) | Hard | `新题2023+` | 39.6% | 28 | Primary |
| 3086 | [拾起 K 个 1 需要的最少行动次数](../problems/algorithms/3000-3499/3086_minimum-moves-to-pick-k-ones.md) | Hard | `新题2023+` | 42.7% | 40 | Primary |
| 3096 | [得到更多分数的最少关卡数目](../problems/algorithms/3000-3499/3096_minimum-levels-to-gain-more-points.md) | Medium | `新题2023+` | 54.1% | 24 | Primary |
| 3129 | [找出所有稳定的二进制数组 I](../problems/algorithms/3000-3499/3129_find-all-possible-stable-binary-arrays-i.md) | Medium | `新题2023+` | 53.2% | 83 | Primary |
| 3130 | [找出所有稳定的二进制数组 II](../problems/algorithms/3000-3499/3130_find-all-possible-stable-binary-arrays-ii.md) | Hard | `新题2023+` | 65.8% | 48 | Primary |
| 3147 | [从魔法师身上吸取的最大能量](../problems/algorithms/3000-3499/3147_taking-maximum-energy-from-the-mystic-dungeon.md) | Medium | `新题2023+` | 60.2% | 32 | Primary |
| 3152 | [特殊数组 II](../problems/algorithms/3000-3499/3152_special-array-ii.md) | Medium | `新题2023+` | 46.2% | 87 | Primary |
| 3179 | [K 秒后第 N 个元素的值](../problems/algorithms/3000-3499/3179_find-the-n-th-value-after-k-seconds.md) | Medium | `新题2023+` | 59.9% | 12 | Primary |
| 3191 | [使二进制数组全部等于 1 的最少操作次数 I](../problems/algorithms/3000-3499/3191_minimum-operations-to-make-binary-array-elements-equal-to-one-i.md) | Medium | `新题2023+` | 79.8% | 56 | Primary |
| 3212 | [统计 X 和 Y 频数相等的子矩阵数量](../problems/algorithms/3000-3499/3212_count-submatrices-with-equal-frequency-of-x-and-y.md) | Medium | `新题2023+` | 64.8% | 34 | Secondary |
| 3224 | [使差值相等的最少数组改动次数](../problems/algorithms/3000-3499/3224_minimum-array-changes-to-make-differences-equal.md) | Medium | `新题2023+` | 30.0% | 27 | Primary |
| 3225 | [网格图操作后的最大分数](../problems/algorithms/3000-3499/3225_maximum-score-from-grid-operations.md) | Hard | `新题2023+` | 44.9% | 43 | Primary |
| 3250 | [单调数组对的数目 I](../problems/algorithms/3000-3499/3250_find-the-count-of-monotonic-pairs-i.md) | Hard | `新题2023+` | 66.0% | 40 | Primary |
| 3251 | [单调数组对的数目 II](../problems/algorithms/3000-3499/3251_find-the-count-of-monotonic-pairs-ii.md) | Hard | `新题2023+` | 60.0% | 33 | Primary |
| 3261 | [统计满足 K 约束的子字符串数量 II](../problems/algorithms/3000-3499/3261_count-substrings-that-satisfy-k-constraint-ii.md) | Hard | `新题2023+` | 51.2% | 71 | Primary |
| 3312 | [查询排序后的最大公约数](../problems/algorithms/3000-3499/3312_sorted-gcd-pair-queries.md) | Hard | `新题2023+` | 57.5% | 26 | Secondary |
| 3333 | [找到初始输入字符串 II](../problems/algorithms/3000-3499/3333_find-the-original-typed-string-ii.md) | Hard | `新题2023+` | 43.6% | 40 | Primary |
| 3346 | [执行操作后元素的最高频率 I](../problems/algorithms/3000-3499/3346_maximum-frequency-of-an-element-after-performing-operations-i.md) | Medium | `新题2023+` | 41.9% | 38 | Primary |
| 3347 | [执行操作后元素的最高频率 II](../problems/algorithms/3000-3499/3347_maximum-frequency-of-an-element-after-performing-operations-ii.md) | Hard | `新题2023+` | 58.1% | 28 | Primary |
| 3354 | [使数组元素等于零](../problems/algorithms/3000-3499/3354_make-array-elements-equal-to-zero.md) | Easy | `新题2023+` | 60.8% | 33 | Primary |
| 3355 | [零数组变换 I](../problems/algorithms/3000-3499/3355_zero-array-transformation-i.md) | Medium | `新题2023+` | 57.6% | 68 | Secondary |
| 3356 | [零数组变换 II](../problems/algorithms/3000-3499/3356_zero-array-transformation-ii.md) | Medium | `新题2023+` | 45.2% | 60 | Primary |
| 3361 | [两个字符串的切换距离](../problems/algorithms/3000-3499/3361_shift-distance-between-two-strings.md) | Medium | `新题2023+` | 59.3% | 23 | Primary |
| 3362 | [零数组变换 III](../problems/algorithms/3000-3499/3362_zero-array-transformation-iii.md) | Medium | `新题2023+` | 59.0% | 57 | Primary |
| 3381 | [长度可被 K 整除的子数组的最大元素和](../problems/algorithms/3000-3499/3381_maximum-subarray-sum-with-length-divisible-by-k.md) | Medium | `新题2023+` | 46.7% | 61 | Primary |
| 3410 | [删除所有值为某个元素后的最大子数组和](../problems/algorithms/3000-3499/3410_maximize-subarray-sum-after-removing-all-occurrences-of-one-element.md) | Hard | `新题2023+` | 41.5% | 9 | Primary |
| 3413 | [收集连续 K 个袋子可以获得的最多硬币数量](../problems/algorithms/3000-3499/3413_maximum-coins-from-k-consecutive-bags.md) | Medium | `新题2023+` | 28.8% | 20 | Secondary |
| 3425 | [最长特殊路径](../problems/algorithms/3000-3499/3425_longest-special-path.md) | Hard | `新题2023+` | 39.2% | 13 | Secondary |
| 3427 | [变长子数组求和](../problems/algorithms/3000-3499/3427_sum-of-variable-length-subarrays.md) | Easy | `新题2023+` | 87.1% | 31 | Primary |
| 3432 | [统计元素和差值为偶数的分区方案](../problems/algorithms/3000-3499/3432_count-partitions-with-even-sum-difference.md) | Easy | `新题2023+` | 87.7% | 19 | Primary |
| 3434 | [子数组操作后的最大频率](../problems/algorithms/3000-3499/3434_maximum-frequency-after-subarray-operation.md) | Medium | `新题2023+` | 43.6% | 15 | Primary |
| 3445 | [奇偶频次间的最大差值 II](../problems/algorithms/3000-3499/3445_maximum-difference-between-even-and-odd-frequency-ii.md) | Hard | `新题2023+` | 52.8% | 35 | Primary |
| 3473 | [长度至少为 M 的 K 个子数组之和](../problems/algorithms/3000-3499/3473_sum-of-k-subarrays-with-length-at-least-m.md) | Medium | `新题2023+` | 38.4% | 14 | Primary |
| 3480 | [删除一个冲突对后最大子数组数目](../problems/algorithms/3000-3499/3480_maximize-subarrays-after-removing-one-conflicting-pair.md) | Hard | `新题2023+` | 65.3% | 34 | Primary |
| 3486 | [最长特殊路径 II](../problems/algorithms/3000-3499/3486_longest-special-path-ii.md) | Hard | `新题2023+` | 40.5% | 11 | Secondary |
| 3494 | [酿造药水需要的最少总时间](../problems/algorithms/3000-3499/3494_find-the-minimum-amount-of-time-to-brew-potions.md) | Medium | `新题2023+` | 57.1% | 50 | Primary |
| 3500 | [将数组分割为子数组的最小代价](../problems/algorithms/3500-3999/3500_minimum-cost-to-divide-array-into-subarrays.md) | Hard | `新题2023+` | 45.6% | 10 | Secondary |
| 3538 | [合并得到最小旅行时间](../problems/algorithms/3500-3999/3538_merge-operations-for-minimum-travel-time.md) | Hard | `新题2023+` | 51.8% | 5 | Primary |
| 3546 | [等和矩阵分割 I](../problems/algorithms/3500-3999/3546_equal-sum-grid-partition-i.md) | Medium | `新题2023+` | 54.3% | 27 | Primary |
| 3548 | [等和矩阵分割 II](../problems/algorithms/3500-3999/3548_equal-sum-grid-partition-ii.md) | Hard | `新题2023+` | 40.8% | 28 | Primary |
| 3628 | [插入一个字母的最大子序列数](../problems/algorithms/3500-3999/3628_maximum-number-of-subsequences-after-one-inserting.md) | Medium | `新题2023+` | 40.4% | 17 | Primary |
| 3636 | [查询超过阈值频率最高元素](../problems/algorithms/3500-3999/3636_threshold-majority-queries.md) | Hard | `新题2023+` | 44.1% | 5 | Primary |
| 3652 | [按策略买卖股票的最佳时机](../problems/algorithms/3500-3999/3652_best-time-to-buy-and-sell-stock-using-strategy.md) | Medium | `新题2023+` | 53.4% | 56 | Primary |
| 3653 | [区间乘法查询后的异或 I](../problems/algorithms/3500-3999/3653_xor-after-range-multiplication-queries-i.md) | Medium | `新题2023+` | 65.9% | 17 | Secondary |
| 3654 | [删除可整除和后的最小数组和](../problems/algorithms/3500-3999/3654_minimum-sum-after-divisible-sum-deletions.md) | Medium | `新题2023+` | 40.2% | 15 | Primary |
| 3655 | [区间乘法查询后的异或 II](../problems/algorithms/3500-3999/3655_xor-after-range-multiplication-queries-ii.md) | Hard | `新题2023+` | 52.6% | 26 | Secondary |
| 3694 | [删除子字符串后不同的终点](../problems/algorithms/3500-3999/3694_distinct-points-reachable-after-substring-removal.md) | Medium | `新题2023+` | 57.1% | 34 | Primary |
| 3698 | [分割数组得到最小绝对差](../problems/algorithms/3500-3999/3698_split-array-with-minimum-difference.md) | Medium | `新题2023+` | 29.7% | 2 | Primary |
| 3707 | [相等子字符串分数](../problems/algorithms/3500-3999/3707_equal-score-substrings.md) | Easy | `新题2023+` | 66.8% | 1 | Primary |
| 3709 | [设计考试分数记录器](../problems/algorithms/3500-3999/3709_design-exam-scores-tracker.md) | Medium | `新题2023+` | 56.4% | 6 | Secondary |
| 3714 | [最长的平衡子串 II](../problems/algorithms/3500-3999/3714_longest-balanced-substring-ii.md) | Medium | `新题2023+` | 45.4% | 39 | Primary |
| 3719 | [最长平衡子数组 I](../problems/algorithms/3500-3999/3719_longest-balanced-subarray-i.md) | Medium | `新题2023+` | 59.9% | 25 | Primary |
| 3721 | [最长平衡子数组 II](../problems/algorithms/3500-3999/3721_longest-balanced-subarray-ii.md) | Hard | `新题2023+` | 53.0% | 29 | Primary |
| 3728 | [边界与内部和相等的稳定子数组](../problems/algorithms/3500-3999/3728_stable-subarrays-with-equal-boundary-and-interior-sum.md) | Medium | `新题2023+` | 35.5% | 25 | Primary |
| 3729 | [统计有序数组中可被 K 整除的子数组数量](../problems/algorithms/3500-3999/3729_count-distinct-subarrays-divisible-by-k-in-sorted-array.md) | Hard | `新题2023+` | 48.1% | 10 | Primary |
| 3737 | [统计主要元素子数组数目 I](../problems/algorithms/3500-3999/3737_count-subarrays-with-majority-element-i.md) | Medium | `新题2023+` | 78.6% | 19 | Primary |
| 3739 | [统计主要元素子数组数目 II](../problems/algorithms/3500-3999/3739_count-subarrays-with-majority-element-ii.md) | Hard | `新题2023+` | 73.0% | 27 | Primary |
| 3748 | [统计稳定子数组的数目](../problems/algorithms/3500-3999/3748_count-stable-subarrays.md) | Hard | `新题2023+` | 45.0% | 9 | Primary |
| 3756 | [连接非零数字并乘以其数字和 II](../problems/algorithms/3500-3999/3756_concatenate-non-zero-digits-and-multiply-by-sum-ii.md) | Medium | `新题2023+` | 41.8% | 35 | Primary |
| 3771 | [探索地牢的得分](../problems/algorithms/3500-3999/3771_total-score-of-dungeon-runs.md) | Medium | `新题2023+` | 39.4% | 8 | Primary |
| 3788 | [分割的最大得分](../problems/algorithms/3500-3999/3788_maximum-score-of-a-split.md) | Medium | `新题2023+` | 56.9% | 3 | Primary |
| 3797 | [统计在矩形格子里移动的路径数目](../problems/algorithms/3500-3999/3797_count-routes-to-climb-a-rectangular-grid.md) | Hard | `新题2023+` | 57.3% | 2 | Primary |
| 3862 | [找出最小平衡下标](../problems/algorithms/3500-3999/3862_find-the-smallest-balanced-index.md) | Medium | `新题2023+` | 25.0% | 7 | Primary |
| 3864 | [划分二进制字符串的最小费用](../problems/algorithms/3500-3999/3864_minimum-cost-to-partition-a-binary-string.md) | Hard | `新题2023+` | 56.3% | 4 | Primary |
| 3883 | [统计满足数位和数组的非递减数组数目](../problems/algorithms/3500-3999/3883_count-non-decreasing-arrays-with-given-digit-sums.md) | Hard | `新题2023+` | 54.0% | 3 | Primary |
| 3891 | [最大化特殊下标数目的最少增加次数](../problems/algorithms/3500-3999/3891_minimum-increase-to-maximize-special-indices.md) | Medium | `新题2023+` | 31.9% | 6 | Primary |
| 3900 | [一次交换后的最长平衡子串](../problems/algorithms/3500-3999/3900_longest-balanced-substring-after-one-swap.md) | Medium | `新题2023+` | 26.6% | 9 | Primary |
| 3903 | [最小稳定下标 I](../problems/algorithms/3500-3999/3903_smallest-stable-index-i.md) | Easy | `新题2023+` | 73.7% | 11 | Primary |
| 3904 | [最小稳定下标 II](../problems/algorithms/3500-3999/3904_smallest-stable-index-ii.md) | Medium | `新题2023+` | 76.1% | 9 | Primary |
| 3919 | [在下标间移动的最小代价](../problems/algorithms/3500-3999/3919_minimum-cost-to-move-between-indices.md) | Medium | `新题2023+` | 55.3% | 2 | Primary |
| 3933 | [矩阵中的局部最大值 II](../problems/algorithms/3500-3999/3933_largest-local-values-in-a-matrix-ii.md) | Medium | `新题2023+` | 32.0% | 4 | Primary |
| 3938 | [矩阵中最大共享路径和](../problems/algorithms/3500-3999/3938_maximum-path-intersection-sum-in-a-grid.md) | Medium | `新题2023+` | 37.5% | 5 | Primary |
| 3964 | [照亮道路的最少灯泡数](../problems/algorithms/3500-3999/3964_minimum-lights-to-illuminate-a-road.md) | Medium | `新题2023+` | 50.3% | 1 | Primary |
| 3969 | [求和后首尾数字相同的有效子数组 I](../problems/algorithms/3500-3999/3969_valid-subarrays-with-matching-sum-digits-i.md) | Medium | `新题2023+` | 54.7% | 3 | Primary |
| 3981 | [统计从两个字符串形成目标字符串的不同方案数](../problems/algorithms/3500-3999/3981_count-distinct-ways-to-form-target-from-two-strings.md) | Hard | `新题2023+` | 66.3% | 2 | Primary |
| 3985 | [回文子数组求和](../problems/algorithms/3500-3999/3985_palindromic-subarray-sum.md) | Hard | `新题2023+` | 59.2% | 3 | Primary |
| 4008 | [击败所有怪物的最小初始强度](../problems/algorithms/4000-4499/4008_minimum-initial-strength-to-defeat-all-monsters.md) | Medium | `新题2023+` | 51.5% | 2 | Primary |
| 4011 | [按奇偶比统计子数组 I](../problems/algorithms/4000-4499/4011_count-subarrays-with-even-odd-ratio-i.md) | Medium | `新题2023+` | 77.9% | 1 | Primary |
| 4012 | [统计每个班次结束后的未完成任务数](../problems/algorithms/4000-4499/4012_count-of-unfinished-tasks-after-each-shift.md) | Medium | `新题2023+` | 51.2% | 5 | Primary |
| 4013 | [按奇偶比统计子数组 II](../problems/algorithms/4000-4499/4013_count-subarrays-with-even-odd-ratio-ii.md) | Hard | `新题2023+` | 67.7% | 2 | Primary |
| 4033 | [有效 K 个不同元素子数组 I](../problems/algorithms/4000-4499/4033_valid-k-unique-subarrays-i.md) | Hard | `新题2023+` | 56.4% | 3 | Primary |
| 4044 | [统计好循环移位的数量](../problems/algorithms/4000-4499/4044_count-good-cyclic-rotations.md) | Medium | `新题2023+` | 55.5% | 2 | Primary |
| 4051 | [统计遥远子数组的数目](../problems/algorithms/4000-4499/4051_count-subarrays-with-distant-sums.md) | Hard | `新题2023+` | 50.7% | 1 | Primary |
| 4058 | [一个子数组循环移动后的最大脉冲值](../problems/algorithms/4000-4499/4058_maximum-pulse-value-after-one-subarray-rotation.md) | Medium | `新题2023+` | 50.3% | 3 | Primary |
| 4063 | [至多一次取反能被 K 整除的最长子数组 I](../problems/algorithms/4000-4499/4063_longest-subarray-divisible-by-k-with-at-most-one-negation-i.md) | Medium | `新题2023+` | 40.6% | 3 | Primary |
| 4064 | [至多一次取反能被 K 整除的最长子数组 II](../problems/algorithms/4000-4499/4064_longest-subarray-divisible-by-k-with-at-most-one-negation-ii.md) | Hard | `新题2023+` | 42.5% | 0 | Primary |
| 4132 | [重新排列有效前缀和](../problems/algorithms/4000-4499/4132_valid-prefix-sum-rearrangement.md) | Medium | `新题2023+` | 24.6% | 0 | Secondary |
| LCR 008 | [长度最小的子数组](../problems/cn_special/LCR/LCR_008_2VG8Kg.md) | Medium | `未刷` | 51.5% | 173 | Primary |
| LCR 010 | [和为 K 的子数组](../problems/cn_special/LCR/LCR_010_QTMn0o.md) | Medium | `未刷` | 44.1% | 207 | Primary |
| LCR 011 | [连续数组](../problems/cn_special/LCR/LCR_011_A1NYOS.md) | Medium | `未刷` | 54.4% | 162 | Primary |
| LCR 012 | [寻找数组的中心下标](../problems/cn_special/LCR/LCR_012_tvdfij.md) | Easy | `未刷` | 68.3% | 81 | Primary |
| LCR 013 | [二维区域和检索 - 矩阵不可变](../problems/cn_special/LCR/LCR_013_O4NDxx.md) | Medium | `未刷` | 69.0% | 98 | Secondary |
| LCR 071 | [按权重随机选择](../problems/cn_special/LCR/LCR_071_cuyjEf.md) | Medium | `未刷` | 51.1% | 63 | Secondary |
| LCR 191 | [按规则计算统计结果](../problems/cn_special/LCR/LCR_191_gou-jian-cheng-ji-shu-zu-lcof.md) | Medium | `未刷` | 56.5% | 358 | Primary |
| 面试题 17.05 | [ 字母与数字](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_17_05_find-longest-subarray-lcci.md) | Medium | `未刷` | 48.5% | 204 | Primary |
| 面试题 17.24 | [最大子矩阵](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_17_24_max-submatrix-lcci.md) | Hard | `未刷` | 54.1% | 230 | Secondary |

### streaming_stats_and_sampling

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 933 | [最近的请求次数](../problems/algorithms/0500-0999/0933_number-of-recent-calls.md) | Easy | `未刷` | 78.0% | 294 | Primary |
| 1032 | [字符流](../problems/algorithms/1000-1499/1032_stream-of-characters.md) | Hard | `已刷` | 57.3% | 193 | Primary |
| 1472 | [设计浏览器历史记录](../problems/algorithms/1000-1499/1472_design-browser-history.md) | Medium | `已刷` | 70.0% | 146 | Primary |
| 1656 | [设计有序流](../problems/algorithms/1500-1999/1656_design-an-ordered-stream.md) | Easy | `已刷` | 85.6% | 116 | Primary |
| 1670 | [设计前中后队列](../problems/algorithms/1500-1999/1670_design-front-middle-back-queue.md) | Medium | `已刷` | 59.9% | 116 | Secondary |
| 2013 | [检测正方形](../problems/algorithms/2000-2499/2013_detect-squares.md) | Medium | `已刷` | 56.8% | 138 | Primary |
| 2526 | [找到数据流中的连续整数](../problems/algorithms/2500-2999/2526_find-consecutive-integers-from-a-data-stream.md) | Medium | `已刷` | 56.1% | 8 | Primary |
| 3829 | [设计共享出行系统](../problems/algorithms/3500-3999/3829_design-ride-sharing-system.md) | Medium | `新题2023+` | 67.4% | 5 | Primary |
| LCR 041 | [数据流中的移动平均值](../problems/cn_special/LCR/LCR_041_qIsx9U.md) | Easy | `未刷` | 77.0% | 113 | Primary |
| LCR 042 | [最近的请求次数](../problems/cn_special/LCR/LCR_042_H8086Q.md) | Easy | `未刷` | 81.9% | 52 | Primary |
| 面试题 10.10 | [数字流的秩](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_10_10_rank-from-stream-lcci.md) | Medium | `未刷` | 62.9% | 50 | Primary |
