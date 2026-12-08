# D07 — 端侧低功耗位运算、缓存/环形缓冲、协议编解码与时间旅行 KV

[Taxonomy index](README.md)

## Domain Engineering Rationale & Project Mapping

用位域和紧凑数据结构表达设备状态，通过缓存、编解码和事件调度限制运行开销。

- `Ultra-Low-Power Edge Firmware`
- `BLE / Packet Stream Protocol Parsing`
- `Edge Inference Runtime (ncnn)`

## Subpattern Summary

| Subpattern | Primary | Secondary | Solved | New & unsolved |
| --- | --- | --- | --- | --- |
| `cache_ring_buffer_and_o1_structures` | 58 | 88 | 65 | 14 |
| `bit_manipulation_bitmask_and_registers` | 198 | 114 | 121 | 115 |
| `protocol_parser_codec_and_serialization` | 6 | 15 | 8 | 0 |
| `priority_queue_event_loop_and_rate_limiter` | 42 | 115 | 77 | 42 |

## Top 25 Post-2023 Unsolved Gems

171 in this domain (front-end numeric ID > 2750).

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 3315 | [构造最小位运算数组 II](../problems/algorithms/3000-3499/3315_construct-the-minimum-bitwise-array-ii.md) | Medium | `新题2023+` | 77.3% | 26 | Primary |
| 3314 | [构造最小位运算数组 I](../problems/algorithms/3000-3499/3314_construct-the-minimum-bitwise-array-i.md) | Easy | `新题2023+` | 86.9% | 21 | Primary |
| 3158 | [求出出现两次数字的 XOR 值](../problems/algorithms/3000-3499/3158_find-the-xor-of-numbers-which-appear-twice.md) | Easy | `新题2023+` | 79.6% | 36 | Primary |
| 2917 | [找出数组中的 K-or 值](../problems/algorithms/2500-2999/2917_find-the-k-or-of-an-array.md) | Easy | `新题2023+` | 80.5% | 32 | Primary |
| 3022 | [给定操作次数内使剩余元素的或值最小](../problems/algorithms/3000-3499/3022_minimize-or-of-remaining-elements-using-operations.md) | Hard | `新题2023+` | 41.0% | 26 | Primary |
| 3171 | [找到按位或最接近 K 的子数组](../problems/algorithms/3000-3499/3171_find-subarray-with-bitwise-or-closest-to-k.md) | Hard | `新题2023+` | 45.4% | 67 | Secondary |
| 2935 | [找出强数对的最大异或值 II](../problems/algorithms/2500-2999/2935_maximum-strong-pair-xor-ii.md) | Hard | `新题2023+` | 43.3% | 20 | Secondary |
| 2932 | [找出强数对的最大异或值 I](../problems/algorithms/2500-2999/2932_maximum-strong-pair-xor-i.md) | Easy | `新题2023+` | 76.5% | 11 | Secondary |
| 3117 | [划分数组得到最小的值之和](../problems/algorithms/3000-3499/3117_minimum-sum-of-values-by-dividing-array.md) | Hard | `新题2023+` | 47.3% | 43 | Secondary |
| 2897 | [对数组执行操作使平方和最大](../problems/algorithms/2500-2999/2897_apply-operations-on-array-to-maximize-sum-of-squares.md) | Hard | `新题2023+` | 67.9% | 33 | Primary |
| 2939 | [最大异或乘积](../problems/algorithms/2500-2999/2939_maximum-xor-product.md) | Medium | `新题2023+` | 33.9% | 21 | Primary |
| 2997 | [使数组异或和等于 K 的最少操作次数](../problems/algorithms/2500-2999/2997_minimum-number-of-operations-to-make-array-xor-equal-to-k.md) | Medium | `新题2023+` | 86.6% | 16 | Primary |
| 3209 | [子数组按位与值为 K 的数目](../problems/algorithms/3000-3499/3209_number-of-subarrays-with-and-value-of-k.md) | Hard | `新题2023+` | 36.3% | 25 | Secondary |
| 3702 | [按位异或非零的最长子序列](../problems/algorithms/3500-3999/3702_longest-subsequence-with-non-zero-bitwise-xor.md) | Medium | `新题2023+` | 60.7% | 13 | Primary |
| 2980 | [检查按位或是否存在尾随零](../problems/algorithms/2500-2999/2980_check-if-bitwise-or-has-trailing-zeros.md) | Easy | `新题2023+` | 79.2% | 11 | Primary |
| 3811 | [交替按位异或分割的数目](../problems/algorithms/3500-3999/3811_number-of-alternating-xor-partitions.md) | Medium | `新题2023+` | 42.2% | 11 | Primary |
| 3806 | [增加操作后最大按位与的结果](../problems/algorithms/3500-3999/3806_maximum-bitwise-and-after-increment-operations.md) | Hard | `新题2023+` | 46.7% | 7 | Primary |
| 3849 | [重新排列后的最大按位异或值](../problems/algorithms/3500-3999/3849_maximum-bitwise-xor-after-rearrangement.md) | Medium | `新题2023+` | 77.6% | 7 | Primary |
| 3688 | [偶数的按位或运算](../problems/algorithms/3500-3999/3688_bitwise-or-of-even-numbers-in-an-array.md) | Easy | `新题2023+` | 85.8% | 3 | Primary |
| 3149 | [找出分数最低的排列](../problems/algorithms/3000-3499/3149_find-the-minimum-cost-array-permutation.md) | Hard | `新题2023+` | 40.7% | 18 | Secondary |
| 3133 | [数组最后一个元素的最小值](../problems/algorithms/3000-3499/3133_minimum-array-end.md) | Medium | `新题2023+` | 54.0% | 71 | Primary |
| 3097 | [或值至少为 K 的最短子数组 II](../problems/algorithms/3000-3499/3097_shortest-subarray-with-or-at-least-k-ii.md) | Medium | `新题2023+` | 51.8% | 55 | Secondary |
| 3095 | [或值至少为 K 的最短子数组 I](../problems/algorithms/3000-3499/3095_shortest-subarray-with-or-at-least-k-i.md) | Easy | `新题2023+` | 59.2% | 43 | Secondary |
| 2871 | [将数组分割成最多数目的子数组](../problems/algorithms/2500-2999/2871_split-array-into-maximum-number-of-subarrays.md) | Medium | `新题2023+` | 55.6% | 23 | Secondary |
| 3644 | [排序排列](../problems/algorithms/3500-3999/3644_maximum-k-to-sort-a-permutation.md) | Medium | `新题2023+` | 55.8% | 23 | Primary |

## Canonical Classics

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 461 | [汉明距离](../problems/algorithms/0001-0499/0461_hamming-distance.md) | Easy | `已刷` | 82.1% | 791 | Primary |
| 2546 | [执行逐位运算使字符串相等](../problems/algorithms/2500-2999/2546_apply-bitwise-operations-to-make-strings-equal.md) | Medium | `已刷` | 47.8% | 35 | Primary |
| 146 | [LRU 缓存](../problems/algorithms/0001-0499/0146_lru-cache.md) | Medium | `已刷` | 55.8% | 3945 | Primary |
| 460 | [LFU 缓存](../problems/algorithms/0001-0499/0460_lfu-cache.md) | Hard | `未刷` | 49.7% | 926 | Primary |
| 981 | [基于时间的键值存储](../problems/algorithms/0500-0999/0981_time-based-key-value-store.md) | Medium | `未刷` | 53.9% | 294 | Primary |
| 2172 | [数组的最大与和](../problems/algorithms/2000-2499/2172_maximum-and-sum-of-array.md) | Hard | `已刷` | 55.2% | 74 | Primary |
| 1146 | [快照数组](../problems/algorithms/1000-1499/1146_snapshot-array.md) | Medium | `已刷` | 39.1% | 244 | Primary |
| 面试题 16.25 | [LRU 缓存](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_16_25_lru-cache-lcci.md) | Medium | `未刷` | 55.9% | 212 | Primary |
| 3315 | [构造最小位运算数组 II](../problems/algorithms/3000-3499/3315_construct-the-minimum-bitwise-array-ii.md) | Medium | `新题2023+` | 77.3% | 26 | Primary |
| 2044 | [统计按位或能得到最大值的子集数目](../problems/algorithms/2000-2499/2044_count-number-of-maximum-bitwise-or-subsets.md) | Medium | `已刷` | 83.6% | 180 | Primary |
| 898 | [子数组按位或操作](../problems/algorithms/0500-0999/0898_bitwise-ors-of-subarrays.md) | Medium | `未刷` | 44.9% | 174 | Secondary |
| 3314 | [构造最小位运算数组 I](../problems/algorithms/3000-3499/3314_construct-the-minimum-bitwise-array-i.md) | Easy | `新题2023+` | 86.9% | 21 | Primary |
| 2411 | [按位或最大的最小子数组长度](../problems/algorithms/2000-2499/2411_smallest-subarrays-with-maximum-bitwise-or.md) | Medium | `已刷` | 54.9% | 83 | Secondary |
| 2419 | [按位与最大的最长子数组](../problems/algorithms/2000-2499/2419_longest-subarray-with-maximum-bitwise-and.md) | Medium | `已刷` | 51.6% | 52 | Secondary |
| 201 | [数字范围按位与](../problems/algorithms/0001-0499/0201_bitwise-and-of-numbers-range.md) | Medium | `已刷` | 56.7% | 603 | Primary |
| 1707 | [与数组中元素的最大异或值](../problems/algorithms/1500-1999/1707_maximum-xor-with-an-element-from-array.md) | Hard | `已刷` | 51.7% | 161 | Primary |
| 477 | [汉明距离总和](../problems/algorithms/0001-0499/0477_total-hamming-distance.md) | Medium | `未刷` | 61.7% | 325 | Primary |
| 2401 | [最长优雅子数组](../problems/algorithms/2000-2499/2401_longest-nice-subarray.md) | Medium | `已刷` | 58.4% | 103 | Secondary |
| 2317 | [操作后的最大异或和](../problems/algorithms/2000-2499/2317_maximum-xor-after-operations.md) | Medium | `已刷` | 85.9% | 62 | Primary |
| 2429 | [最小异或](../problems/algorithms/2000-2499/2429_minimize-xor.md) | Medium | `已刷` | 49.9% | 42 | Primary |
| 2220 | [转换数字的最少位翻转次数](../problems/algorithms/2000-2499/2220_minimum-bit-flips-to-convert-number.md) | Easy | `已刷` | 85.4% | 37 | Primary |
| 3158 | [求出出现两次数字的 XOR 值](../problems/algorithms/3000-3499/3158_find-the-xor-of-numbers-which-appear-twice.md) | Easy | `新题2023+` | 79.6% | 36 | Primary |
| 2433 | [找出前缀异或的原始数组](../problems/algorithms/2000-2499/2433_find-the-original-array-of-prefix-xor.md) | Medium | `已刷` | 86.4% | 33 | Primary |
| 2917 | [找出数组中的 K-or 值](../problems/algorithms/2500-2999/2917_find-the-k-or-of-an-array.md) | Easy | `新题2023+` | 80.5% | 32 | Primary |
| 2275 | [按位与结果大于零的最长组合](../problems/algorithms/2000-2499/2275_largest-combination-with-bitwise-and-greater-than-zero.md) | Medium | `已刷` | 73.6% | 87 | Primary |

## Complete Problem Index

### cache_ring_buffer_and_o1_structures

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 146 | [LRU 缓存](../problems/algorithms/0001-0499/0146_lru-cache.md) | Medium | `已刷` | 55.8% | 3945 | Primary |
| 155 | [最小栈](../problems/algorithms/0001-0499/0155_min-stack.md) | Medium | `已刷` | 62.9% | 2128 | Primary |
| 173 | [二叉搜索树迭代器](../problems/algorithms/0001-0499/0173_binary-search-tree-iterator.md) | Medium | `已刷` | 83.0% | 864 | Secondary |
| 208 | [实现 Trie (前缀树)](../problems/algorithms/0001-0499/0208_implement-trie-prefix-tree.md) | Medium | `已刷` | 72.4% | 2013 | Secondary |
| 211 | [添加与搜索单词 - 数据结构设计](../problems/algorithms/0001-0499/0211_design-add-and-search-words-data-structure.md) | Medium | `已刷` | 52.0% | 652 | Secondary |
| 225 | [用队列实现栈](../problems/algorithms/0001-0499/0225_implement-stack-using-queues.md) | Easy | `已刷` | 65.1% | 1012 | Primary |
| 232 | [用栈实现队列](../problems/algorithms/0001-0499/0232_implement-queue-using-stacks.md) | Easy | `已刷` | 67.8% | 1306 | Primary |
| 239 | [滑动窗口最大值](../problems/algorithms/0001-0499/0239_sliding-window-maximum.md) | Hard | `已刷` | 50.4% | 3622 | Secondary |
| 284 | [窥视迭代器](../problems/algorithms/0001-0499/0284_peeking-iterator.md) | Medium | `未刷` | 76.2% | 227 | Primary |
| 295 | [数据流的中位数](../problems/algorithms/0001-0499/0295_find-median-from-data-stream.md) | Hard | `已刷` | 60.1% | 1313 | Secondary |
| 303 | [区域和检索 - 数组不可变](../problems/algorithms/0001-0499/0303_range-sum-query-immutable.md) | Easy | `已刷` | 79.8% | 759 | Secondary |
| 304 | [二维区域和检索 - 矩阵不可变](../problems/algorithms/0001-0499/0304_range-sum-query-2d-immutable.md) | Medium | `未刷` | 64.0% | 661 | Secondary |
| 307 | [区域和检索 - 数组可修改](../problems/algorithms/0001-0499/0307_range-sum-query-mutable.md) | Medium | `未刷` | 54.5% | 805 | Secondary |
| 341 | [扁平化嵌套列表迭代器](../problems/algorithms/0001-0499/0341_flatten-nested-list-iterator.md) | Medium | `未刷` | 72.9% | 586 | Secondary |
| 355 | [设计推特](../problems/algorithms/0001-0499/0355_design-twitter.md) | Medium | `未刷` | 42.2% | 436 | Primary |
| 380 | [O(1) 时间插入、删除和获取随机元素](../problems/algorithms/0001-0499/0380_insert-delete-getrandom-o1.md) | Medium | `未刷` | 53.0% | 1032 | Secondary |
| 381 | [O(1) 时间插入、删除和获取随机元素 - 允许重复](../problems/algorithms/0001-0499/0381_insert-delete-getrandom-o1-duplicates-allowed.md) | Hard | `未刷` | 41.7% | 300 | Secondary |
| 384 | [打乱数组](../problems/algorithms/0001-0499/0384_shuffle-an-array.md) | Medium | `未刷` | 62.6% | 376 | Secondary |
| 387 | [字符串中的第一个唯一字符](../problems/algorithms/0001-0499/0387_first-unique-character-in-a-string.md) | Easy | `已刷` | 57.9% | 805 | Primary |
| 430 | [扁平化多级双向链表](../problems/algorithms/0001-0499/0430_flatten-a-multilevel-doubly-linked-list.md) | Medium | `未刷` | 60.1% | 465 | Secondary |
| 432 | [全 O(1) 的数据结构](../problems/algorithms/0001-0499/0432_all-oone-data-structure.md) | Hard | `未刷` | 46.4% | 350 | Primary |
| 460 | [LFU 缓存](../problems/algorithms/0001-0499/0460_lfu-cache.md) | Hard | `未刷` | 49.7% | 926 | Primary |
| 622 | [设计循环队列](../problems/algorithms/0500-0999/0622_design-circular-queue.md) | Medium | `未刷` | 47.3% | 606 | Primary |
| 641 | [设计循环双端队列](../problems/algorithms/0500-0999/0641_design-circular-deque.md) | Medium | `未刷` | 56.4% | 264 | Primary |
| 649 | [Dota2 参议院](../problems/algorithms/0500-0999/0649_dota2-senate.md) | Medium | `未刷` | 50.3% | 422 | Secondary |
| 676 | [实现一个魔法字典](../problems/algorithms/0500-0999/0676_implement-magic-dictionary.md) | Medium | `未刷` | 67.1% | 269 | Secondary |
| 677 | [键值映射](../problems/algorithms/0500-0999/0677_map-sum-pairs.md) | Medium | `未刷` | 65.2% | 268 | Secondary |
| 703 | [数据流中的第 K 大元素](../problems/algorithms/0500-0999/0703_kth-largest-element-in-a-stream.md) | Easy | `未刷` | 53.7% | 542 | Secondary |
| 705 | [设计哈希集合](../problems/algorithms/0500-0999/0705_design-hashset.md) | Easy | `未刷` | 65.1% | 378 | Secondary |
| 706 | [设计哈希映射](../problems/algorithms/0500-0999/0706_design-hashmap.md) | Easy | `未刷` | 65.1% | 469 | Primary |
| 707 | [设计链表](../problems/algorithms/0500-0999/0707_design-linked-list.md) | Medium | `未刷` | 34.7% | 1247 | Primary |
| 715 | [Range 模块](../problems/algorithms/0500-0999/0715_range-module.md) | Hard | `未刷` | 55.0% | 305 | Secondary |
| 745 | [前缀和后缀搜索](../problems/algorithms/0500-0999/0745_prefix-and-suffix-search.md) | Hard | `未刷` | 43.9% | 223 | Secondary |
| 855 | [考场就座](../problems/algorithms/0500-0999/0855_exam-room.md) | Medium | `未刷` | 49.6% | 310 | Primary |
| 862 | [和至少为 K 的最短子数组](../problems/algorithms/0500-0999/0862_shortest-subarray-with-sum-at-least-k.md) | Hard | `未刷` | 29.4% | 823 | Secondary |
| 895 | [最大频率栈](../problems/algorithms/0500-0999/0895_maximum-frequency-stack.md) | Hard | `未刷` | 64.7% | 455 | Primary |
| 900 | [RLE 迭代器](../problems/algorithms/0500-0999/0900_rle-iterator.md) | Medium | `未刷` | 53.8% | 69 | Primary |
| 901 | [股票价格跨度](../problems/algorithms/0500-0999/0901_online-stock-span.md) | Medium | `未刷` | 64.5% | 532 | Secondary |
| 911 | [在线选举](../problems/algorithms/0500-0999/0911_online-election.md) | Medium | `未刷` | 55.5% | 196 | Secondary |
| 918 | [环形子数组的最大和](../problems/algorithms/0500-0999/0918_maximum-sum-circular-subarray.md) | Medium | `未刷` | 47.2% | 917 | Secondary |
| 919 | [完全二叉树插入器](../problems/algorithms/0500-0999/0919_complete-binary-tree-inserter.md) | Medium | `未刷` | 67.7% | 186 | Secondary |
| 933 | [最近的请求次数](../problems/algorithms/0500-0999/0933_number-of-recent-calls.md) | Easy | `未刷` | 78.0% | 294 | Secondary |
| 936 | [戳印序列](../problems/algorithms/0500-0999/0936_stamping-the-sequence.md) | Hard | `未刷` | 52.0% | 109 | Secondary |
| 950 | [按递增顺序显示卡牌](../problems/algorithms/0500-0999/0950_reveal-cards-in-increasing-order.md) | Medium | `未刷` | 80.5% | 264 | Primary |
| 981 | [基于时间的键值存储](../problems/algorithms/0500-0999/0981_time-based-key-value-store.md) | Medium | `未刷` | 53.9% | 294 | Primary |
| 1032 | [字符流](../problems/algorithms/1000-1499/1032_stream-of-characters.md) | Hard | `已刷` | 57.3% | 193 | Secondary |
| 1146 | [快照数组](../problems/algorithms/1000-1499/1146_snapshot-array.md) | Medium | `已刷` | 39.1% | 244 | Primary |
| 1157 | [子数组中占绝大多数的元素](../problems/algorithms/1000-1499/1157_online-majority-element-in-subarray.md) | Hard | `已刷` | 47.4% | 182 | Secondary |
| 1172 | [餐盘栈](../problems/algorithms/1000-1499/1172_dinner-plate-stacks.md) | Hard | `已刷` | 39.6% | 127 | Primary |
| 1206 | [设计跳表](../problems/algorithms/1000-1499/1206_design-skiplist.md) | Hard | `未刷` | 69.0% | 353 | Primary |
| 1261 | [在受污染的二叉树中查找元素](../problems/algorithms/1000-1499/1261_find-elements-in-a-contaminated-binary-tree.md) | Medium | `已刷` | 79.5% | 87 | Secondary |
| 1286 | [字母组合迭代器](../problems/algorithms/1000-1499/1286_iterator-for-combination.md) | Medium | `已刷` | 68.6% | 86 | Primary |
| 1348 | [推文计数](../problems/algorithms/1000-1499/1348_tweet-counts-per-frequency.md) | Medium | `已刷` | 39.6% | 39 | Secondary |
| 1352 | [最后 K 个数的乘积](../problems/algorithms/1000-1499/1352_product-of-the-last-k-numbers.md) | Medium | `已刷` | 56.5% | 144 | Secondary |
| 1357 | [每隔 n 个顾客打折](../problems/algorithms/1000-1499/1357_apply-discount-every-n-orders.md) | Medium | `已刷` | 63.3% | 28 | Primary |
| 1381 | [设计一个支持增量操作的栈](../problems/algorithms/1000-1499/1381_design-a-stack-with-increment-operation.md) | Medium | `已刷` | 72.5% | 118 | Primary |
| 1396 | [设计地铁系统](../problems/algorithms/1000-1499/1396_design-underground-system.md) | Medium | `已刷` | 44.0% | 126 | Primary |
| 1425 | [带限制的子序列和](../problems/algorithms/1000-1499/1425_constrained-subsequence-sum.md) | Hard | `已刷` | 50.3% | 153 | Secondary |
| 1438 | [绝对差不超过限制的最长连续子数组](../problems/algorithms/1000-1499/1438_longest-continuous-subarray-with-absolute-diff-less-than-or-equal-to-limit.md) | Medium | `已刷` | 54.5% | 474 | Secondary |
| 1472 | [设计浏览器历史记录](../problems/algorithms/1000-1499/1472_design-browser-history.md) | Medium | `已刷` | 70.0% | 146 | Secondary |
| 1476 | [子矩形查询](../problems/algorithms/1000-1499/1476_subrectangle-queries.md) | Medium | `已刷` | 86.9% | 47 | Secondary |
| 1499 | [满足不等式的最大值](../problems/algorithms/1000-1499/1499_max-value-of-equation.md) | Hard | `已刷` | 49.1% | 197 | Secondary |
| 1600 | [王位继承顺序](../problems/algorithms/1500-1999/1600_throne-inheritance.md) | Medium | `已刷` | 69.4% | 110 | Secondary |
| 1603 | [设计停车系统](../problems/algorithms/1500-1999/1603_design-parking-system.md) | Easy | `已刷` | 83.0% | 152 | Primary |
| 1622 | [奇妙序列](../problems/algorithms/1500-1999/1622_fancy-sequence.md) | Hard | `已刷` | 29.7% | 117 | Secondary |
| 1656 | [设计有序流](../problems/algorithms/1500-1999/1656_design-an-ordered-stream.md) | Easy | `已刷` | 85.6% | 116 | Secondary |
| 1670 | [设计前中后队列](../problems/algorithms/1500-1999/1670_design-front-middle-back-queue.md) | Medium | `已刷` | 59.9% | 116 | Primary |
| 1696 | [跳跃游戏 VI](../problems/algorithms/1500-1999/1696_jump-game-vi.md) | Medium | `已刷` | 44.8% | 262 | Secondary |
| 1700 | [无法吃午餐的学生数量](../problems/algorithms/1500-1999/1700_number-of-students-unable-to-eat-lunch.md) | Easy | `已刷` | 73.2% | 195 | Primary |
| 1797 | [设计一个验证系统](../problems/algorithms/1500-1999/1797_design-authentication-manager.md) | Medium | `已刷` | 64.6% | 95 | Primary |
| 1823 | [找出游戏的获胜者](../problems/algorithms/1500-1999/1823_find-the-winner-of-the-circular-game.md) | Medium | `已刷` | 77.3% | 239 | Primary |
| 1825 | [求出 MK 平均值](../problems/algorithms/1500-1999/1825_finding-mk-average.md) | Hard | `已刷` | 43.4% | 112 | Secondary |
| 1845 | [座位预约管理系统](../problems/algorithms/1500-1999/1845_seat-reservation-manager.md) | Medium | `已刷` | 57.5% | 66 | Secondary |
| 1865 | [找出和为指定值的下标对](../problems/algorithms/1500-1999/1865_finding-pairs-with-a-certain-sum.md) | Medium | `已刷` | 58.5% | 44 | Primary |
| 1912 | [设计电影租借系统](../problems/algorithms/1500-1999/1912_design-movie-rental-system.md) | Hard | `已刷` | 38.5% | 84 | Primary |
| 1993 | [树上的操作](../problems/algorithms/1500-1999/1993_operations-on-tree.md) | Medium | `已刷` | 53.5% | 87 | Secondary |
| 2013 | [检测正方形](../problems/algorithms/2000-2499/2013_detect-squares.md) | Medium | `已刷` | 56.8% | 138 | Secondary |
| 2034 | [股票价格波动](../problems/algorithms/2000-2499/2034_stock-price-fluctuation.md) | Medium | `已刷` | 48.6% | 207 | Secondary |
| 2043 | [简易银行系统](../problems/algorithms/2000-2499/2043_simple-bank-system.md) | Medium | `已刷` | 67.2% | 75 | Primary |
| 2069 | [模拟行走机器人 II](../problems/algorithms/2000-2499/2069_walking-robot-simulation-ii.md) | Medium | `已刷` | 31.6% | 40 | Primary |
| 2071 | [你可以安排的最多任务数目](../problems/algorithms/2000-2499/2071_maximum-number-of-tasks-you-can-assign.md) | Hard | `已刷` | 43.3% | 176 | Secondary |
| 2073 | [买票需要的时间](../problems/algorithms/2000-2499/2073_time-needed-to-buy-tickets.md) | Easy | `已刷` | 70.3% | 100 | Primary |
| 2102 | [序列顺序查询](../problems/algorithms/2000-2499/2102_sequentially-ordinal-rank-tracker.md) | Hard | `已刷` | 58.2% | 37 | Secondary |
| 2166 | [设计位集](../problems/algorithms/2000-2499/2166_design-bitset.md) | Medium | `已刷` | 35.4% | 46 | Primary |
| 2227 | [加密解密字符串](../problems/algorithms/2000-2499/2227_encrypt-and-decrypt-strings.md) | Hard | `已刷` | 41.7% | 42 | Secondary |
| 2241 | [设计一个 ATM 机器](../problems/algorithms/2000-2499/2241_design-an-atm-machine.md) | Medium | `已刷` | 52.1% | 45 | Secondary |
| 2276 | [统计区间中的整数数目](../problems/algorithms/2000-2499/2276_count-integers-in-intervals.md) | Hard | `已刷` | 49.7% | 113 | Secondary |
| 2296 | [设计一个文本编辑器](../problems/algorithms/2000-2499/2296_design-a-text-editor.md) | Hard | `已刷` | 55.3% | 81 | Primary |
| 2327 | [知道秘密的人数](../problems/algorithms/2000-2499/2327_number-of-people-aware-of-a-secret.md) | Medium | `已刷` | 50.6% | 150 | Secondary |
| 2336 | [无限集中的最小数字](../problems/algorithms/2000-2499/2336_smallest-number-in-infinite-set.md) | Medium | `已刷` | 71.2% | 113 | Primary |
| 2349 | [设计数字容器系统](../problems/algorithms/2000-2499/2349_design-a-number-container-system.md) | Medium | `已刷` | 49.8% | 62 | Primary |
| 2353 | [设计食物评分系统](../problems/algorithms/2000-2499/2353_design-a-food-rating-system.md) | Medium | `已刷` | 42.6% | 67 | Primary |
| 2398 | [预算内的最多机器人数目](../problems/algorithms/2000-2499/2398_maximum-number-of-robots-within-budget.md) | Hard | `已刷` | 45.3% | 94 | Secondary |
| 2408 | [设计 SQL](../problems/algorithms/2000-2499/2408_design-sql.md) | Medium | `未刷` | 32.8% | 2 | Secondary |
| 2444 | [统计定界子数组的数目](../problems/algorithms/2000-2499/2444_count-subarrays-with-fixed-bounds.md) | Hard | `已刷` | 59.4% | 168 | Secondary |
| 2502 | [设计内存分配器](../problems/algorithms/2500-2999/2502_design-memory-allocator.md) | Medium | `已刷` | 61.0% | 61 | Primary |
| 2526 | [找到数据流中的连续整数](../problems/algorithms/2500-2999/2526_find-consecutive-integers-from-a-data-stream.md) | Medium | `已刷` | 56.1% | 8 | Secondary |
| 2528 | [最大化城市的最小电量](../problems/algorithms/2500-2999/2528_maximize-the-minimum-powered-city.md) | Hard | `已刷` | 51.4% | 98 | Secondary |
| 2642 | [设计可以求最短路径的图类](../problems/algorithms/2500-2999/2642_design-graph-with-shortest-path-calculator.md) | Hard | `已刷` | 67.1% | 75 | Secondary |
| 2671 | [频率跟踪器](../problems/algorithms/2500-2999/2671_frequency-tracker.md) | Medium | `已刷` | 42.4% | 51 | Primary |
| 2762 | [不间断子数组](../problems/algorithms/2500-2999/2762_continuous-subarrays.md) | Medium | `已刷` | 58.1% | 95 | Secondary |
| 2944 | [购买水果需要的最少金币数](../problems/algorithms/2500-2999/2944_minimum-number-of-coins-for-fruits.md) | Medium | `新题2023+` | 70.8% | 80 | Secondary |
| 3242 | [设计相邻元素求和服务](../problems/algorithms/3000-3499/3242_design-neighbor-sum-service.md) | Easy | `新题2023+` | 84.3% | 25 | Secondary |
| 3408 | [设计任务管理器](../problems/algorithms/3000-3499/3408_design-task-manager.md) | Medium | `新题2023+` | 45.3% | 28 | Primary |
| 3420 | [统计 K 次操作以内得到非递减子数组的数目](../problems/algorithms/3000-3499/3420_count-non-decreasing-subarrays-after-k-operations.md) | Hard | `新题2023+` | 54.1% | 25 | Secondary |
| 3484 | [设计电子表格](../problems/algorithms/3000-3499/3484_design-spreadsheet.md) | Medium | `新题2023+` | 68.7% | 20 | Secondary |
| 3507 | [移除最小数对使数组有序 I](../problems/algorithms/3500-3999/3507_minimum-pair-removal-to-sort-array-i.md) | Easy | `新题2023+` | 59.8% | 34 | Primary |
| 3508 | [设计路由器](../problems/algorithms/3500-3999/3508_implement-router.md) | Medium | `新题2023+` | 39.0% | 40 | Secondary |
| 3510 | [移除最小数对使数组有序 II](../problems/algorithms/3500-3999/3510_minimum-pair-removal-to-sort-array-ii.md) | Hard | `新题2023+` | 46.9% | 40 | Primary |
| 3578 | [统计极差最大为 K 的分割方式数](../problems/algorithms/3500-3999/3578_count-partitions-with-max-min-difference-at-most-k.md) | Medium | `新题2023+` | 57.4% | 61 | Secondary |
| 3589 | [计数质数间隔平衡子数组](../problems/algorithms/3500-3999/3589_count-prime-gap-balanced-subarrays.md) | Medium | `新题2023+` | 48.6% | 8 | Secondary |
| 3829 | [设计共享出行系统](../problems/algorithms/3500-3999/3829_design-ride-sharing-system.md) | Medium | `新题2023+` | 67.4% | 5 | Secondary |
| 3835 | [开销小于等于 K 的子数组数目](../problems/algorithms/3500-3999/3835_count-subarrays-with-cost-less-than-or-equal-to-k.md) | Medium | `新题2023+` | 54.2% | 10 | Secondary |
| 3885 | [设计事件管理器](../problems/algorithms/3500-3999/3885_design-event-manager.md) | Medium | `新题2023+` | 45.7% | 5 | Primary |
| 3948 | [字典序最大的 MEX 数组](../problems/algorithms/3500-3999/3948_lexicographically-maximum-mex-array.md) | Hard | `新题2023+` | 63.4% | 2 | Secondary |
| LCP 23 | [魔术排列](../problems/cn_special/LCP/LCP_23_er94lq.md) | Medium | `未刷` | 38.7% | 25 | Primary |
| LCP 27 | [黑盒光线反射](../problems/cn_special/LCP/LCP_27_IQvJ9i.md) | Hard | `未刷` | 36.3% | 22 | Secondary |
| LCR 013 | [二维区域和检索 - 矩阵不可变](../problems/cn_special/LCR/LCR_013_O4NDxx.md) | Medium | `未刷` | 69.0% | 98 | Secondary |
| LCR 028 | [扁平化多级双向链表](../problems/cn_special/LCR/LCR_028_Qv1Da2.md) | Medium | `未刷` | 60.7% | 90 | Secondary |
| LCR 030 | [O(1) 时间插入、删除和获取随机元素](../problems/cn_special/LCR/LCR_030_FortPu.md) | Medium | `未刷` | 54.1% | 83 | Secondary |
| LCR 031 | [LRU 缓存](../problems/cn_special/LCR/LCR_031_OrIXps.md) | Medium | `未刷` | 55.7% | 119 | Primary |
| LCR 041 | [数据流中的移动平均值](../problems/cn_special/LCR/LCR_041_qIsx9U.md) | Easy | `未刷` | 77.0% | 113 | Secondary |
| LCR 042 | [最近的请求次数](../problems/cn_special/LCR/LCR_042_H8086Q.md) | Easy | `未刷` | 81.9% | 52 | Secondary |
| LCR 043 | [完全二叉树插入器](../problems/cn_special/LCR/LCR_043_NaqhDT.md) | Medium | `未刷` | 63.6% | 69 | Secondary |
| LCR 055 | [二叉搜索树迭代器](../problems/cn_special/LCR/LCR_055_kTOapQ.md) | Medium | `未刷` | 85.0% | 60 | Secondary |
| LCR 059 | [数据流中的第 K 大元素](../problems/cn_special/LCR/LCR_059_jBjn9C.md) | Easy | `未刷` | 62.3% | 65 | Secondary |
| LCR 062 | [实现 Trie (前缀树)](../problems/cn_special/LCR/LCR_062_QC3q1f.md) | Medium | `未刷` | 75.0% | 69 | Secondary |
| LCR 064 | [实现一个魔法字典](../problems/cn_special/LCR/LCR_064_US1pGT.md) | Medium | `未刷` | 61.4% | 55 | Secondary |
| LCR 066 | [ 键值映射](../problems/cn_special/LCR/LCR_066_z1R5dt.md) | Medium | `未刷` | 64.8% | 33 | Secondary |
| LCR 125 | [图书整理 II](../problems/cn_special/LCR/LCR_125_yong-liang-ge-zhan-shi-xian-dui-lie-lcof.md) | Easy | `未刷` | 70.4% | 808 | Primary |
| LCR 147 | [最小栈](../problems/cn_special/LCR/LCR_147_bao-han-minhan-shu-de-zhan-lcof.md) | Easy | `未刷` | 55.4% | 549 | Primary |
| LCR 155 | [将二叉搜索树转化为排序的双向链表](../problems/cn_special/LCR/LCR_155_er-cha-sou-suo-shu-yu-shuang-xiang-lian-biao-lcof.md) | Medium | `未刷` | 65.6% | 768 | Secondary |
| LCR 160 | [数据流中的中位数](../problems/cn_special/LCR/LCR_160_shu-ju-liu-zhong-de-zhong-wei-shu-lcof.md) | Hard | `未刷` | 58.2% | 484 | Secondary |
| LCR 169 | [招式拆解 II](../problems/cn_special/LCR/LCR_169_di-yi-ge-zhi-chu-xian-yi-ci-de-zi-fu-lcof.md) | Easy | `未刷` | 61.9% | 369 | Primary |
| LCR 183 | [望远镜中最高的海拔](../problems/cn_special/LCR/LCR_183_hua-dong-chuang-kou-de-zui-da-zhi-lcof.md) | Hard | `未刷` | 44.6% | 659 | Secondary |
| LCR 184 | [设计自助结算系统](../problems/cn_special/LCR/LCR_184_dui-lie-de-zui-da-zhi-lcof.md) | Medium | `未刷` | 48.1% | 541 | Secondary |
| 面试题 03.01 | [三合一](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_03_01_three-in-one-lcci.md) | Easy | `未刷` | 54.4% | 83 | Primary |
| 面试题 03.02 | [栈的最小值](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_03_02_min-stack-lcci.md) | Easy | `未刷` | 63.1% | 109 | Primary |
| 面试题 03.03 | [堆盘子](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_03_03_stack-of-plates-lcci.md) | Medium | `未刷` | 39.4% | 66 | Primary |
| 面试题 03.04 | [化栈为队](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_03_04_implement-queue-using-stacks-lcci.md) | Easy | `未刷` | 71.9% | 85 | Primary |
| 面试题 03.05 | [栈排序](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_03_05_sort-of-stacks-lcci.md) | Medium | `未刷` | 54.2% | 114 | Secondary |
| 面试题 03.06 | [动物收容所](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_03_06_animal-shelter-lcci.md) | Easy | `未刷` | 58.7% | 58 | Primary |
| 面试题 16.02 | [单词频率](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_16_02_words-frequency-lcci.md) | Medium | `未刷` | 77.6% | 47 | Secondary |
| 面试题 16.09 | [运算](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_16_09_operations-lcci.md) | Medium | `未刷` | 58.1% | 33 | Primary |
| 面试题 16.25 | [LRU 缓存](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_16_25_lru-cache-lcci.md) | Medium | `未刷` | 55.9% | 212 | Primary |
| 面试题 17.20 | [连续中值](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_17_20_continuous-median-lcci.md) | Hard | `未刷` | 59.9% | 42 | Secondary |

### bit_manipulation_bitmask_and_registers

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 29 | [两数相除](../problems/algorithms/0001-0499/0029_divide-two-integers.md) | Medium | `已刷` | 22.6% | 1360 | Primary |
| 67 | [二进制求和](../problems/algorithms/0001-0499/0067_add-binary.md) | Medium | `已刷` | 54.6% | 1412 | Primary |
| 78 | [子集](../problems/algorithms/0001-0499/0078_subsets.md) | Medium | `已刷` | 81.7% | 2707 | Primary |
| 89 | [格雷编码](../problems/algorithms/0001-0499/0089_gray-code.md) | Medium | `已刷` | 75.3% | 731 | Primary |
| 90 | [子集 II](../problems/algorithms/0001-0499/0090_subsets-ii.md) | Medium | `已刷` | 64.0% | 1377 | Primary |
| 136 | [只出现一次的数字](../problems/algorithms/0001-0499/0136_single-number.md) | Easy | `已刷` | 77.2% | 3536 | Primary |
| 137 | [只出现一次的数字 II](../problems/algorithms/0001-0499/0137_single-number-ii.md) | Medium | `已刷` | 72.6% | 1390 | Primary |
| 187 | [重复的DNA序列](../problems/algorithms/0001-0499/0187_repeated-dna-sequences.md) | Medium | `已刷` | 55.7% | 638 | Secondary |
| 190 | [颠倒二进制位](../problems/algorithms/0001-0499/0190_reverse-bits.md) | Easy | `已刷` | 75.0% | 801 | Primary |
| 191 | [位1的个数](../problems/algorithms/0001-0499/0191_number-of-1-bits.md) | Easy | `已刷` | 79.8% | 719 | Primary |
| 201 | [数字范围按位与](../problems/algorithms/0001-0499/0201_bitwise-and-of-numbers-range.md) | Medium | `已刷` | 56.7% | 603 | Primary |
| 222 | [完全二叉树的节点个数](../problems/algorithms/0001-0499/0222_count-complete-tree-nodes.md) | Medium | `已刷` | 81.4% | 1340 | Primary |
| 231 | [2 的幂](../problems/algorithms/0001-0499/0231_power-of-two.md) | Easy | `已刷` | 49.8% | 829 | Primary |
| 260 | [只出现一次的数字 III](../problems/algorithms/0001-0499/0260_single-number-iii.md) | Medium | `未刷` | 69.4% | 990 | Primary |
| 268 | [丢失的数字](../problems/algorithms/0001-0499/0268_missing-number.md) | Easy | `已刷` | 68.2% | 930 | Primary |
| 287 | [寻找重复数](../problems/algorithms/0001-0499/0287_find-the-duplicate-number.md) | Medium | `未刷` | 68.3% | 2854 | Primary |
| 318 | [最大单词长度乘积](../problems/algorithms/0001-0499/0318_maximum-product-of-word-lengths.md) | Medium | `未刷` | 71.8% | 549 | Primary |
| 338 | [比特位计数](../problems/algorithms/0001-0499/0338_counting-bits.md) | Easy | `未刷` | 78.9% | 1448 | Primary |
| 342 | [4的幂](../problems/algorithms/0001-0499/0342_power-of-four.md) | Easy | `已刷` | 54.1% | 427 | Primary |
| 371 | [两整数之和](../problems/algorithms/0001-0499/0371_sum-of-two-integers.md) | Medium | `已刷` | 63.3% | 791 | Primary |
| 389 | [找不同](../problems/algorithms/0001-0499/0389_find-the-difference.md) | Easy | `已刷` | 61.9% | 586 | Primary |
| 393 | [UTF-8 编码验证](../problems/algorithms/0001-0499/0393_utf-8-validation.md) | Medium | `未刷` | 44.2% | 209 | Primary |
| 397 | [整数替换](../problems/algorithms/0001-0499/0397_integer-replacement.md) | Medium | `未刷` | 42.4% | 340 | Primary |
| 401 | [二进制手表](../problems/algorithms/0001-0499/0401_binary-watch.md) | Easy | `已刷` | 64.8% | 479 | Primary |
| 405 | [数字转换为十六进制数](../problems/algorithms/0001-0499/0405_convert-a-number-to-hexadecimal.md) | Easy | `已刷` | 55.1% | 332 | Primary |
| 421 | [数组中两个数的最大异或值](../problems/algorithms/0001-0499/0421_maximum-xor-of-two-numbers-in-an-array.md) | Medium | `未刷` | 58.9% | 752 | Secondary |
| 461 | [汉明距离](../problems/algorithms/0001-0499/0461_hamming-distance.md) | Easy | `已刷` | 82.1% | 791 | Primary |
| 464 | [我能赢吗](../problems/algorithms/0001-0499/0464_can-i-win.md) | Medium | `未刷` | 40.9% | 596 | Secondary |
| 473 | [火柴拼正方形](../problems/algorithms/0001-0499/0473_matchsticks-to-square.md) | Medium | `未刷` | 47.3% | 591 | Primary |
| 476 | [数字的补数](../problems/algorithms/0001-0499/0476_number-complement.md) | Easy | `已刷` | 68.8% | 383 | Primary |
| 477 | [汉明距离总和](../problems/algorithms/0001-0499/0477_total-hamming-distance.md) | Medium | `未刷` | 61.7% | 325 | Primary |
| 491 | [非递减子序列](../problems/algorithms/0001-0499/0491_non-decreasing-subsequences.md) | Medium | `未刷` | 52.7% | 915 | Primary |
| 526 | [优美的排列](../problems/algorithms/0500-0999/0526_beautiful-arrangement.md) | Medium | `未刷` | 71.7% | 463 | Secondary |
| 558 | [四叉树交集](../problems/algorithms/0500-0999/0558_logical-or-of-two-binary-grids-represented-as-quad-trees.md) | Medium | `未刷` | 62.6% | 108 | Secondary |
| 638 | [大礼包](../problems/algorithms/0500-0999/0638_shopping-offers.md) | Medium | `未刷` | 62.1% | 464 | Secondary |
| 645 | [错误的集合](../problems/algorithms/0500-0999/0645_set-mismatch.md) | Easy | `未刷` | 37.5% | 464 | Primary |
| 672 | [灯泡开关 Ⅱ](../problems/algorithms/0500-0999/0672_bulb-switcher-ii.md) | Medium | `未刷` | 60.4% | 251 | Primary |
| 691 | [贴纸拼词](../problems/algorithms/0500-0999/0691_stickers-to-spell-word.md) | Hard | `未刷` | 57.1% | 329 | Secondary |
| 693 | [交替位二进制数](../problems/algorithms/0500-0999/0693_binary-number-with-alternating-bits.md) | Easy | `未刷` | 66.4% | 269 | Primary |
| 698 | [划分为k个相等的子集](../problems/algorithms/0500-0999/0698_partition-to-k-equal-sum-subsets.md) | Medium | `未刷` | 42.6% | 1171 | Secondary |
| 756 | [金字塔转换矩阵](../problems/algorithms/0500-0999/0756_pyramid-transition-matrix.md) | Medium | `未刷` | 57.9% | 131 | Primary |
| 762 | [二进制表示中质数个计算置位](../problems/algorithms/0500-0999/0762_prime-number-of-set-bits-in-binary-representation.md) | Easy | `未刷` | 76.8% | 174 | Secondary |
| 779 | [第K个语法符号](../problems/algorithms/0500-0999/0779_k-th-symbol-in-grammar.md) | Medium | `未刷` | 50.2% | 317 | Primary |
| 782 | [变为棋盘](../problems/algorithms/0500-0999/0782_transform-to-chessboard.md) | Hard | `未刷` | 62.6% | 223 | Primary |
| 784 | [字母大小写全排列](../problems/algorithms/0500-0999/0784_letter-case-permutation.md) | Medium | `未刷` | 73.1% | 623 | Primary |
| 805 | [数组的均值分割](../problems/algorithms/0500-0999/0805_split-array-with-same-average.md) | Hard | `未刷` | 42.5% | 325 | Secondary |
| 810 | [黑板异或游戏](../problems/algorithms/0500-0999/0810_chalkboard-xor-game.md) | Hard | `未刷` | 72.3% | 168 | Primary |
| 832 | [翻转图像](../problems/algorithms/0500-0999/0832_flipping-an-image.md) | Easy | `未刷` | 79.6% | 339 | Primary |
| 847 | [访问所有节点的最短路径](../problems/algorithms/0500-0999/0847_shortest-path-visiting-all-nodes.md) | Hard | `已刷` | 67.7% | 442 | Secondary |
| 861 | [翻转矩阵后的得分](../problems/algorithms/0500-0999/0861_score-after-flipping-matrix.md) | Medium | `未刷` | 80.8% | 275 | Primary |
| 864 | [获取所有钥匙的最短路径](../problems/algorithms/0500-0999/0864_shortest-path-to-get-all-keys.md) | Hard | `未刷` | 58.7% | 332 | Secondary |
| 868 | [二进制间距](../problems/algorithms/0500-0999/0868_binary-gap.md) | Easy | `未刷` | 71.8% | 173 | Primary |
| 898 | [子数组按位或操作](../problems/algorithms/0500-0999/0898_bitwise-ors-of-subarrays.md) | Medium | `未刷` | 44.9% | 174 | Secondary |
| 943 | [最短超级串](../problems/algorithms/0500-0999/0943_find-the-shortest-superstring.md) | Hard | `未刷` | 53.7% | 170 | Primary |
| 957 | [N 天后的牢房](../problems/algorithms/0500-0999/0957_prison-cells-after-n-days.md) | Medium | `未刷` | 38.6% | 165 | Primary |
| 980 | [不同路径 III](../problems/algorithms/0500-0999/0980_unique-paths-iii.md) | Hard | `未刷` | 76.9% | 405 | Primary |
| 982 | [按位与为零的三元组](../problems/algorithms/0500-0999/0982_triples-with-bitwise-and-equal-to-zero.md) | Hard | `未刷` | 67.7% | 163 | Primary |
| 995 | [K 连续位的最小翻转次数](../problems/algorithms/0500-0999/0995_minimum-number-of-k-consecutive-bit-flips.md) | Hard | `未刷` | 55.9% | 317 | Primary |
| 996 | [平方数组的数目](../problems/algorithms/0500-0999/0996_number-of-squareful-arrays.md) | Hard | `未刷` | 55.2% | 140 | Secondary |
| 1009 | [十进制整数的反码](../problems/algorithms/1000-1499/1009_complement-of-base-10-integer.md) | Easy | `未刷` | 59.5% | 136 | Primary |
| 1016 | [子串能表示从 1 到 N 数字的二进制串](../problems/algorithms/1000-1499/1016_binary-string-with-substrings-representing-1-to-n.md) | Medium | `未刷` | 63.3% | 150 | Secondary |
| 1018 | [可被 5 整除的二进制前缀](../problems/algorithms/1000-1499/1018_binary-prefix-divisible-by-5.md) | Easy | `未刷` | 50.9% | 184 | Primary |
| 1125 | [最小的必要团队](../problems/algorithms/1000-1499/1125_smallest-sufficient-team.md) | Hard | `已刷` | 60.8% | 223 | Secondary |
| 1177 | [构建回文串检测](../problems/algorithms/1000-1499/1177_can-make-palindrome-from-substring.md) | Medium | `已刷` | 46.9% | 218 | Secondary |
| 1178 | [猜字谜](../problems/algorithms/1000-1499/1178_number-of-valid-words-for-each-puzzle.md) | Hard | `已刷` | 47.5% | 267 | Secondary |
| 1238 | [循环码排列](../problems/algorithms/1000-1499/1238_circular-permutation-in-binary-representation.md) | Medium | `已刷` | 77.5% | 149 | Primary |
| 1239 | [串联字符串的最大长度](../problems/algorithms/1000-1499/1239_maximum-length-of-a-concatenated-string-with-unique-characters.md) | Medium | `已刷` | 50.1% | 260 | Primary |
| 1255 | [得分最高的单词集合](../problems/algorithms/1000-1499/1255_maximum-score-words-formed-by-letters.md) | Hard | `已刷` | 79.3% | 168 | Primary |
| 1284 | [转化为全零矩阵的最少反转次数](../problems/algorithms/1000-1499/1284_minimum-number-of-flips-to-convert-binary-matrix-to-zero-matrix.md) | Hard | `已刷` | 71.4% | 85 | Secondary |
| 1310 | [子数组异或查询](../problems/algorithms/1000-1499/1310_xor-queries-of-a-subarray.md) | Medium | `已刷` | 73.8% | 195 | Secondary |
| 1318 | [或运算的最小翻转次数](../problems/algorithms/1000-1499/1318_minimum-flips-to-make-a-or-b-equal-to-c.md) | Medium | `已刷` | 70.3% | 101 | Primary |
| 1342 | [将数字变成 0 的操作次数](../problems/algorithms/1000-1499/1342_number-of-steps-to-reduce-a-number-to-zero.md) | Easy | `已刷` | 74.8% | 299 | Primary |
| 1349 | [参加考试的最大学生数](../problems/algorithms/1000-1499/1349_maximum-students-taking-exam.md) | Hard | `已刷` | 63.6% | 251 | Secondary |
| 1356 | [根据数字二进制下 1 的数目排序](../problems/algorithms/1000-1499/1356_sort-integers-by-the-number-of-1-bits.md) | Easy | `已刷` | 76.5% | 224 | Primary |
| 1371 | [每个元音包含偶数次的最长子字符串](../problems/algorithms/1000-1499/1371_find-the-longest-substring-containing-vowels-in-even-counts.md) | Medium | `已刷` | 62.4% | 526 | Secondary |
| 1386 | [安排电影院座位](../problems/algorithms/1000-1499/1386_cinema-seat-allocation.md) | Medium | `已刷` | 44.0% | 99 | Primary |
| 1404 | [将二进制表示减到 1 的步骤数](../problems/algorithms/1000-1499/1404_number-of-steps-to-reduce-a-number-in-binary-representation-to-one.md) | Medium | `已刷` | 59.2% | 75 | Primary |
| 1434 | [每个人戴不同帽子的方案数](../problems/algorithms/1000-1499/1434_number-of-ways-to-wear-different-hats-to-each-other.md) | Hard | `已刷` | 55.6% | 131 | Secondary |
| 1442 | [形成两个异或相等数组的三元组数目](../problems/algorithms/1000-1499/1442_count-triplets-that-can-form-two-arrays-of-equal-xor.md) | Medium | `已刷` | 80.1% | 262 | Primary |
| 1457 | [二叉树中的伪回文路径](../problems/algorithms/1000-1499/1457_pseudo-palindromic-paths-in-a-binary-tree.md) | Medium | `已刷` | 68.8% | 161 | Secondary |
| 1461 | [检查一个字符串是否包含所有长度为 K 的二进制子串](../problems/algorithms/1000-1499/1461_check-if-a-string-contains-all-binary-codes-of-size-k.md) | Medium | `已刷` | 62.7% | 131 | Secondary |
| 1483 | [树节点的第 K 个祖先](../problems/algorithms/1000-1499/1483_kth-ancestor-of-a-tree-node.md) | Hard | `已刷` | 50.1% | 296 | Secondary |
| 1486 | [数组异或操作](../problems/algorithms/1000-1499/1486_xor-operation-in-an-array.md) | Easy | `已刷` | 80.6% | 266 | Primary |
| 1494 | [并行课程 II](../problems/algorithms/1000-1499/1494_parallel-courses-ii.md) | Hard | `已刷` | 51.7% | 234 | Secondary |
| 1521 | [找到最接近目标值的函数值](../problems/algorithms/1500-1999/1521_find-a-value-of-a-mysterious-function-closest-to-target.md) | Hard | `已刷` | 50.4% | 78 | Secondary |
| 1525 | [字符串的好分割数目](../problems/algorithms/1500-1999/1525_number-of-good-ways-to-split-a-string.md) | Medium | `已刷` | 68.2% | 64 | Secondary |
| 1542 | [找出最长的超赞子字符串](../problems/algorithms/1500-1999/1542_find-longest-awesome-substring.md) | Hard | `已刷` | 53.8% | 158 | Primary |
| 1558 | [得到目标数组的最少函数调用次数](../problems/algorithms/1500-1999/1558_minimum-numbers-of-function-calls-to-make-target-array.md) | Medium | `已刷` | 63.0% | 61 | Primary |
| 1595 | [连通两组点的最小成本](../problems/algorithms/1500-1999/1595_minimum-cost-to-connect-two-groups-of-points.md) | Hard | `已刷` | 65.5% | 161 | Secondary |
| 1601 | [最多可达成的换楼请求数目](../problems/algorithms/1500-1999/1601_maximum-number-of-achievable-transfer-requests.md) | Hard | `已刷` | 62.7% | 182 | Primary |
| 1611 | [使整数变为 0 的最少操作次数](../problems/algorithms/1500-1999/1611_minimum-one-bit-operations-to-make-integers-zero.md) | Hard | `已刷` | 72.1% | 101 | Primary |
| 1617 | [统计子树中城市之间最大距离](../problems/algorithms/1500-1999/1617_count-subtrees-with-max-distance-between-cities.md) | Hard | `已刷` | 77.6% | 187 | Secondary |
| 1655 | [分配重复整数](../problems/algorithms/1500-1999/1655_distribute-repeating-integers.md) | Hard | `已刷` | 44.3% | 72 | Secondary |
| 1659 | [最大化网格幸福感](../problems/algorithms/1500-1999/1659_maximize-grid-happiness.md) | Hard | `已刷` | 63.9% | 116 | Secondary |
| 1680 | [连接连续二进制数字](../problems/algorithms/1500-1999/1680_concatenation-of-consecutive-binary-numbers.md) | Medium | `已刷` | 62.8% | 84 | Primary |
| 1681 | [最小不兼容性](../problems/algorithms/1500-1999/1681_minimum-incompatibility.md) | Hard | `已刷` | 58.5% | 146 | Secondary |
| 1684 | [统计一致字符串的数目](../problems/algorithms/1500-1999/1684_count-the-number-of-consistent-strings.md) | Easy | `已刷` | 85.2% | 139 | Primary |
| 1707 | [与数组中元素的最大异或值](../problems/algorithms/1500-1999/1707_maximum-xor-with-an-element-from-array.md) | Hard | `已刷` | 51.7% | 161 | Primary |
| 1720 | [解码异或后的数组](../problems/algorithms/1500-1999/1720_decode-xored-array.md) | Easy | `已刷` | 85.8% | 136 | Primary |
| 1722 | [执行交换操作后的最小汉明距离](../problems/algorithms/1500-1999/1722_minimize-hamming-distance-after-swap-operations.md) | Medium | `已刷` | 62.1% | 105 | Primary |
| 1723 | [完成所有工作的最短时间](../problems/algorithms/1500-1999/1723_find-minimum-time-to-finish-all-jobs.md) | Hard | `已刷` | 51.6% | 357 | Secondary |
| 1734 | [解码异或后的排列](../problems/algorithms/1500-1999/1734_decode-xored-permutation.md) | Medium | `已刷` | 72.8% | 186 | Primary |
| 1738 | [找出第 K 大的异或坐标值](../problems/algorithms/1500-1999/1738_find-kth-largest-xor-coordinate-value.md) | Medium | `已刷` | 68.8% | 138 | Secondary |
| 1755 | [最接近目标值的子序列和](../problems/algorithms/1500-1999/1755_closest-subsequence-sum.md) | Hard | `已刷` | 49.5% | 119 | Primary |
| 1763 | [最长的美好子字符串](../problems/algorithms/1500-1999/1763_longest-nice-substring.md) | Easy | `已刷` | 67.0% | 253 | Secondary |
| 1787 | [使所有区间的异或结果为零](../problems/algorithms/1500-1999/1787_make-the-xor-of-all-segments-equal-to-zero.md) | Hard | `已刷` | 63.6% | 147 | Secondary |
| 1799 | [N 次操作后的最大分数和](../problems/algorithms/1500-1999/1799_maximize-score-after-n-operations.md) | Hard | `已刷` | 66.5% | 125 | Secondary |
| 1803 | [统计异或值在范围内的数对有多少](../problems/algorithms/1500-1999/1803_count-pairs-with-xor-in-a-range.md) | Hard | `已刷` | 56.5% | 197 | Primary |
| 1815 | [得到新鲜甜甜圈的最多组数](../problems/algorithms/1500-1999/1815_maximum-number-of-groups-getting-fresh-donuts.md) | Hard | `已刷` | 52.7% | 119 | Secondary |
| 1829 | [每个查询的最大异或值](../problems/algorithms/1500-1999/1829_maximum-xor-for-each-query.md) | Medium | `已刷` | 77.1% | 43 | Secondary |
| 1835 | [所有数对按位与结果的异或和](../problems/algorithms/1500-1999/1835_find-xor-sum-of-all-pairs-bitwise-and.md) | Hard | `已刷` | 61.3% | 46 | Primary |
| 1863 | [找出所有子集的异或总和再求和](../problems/algorithms/1500-1999/1863_sum-of-all-subset-xor-totals.md) | Easy | `已刷` | 85.9% | 225 | Primary |
| 1879 | [两个数组最小的异或值之和](../problems/algorithms/1500-1999/1879_minimum-xor-sum-of-two-arrays.md) | Hard | `已刷` | 58.9% | 63 | Secondary |
| 1896 | [反转表达式值的最少操作次数](../problems/algorithms/1500-1999/1896_minimum-cost-to-change-the-final-value-of-expression.md) | Hard | `已刷` | 51.6% | 35 | Secondary |
| 1915 | [最美子字符串的数目](../problems/algorithms/1500-1999/1915_number-of-wonderful-substrings.md) | Medium | `已刷` | 51.9% | 116 | Secondary |
| 1930 | [长度为 3 的不同回文子序列](../problems/algorithms/1500-1999/1930_unique-length-3-palindromic-subsequences.md) | Medium | `已刷` | 66.2% | 115 | Secondary |
| 1938 | [查询最大基因差](../problems/algorithms/1500-1999/1938_maximum-genetic-difference-query.md) | Hard | `已刷` | 46.1% | 55 | Secondary |
| 1947 | [最大兼容性评分和](../problems/algorithms/1500-1999/1947_maximum-compatibility-score-sum.md) | Medium | `已刷` | 64.3% | 60 | Secondary |
| 1986 | [完成任务的最少工作时间段](../problems/algorithms/1500-1999/1986_minimum-number-of-work-sessions-to-finish-the-tasks.md) | Medium | `已刷` | 38.4% | 112 | Secondary |
| 1994 | [好子集的数目](../problems/algorithms/1500-1999/1994_the-number-of-good-subsets.md) | Hard | `已刷` | 55.1% | 161 | Secondary |
| 2002 | [两个回文子序列长度的最大乘积](../problems/algorithms/2000-2499/2002_maximum-product-of-the-length-of-two-palindromic-subsequences.md) | Medium | `已刷` | 64.1% | 73 | Primary |
| 2032 | [至少在两个数组中出现的值](../problems/algorithms/2000-2499/2032_two-out-of-three.md) | Easy | `已刷` | 73.4% | 92 | Primary |
| 2035 | [将数组分成两个数组并最小化数组和的差](../problems/algorithms/2000-2499/2035_partition-array-into-two-arrays-to-minimize-sum-difference.md) | Hard | `已刷` | 39.9% | 92 | Secondary |
| 2044 | [统计按位或能得到最大值的子集数目](../problems/algorithms/2000-2499/2044_count-number-of-maximum-bitwise-or-subsets.md) | Medium | `已刷` | 83.6% | 180 | Primary |
| 2059 | [转化数字的最小运算数](../problems/algorithms/2000-2499/2059_minimum-operations-to-convert-number.md) | Medium | `已刷` | 51.3% | 61 | Secondary |
| 2135 | [统计追加字母可以获得的单词数](../problems/algorithms/2000-2499/2135_count-words-obtained-after-adding-a-letter.md) | Medium | `已刷` | 38.7% | 38 | Primary |
| 2151 | [基于陈述统计最多好人数](../problems/algorithms/2000-2499/2151_maximum-good-people-based-on-statements.md) | Hard | `已刷` | 54.2% | 56 | Primary |
| 2157 | [字符串分组](../problems/algorithms/2000-2499/2157_groups-of-strings.md) | Hard | `已刷` | 33.1% | 54 | Primary |
| 2172 | [数组的最大与和](../problems/algorithms/2000-2499/2172_maximum-and-sum-of-array.md) | Hard | `已刷` | 55.2% | 74 | Primary |
| 2206 | [将数组划分成相等数对](../problems/algorithms/2000-2499/2206_divide-array-into-equal-pairs.md) | Easy | `已刷` | 74.0% | 43 | Primary |
| 2212 | [射箭比赛中的最大得分](../problems/algorithms/2000-2499/2212_maximum-points-in-an-archery-competition.md) | Medium | `已刷` | 51.1% | 63 | Primary |
| 2220 | [转换数字的最少位翻转次数](../problems/algorithms/2000-2499/2220_minimum-bit-flips-to-convert-number.md) | Easy | `已刷` | 85.4% | 37 | Primary |
| 2275 | [按位与结果大于零的最长组合](../problems/algorithms/2000-2499/2275_largest-combination-with-bitwise-and-greater-than-zero.md) | Medium | `已刷` | 73.6% | 87 | Primary |
| 2305 | [公平分发饼干](../problems/algorithms/2000-2499/2305_fair-distribution-of-cookies.md) | Medium | `已刷` | 74.3% | 121 | Secondary |
| 2306 | [公司命名](../problems/algorithms/2000-2499/2306_naming-a-company.md) | Hard | `已刷` | 54.2% | 111 | Primary |
| 2317 | [操作后的最大异或和](../problems/algorithms/2000-2499/2317_maximum-xor-after-operations.md) | Medium | `已刷` | 85.9% | 62 | Primary |
| 2322 | [从树中删除边的最小分数](../problems/algorithms/2000-2499/2322_minimum-score-after-removals-on-a-tree.md) | Hard | `已刷` | 69.8% | 85 | Secondary |
| 2351 | [第一个出现两次的字母](../problems/algorithms/2000-2499/2351_first-letter-to-appear-twice.md) | Easy | `已刷` | 83.1% | 86 | Primary |
| 2354 | [优质数对的数目](../problems/algorithms/2000-2499/2354_number-of-excellent-pairs.md) | Hard | `已刷` | 48.2% | 50 | Primary |
| 2397 | [被列覆盖的最多行数](../problems/algorithms/2000-2499/2397_maximum-rows-covered-by-columns.md) | Medium | `已刷` | 69.7% | 150 | Primary |
| 2401 | [最长优雅子数组](../problems/algorithms/2000-2499/2401_longest-nice-subarray.md) | Medium | `已刷` | 58.4% | 103 | Secondary |
| 2411 | [按位或最大的最小子数组长度](../problems/algorithms/2000-2499/2411_smallest-subarrays-with-maximum-bitwise-or.md) | Medium | `已刷` | 54.9% | 83 | Secondary |
| 2419 | [按位与最大的最长子数组](../problems/algorithms/2000-2499/2419_longest-subarray-with-maximum-bitwise-and.md) | Medium | `已刷` | 51.6% | 52 | Secondary |
| 2425 | [所有数对的异或和](../problems/algorithms/2000-2499/2425_bitwise-xor-of-all-pairings.md) | Medium | `已刷` | 66.9% | 32 | Primary |
| 2429 | [最小异或](../problems/algorithms/2000-2499/2429_minimize-xor.md) | Medium | `已刷` | 49.9% | 42 | Primary |
| 2433 | [找出前缀异或的原始数组](../problems/algorithms/2000-2499/2433_find-the-original-array-of-prefix-xor.md) | Medium | `已刷` | 86.4% | 33 | Primary |
| 2438 | [二的幂数组中查询范围内的乘积](../problems/algorithms/2000-2499/2438_range-product-queries-of-powers.md) | Medium | `已刷` | 53.6% | 53 | Secondary |
| 2506 | [统计相似字符串对的数目](../problems/algorithms/2500-2999/2506_count-pairs-of-similar-strings.md) | Easy | `已刷` | 83.6% | 77 | Primary |
| 2527 | [查询数组异或美丽值](../problems/algorithms/2500-2999/2527_find-xor-beauty-of-array.md) | Medium | `已刷` | 74.9% | 42 | Primary |
| 2546 | [执行逐位运算使字符串相等](../problems/algorithms/2500-2999/2546_apply-bitwise-operations-to-make-strings-equal.md) | Medium | `已刷` | 47.8% | 35 | Primary |
| 2564 | [子字符串异或查询](../problems/algorithms/2500-2999/2564_substring-xor-queries.md) | Medium | `已刷` | 41.0% | 34 | Primary |
| 2568 | [最小无法得到的或值](../problems/algorithms/2500-2999/2568_minimum-impossible-or.md) | Medium | `已刷` | 64.5% | 28 | Primary |
| 2571 | [将整数减少到零需要的最少操作数](../problems/algorithms/2500-2999/2571_minimum-operations-to-reduce-an-integer-to-0.md) | Medium | `已刷` | 59.5% | 62 | Primary |
| 2572 | [无平方子集计数](../problems/algorithms/2500-2999/2572_count-the-number-of-square-free-subsets.md) | Medium | `已刷` | 33.6% | 49 | Secondary |
| 2588 | [统计美丽子数组数目](../problems/algorithms/2500-2999/2588_count-the-number-of-beautiful-subarrays.md) | Medium | `未刷` | 57.9% | 120 | Secondary |
| 2595 | [奇偶位数](../problems/algorithms/2500-2999/2595_number-of-even-and-odd-bits.md) | Easy | `未刷` | 80.3% | 36 | Primary |
| 2657 | [找到两个数组的前缀公共数组](../problems/algorithms/2500-2999/2657_find-the-prefix-common-array-of-two-arrays.md) | Medium | `已刷` | 79.9% | 41 | Primary |
| 2680 | [最大或值](../problems/algorithms/2500-2999/2680_maximum-or.md) | Medium | `已刷` | 58.2% | 87 | Primary |
| 2683 | [相邻值的按位异或](../problems/algorithms/2500-2999/2683_neighboring-bitwise-xor.md) | Medium | `已刷` | 80.6% | 47 | Primary |
| 2708 | [一个小组的最大实力值](../problems/algorithms/2500-2999/2708_maximum-strength-of-a-group.md) | Medium | `已刷` | 33.6% | 82 | Primary |
| 2732 | [找到矩阵中的好子集](../problems/algorithms/2500-2999/2732_find-a-good-subset-of-the-matrix.md) | Hard | `已刷` | 71.1% | 51 | Primary |
| 2741 | [特别的排列](../problems/algorithms/2500-2999/2741_special-permutations.md) | Medium | `已刷` | 52.4% | 102 | Secondary |
| 2749 | [得到整数零需要执行的最少操作数](../problems/algorithms/2500-2999/2749_minimum-operations-to-make-the-integer-zero.md) | Medium | `已刷` | 48.7% | 69 | Primary |
| 2791 | [树中可以形成回文的路径数](../problems/algorithms/2500-2999/2791_count-paths-that-can-form-a-palindrome-in-a-tree.md) | Hard | `新题2023+` | 55.3% | 54 | Secondary |
| 2835 | [使子序列的和等于目标的最少操作次数](../problems/algorithms/2500-2999/2835_minimum-operations-to-form-subsequence-with-target-sum.md) | Hard | `新题2023+` | 37.6% | 56 | Primary |
| 2836 | [在传球游戏中最大化函数值](../problems/algorithms/2500-2999/2836_maximize-value-of-function-in-a-ball-passing-game.md) | Hard | `新题2023+` | 43.0% | 39 | Primary |
| 2846 | [边权重均等查询](../problems/algorithms/2500-2999/2846_minimum-edge-weight-equilibrium-queries-in-a-tree.md) | Hard | `新题2023+` | 61.2% | 70 | Secondary |
| 2850 | [将石头分散到网格图的最少移动次数](../problems/algorithms/2500-2999/2850_minimum-moves-to-spread-stones-over-grid.md) | Medium | `新题2023+` | 60.0% | 85 | Secondary |
| 2857 | [统计距离为 k 的点对](../problems/algorithms/2500-2999/2857_count-pairs-of-points-with-distance-k.md) | Medium | `新题2023+` | 45.4% | 22 | Primary |
| 2859 | [计算 K 置位下标对应元素的和](../problems/algorithms/2500-2999/2859_sum-of-values-at-indices-with-k-set-bits.md) | Easy | `新题2023+` | 85.8% | 39 | Primary |
| 2869 | [收集元素的最少操作次数](../problems/algorithms/2500-2999/2869_minimum-operations-to-collect-elements.md) | Easy | `新题2023+` | 71.9% | 11 | Primary |
| 2871 | [将数组分割成最多数目的子数组](../problems/algorithms/2500-2999/2871_split-array-into-maximum-number-of-subarrays.md) | Medium | `新题2023+` | 55.6% | 23 | Secondary |
| 2897 | [对数组执行操作使平方和最大](../problems/algorithms/2500-2999/2897_apply-operations-on-array-to-maximize-sum-of-squares.md) | Hard | `新题2023+` | 67.9% | 33 | Primary |
| 2901 | [最长相邻不相等子序列 II](../problems/algorithms/2500-2999/2901_longest-unequal-adjacent-groups-subsequence-ii.md) | Medium | `新题2023+` | 55.6% | 53 | Secondary |
| 2917 | [找出数组中的 K-or 值](../problems/algorithms/2500-2999/2917_find-the-k-or-of-an-array.md) | Easy | `新题2023+` | 80.5% | 32 | Primary |
| 2920 | [收集所有金币可获得的最大积分](../problems/algorithms/2500-2999/2920_maximum-points-after-collecting-coins-from-all-nodes.md) | Hard | `新题2023+` | 54.0% | 46 | Secondary |
| 2932 | [找出强数对的最大异或值 I](../problems/algorithms/2500-2999/2932_maximum-strong-pair-xor-i.md) | Easy | `新题2023+` | 76.5% | 11 | Secondary |
| 2935 | [找出强数对的最大异或值 II](../problems/algorithms/2500-2999/2935_maximum-strong-pair-xor-ii.md) | Hard | `新题2023+` | 43.3% | 20 | Secondary |
| 2939 | [最大异或乘积](../problems/algorithms/2500-2999/2939_maximum-xor-product.md) | Medium | `新题2023+` | 33.9% | 21 | Primary |
| 2959 | [关闭分部的可行集合数目](../problems/algorithms/2500-2999/2959_number-of-possible-sets-of-closing-branches.md) | Hard | `新题2023+` | 72.1% | 41 | Secondary |
| 2980 | [检查按位或是否存在尾随零](../problems/algorithms/2500-2999/2980_check-if-bitwise-or-has-trailing-zeros.md) | Easy | `新题2023+` | 79.2% | 11 | Primary |
| 2997 | [使数组异或和等于 K 的最少操作次数](../problems/algorithms/2500-2999/2997_minimum-number-of-operations-to-make-array-xor-equal-to-k.md) | Medium | `新题2023+` | 86.6% | 16 | Primary |
| 3003 | [执行操作后的最大分割数量](../problems/algorithms/3000-3499/3003_maximize-the-number-of-partitions-after-operations.md) | Hard | `新题2023+` | 46.8% | 39 | Primary |
| 3007 | [价值和小于等于 K 的最大数字](../problems/algorithms/3000-3499/3007_maximum-number-that-sum-of-the-prices-is-less-than-or-equal-to-k.md) | Medium | `新题2023+` | 50.6% | 65 | Primary |
| 3011 | [判断一个数组是否可以变为有序](../problems/algorithms/3000-3499/3011_find-if-array-can-be-sorted.md) | Medium | `新题2023+` | 62.8% | 49 | Primary |
| 3022 | [给定操作次数内使剩余元素的或值最小](../problems/algorithms/3000-3499/3022_minimize-or-of-remaining-elements-using-operations.md) | Hard | `新题2023+` | 41.0% | 26 | Primary |
| 3068 | [最大节点价值之和](../problems/algorithms/3000-3499/3068_find-the-maximum-sum-of-node-values.md) | Hard | `新题2023+` | 65.9% | 62 | Secondary |
| 3095 | [或值至少为 K 的最短子数组 I](../problems/algorithms/3000-3499/3095_shortest-subarray-with-or-at-least-k-i.md) | Easy | `新题2023+` | 59.2% | 43 | Secondary |
| 3097 | [或值至少为 K 的最短子数组 II](../problems/algorithms/3000-3499/3097_shortest-subarray-with-or-at-least-k-ii.md) | Medium | `新题2023+` | 51.8% | 55 | Secondary |
| 3108 | [带权图里旅途的最小代价](../problems/algorithms/3000-3499/3108_minimum-cost-walk-in-weighted-graph.md) | Hard | `新题2023+` | 52.4% | 20 | Primary |
| 3116 | [单面值组合的第 K 小金额](../problems/algorithms/3000-3499/3116_kth-smallest-amount-with-single-denomination-combination.md) | Hard | `新题2023+` | 37.5% | 28 | Secondary |
| 3117 | [划分数组得到最小的值之和](../problems/algorithms/3000-3499/3117_minimum-sum-of-values-by-dividing-array.md) | Hard | `新题2023+` | 47.3% | 43 | Secondary |
| 3133 | [数组最后一个元素的最小值](../problems/algorithms/3000-3499/3133_minimum-array-end.md) | Medium | `新题2023+` | 54.0% | 71 | Primary |
| 3145 | [大数组元素的乘积](../problems/algorithms/3000-3499/3145_find-products-of-elements-of-big-array.md) | Hard | `新题2023+` | 61.9% | 35 | Primary |
| 3149 | [找出分数最低的排列](../problems/algorithms/3000-3499/3149_find-the-minimum-cost-array-permutation.md) | Hard | `新题2023+` | 40.7% | 18 | Secondary |
| 3154 | [到达第 K 级台阶的方案数](../problems/algorithms/3000-3499/3154_find-number-of-ways-to-reach-the-k-th-stair.md) | Hard | `新题2023+` | 51.2% | 46 | Primary |
| 3158 | [求出出现两次数字的 XOR 值](../problems/algorithms/3000-3499/3158_find-the-xor-of-numbers-which-appear-twice.md) | Easy | `新题2023+` | 79.6% | 36 | Primary |
| 3171 | [找到按位或最接近 K 的子数组](../problems/algorithms/3000-3499/3171_find-subarray-with-bitwise-or-closest-to-k.md) | Hard | `新题2023+` | 45.4% | 67 | Secondary |
| 3180 | [执行操作可获得的最大总奖励 I](../problems/algorithms/3000-3499/3180_maximum-total-reward-using-operations-i.md) | Medium | `新题2023+` | 50.6% | 84 | Primary |
| 3181 | [执行操作可获得的最大总奖励 II](../problems/algorithms/3000-3499/3181_maximum-total-reward-using-operations-ii.md) | Hard | `新题2023+` | 43.1% | 45 | Primary |
| 3191 | [使二进制数组全部等于 1 的最少操作次数 I](../problems/algorithms/3000-3499/3191_minimum-operations-to-make-binary-array-elements-equal-to-one-i.md) | Medium | `新题2023+` | 79.8% | 56 | Secondary |
| 3209 | [子数组按位与值为 K 的数目](../problems/algorithms/3000-3499/3209_number-of-subarrays-with-and-value-of-k.md) | Hard | `新题2023+` | 36.3% | 25 | Secondary |
| 3211 | [生成不含相邻零的二进制字符串](../problems/algorithms/3000-3499/3211_generate-binary-strings-without-adjacent-zeros.md) | Medium | `新题2023+` | 88.0% | 47 | Primary |
| 3226 | [使两个整数相等的位更改次数](../problems/algorithms/3000-3499/3226_number-of-bit-changes-to-make-two-integers-equal.md) | Easy | `新题2023+` | 75.6% | 43 | Primary |
| 3276 | [选择矩阵中单元格的最大得分](../problems/algorithms/3000-3499/3276_select-cells-in-grid-with-maximum-score.md) | Hard | `新题2023+` | 28.5% | 21 | Secondary |
| 3283 | [吃掉所有兵需要的最多移动次数](../problems/algorithms/3000-3499/3283_maximum-number-of-moves-to-kill-all-pawns.md) | Hard | `新题2023+` | 53.9% | 18 | Primary |
| 3287 | [求出数组中最大序列值](../problems/algorithms/3000-3499/3287_find-the-maximum-sequence-value-of-array.md) | Hard | `新题2023+` | 66.6% | 52 | Primary |
| 3304 | [找出第 K 个字符 I](../problems/algorithms/3000-3499/3304_find-the-k-th-character-in-string-game-i.md) | Easy | `新题2023+` | 77.3% | 31 | Primary |
| 3307 | [找出第 K 个字符 II](../problems/algorithms/3000-3499/3307_find-the-k-th-character-in-string-game-ii.md) | Hard | `新题2023+` | 53.3% | 37 | Primary |
| 3309 | [连接二进制表示可形成的最大数值](../problems/algorithms/3000-3499/3309_maximum-possible-number-by-binary-concatenation.md) | Medium | `新题2023+` | 69.3% | 8 | Primary |
| 3314 | [构造最小位运算数组 I](../problems/algorithms/3000-3499/3314_construct-the-minimum-bitwise-array-i.md) | Easy | `新题2023+` | 86.9% | 21 | Primary |
| 3315 | [构造最小位运算数组 II](../problems/algorithms/3000-3499/3315_construct-the-minimum-bitwise-array-ii.md) | Medium | `新题2023+` | 77.3% | 26 | Primary |
| 3370 | [仅含置位位的最小整数](../problems/algorithms/3000-3499/3370_smallest-number-with-all-set-bits.md) | Easy | `新题2023+` | 83.2% | 24 | Primary |
| 3376 | [破解锁的最少时间 I](../problems/algorithms/3000-3499/3376_minimum-time-to-break-locks-i.md) | Medium | `新题2023+` | 53.2% | 22 | Secondary |
| 3393 | [统计异或值为给定值的路径数目](../problems/algorithms/3000-3499/3393_count-paths-with-the-given-xor-value.md) | Medium | `新题2023+` | 58.0% | 34 | Primary |
| 3435 | [最短公共超序列的字母出现频率](../problems/algorithms/3000-3499/3435_frequencies-of-shortest-supersequences.md) | Hard | `新题2023+` | 40.2% | 10 | Secondary |
| 3444 | [使数组包含目标值倍数的最少增量](../problems/algorithms/3000-3499/3444_minimum-increments-for-target-multiples-in-an-array.md) | Hard | `新题2023+` | 46.1% | 8 | Secondary |
| 3495 | [使数组元素都变为零的最少操作次数](../problems/algorithms/3000-3499/3495_minimum-operations-to-make-array-elements-zero.md) | Hard | `新题2023+` | 52.9% | 29 | Primary |
| 3513 | [不同 XOR 三元组的数目 I](../problems/algorithms/3500-3999/3513_number-of-unique-xor-triplets-i.md) | Medium | `新题2023+` | 58.0% | 19 | Primary |
| 3514 | [不同 XOR 三元组的数目 II](../problems/algorithms/3500-3999/3514_number-of-unique-xor-triplets-ii.md) | Medium | `新题2023+` | 53.3% | 16 | Primary |
| 3530 | [有向无环图中合法拓扑排序的最大利润](../problems/algorithms/3500-3999/3530_maximum-profit-from-valid-topological-order-in-dag.md) | Hard | `新题2023+` | 43.7% | 7 | Secondary |
| 3533 | [判断连接可整除性](../problems/algorithms/3500-3999/3533_concatenated-divisibility.md) | Hard | `新题2023+` | 44.5% | 9 | Secondary |
| 3534 | [针对图的路径存在性查询 II](../problems/algorithms/3500-3999/3534_path-existence-queries-in-a-graph-ii.md) | Hard | `新题2023+` | 59.3% | 29 | Primary |
| 3539 | [魔法序列的数组乘积之和](../problems/algorithms/3500-3999/3539_find-sum-of-array-product-of-magical-sequences.md) | Hard | `新题2023+` | 70.0% | 25 | Primary |
| 3553 | [包含要求路径的最小带权子图 II](../problems/algorithms/3500-3999/3553_minimum-weighted-subgraph-with-the-required-paths-ii.md) | Hard | `新题2023+` | 58.5% | 11 | Secondary |
| 3559 | [给边赋权值的方案数 II](../problems/algorithms/3500-3999/3559_number-of-ways-to-assign-edge-weights-ii.md) | Hard | `新题2023+` | 69.5% | 22 | Secondary |
| 3566 | [等积子集的划分方案](../problems/algorithms/3500-3999/3566_partition-array-into-two-equal-product-subsets.md) | Medium | `新题2023+` | 46.4% | 10 | Primary |
| 3568 | [清理教室的最少移动](../problems/algorithms/3500-3999/3568_minimum-moves-to-clean-the-classroom.md) | Medium | `新题2023+` | 49.3% | 26 | Secondary |
| 3575 | [最大好子树分数](../problems/algorithms/3500-3999/3575_maximum-good-subtree-score.md) | Hard | `新题2023+` | 54.5% | 4 | Secondary |
| 3585 | [树中找到带权中位节点](../problems/algorithms/3500-3999/3585_find-weighted-median-node-in-tree.md) | Hard | `新题2023+` | 44.5% | 5 | Secondary |
| 3590 | [第 K 小的路径异或和](../problems/algorithms/3500-3999/3590_kth-smallest-path-xor-sum.md) | Hard | `新题2023+` | 55.5% | 4 | Secondary |
| 3594 | [所有人渡河所需的最短时间](../problems/algorithms/3500-3999/3594_minimum-time-to-transport-all-individuals.md) | Hard | `新题2023+` | 41.4% | 6 | Secondary |
| 3599 | [划分数组得到最小 XOR](../problems/algorithms/3500-3999/3599_partition-array-to-minimize-xor.md) | Medium | `新题2023+` | 57.2% | 14 | Secondary |
| 3615 | [图中的最长回文路径](../problems/algorithms/3500-3999/3615_longest-palindromic-path-in-graph.md) | Hard | `新题2023+` | 40.9% | 7 | Secondary |
| 3621 | [位计数深度为 K 的整数数目 I](../problems/algorithms/3500-3999/3621_number-of-integers-with-popcount-depth-equal-to-k-i.md) | Hard | `新题2023+` | 45.8% | 3 | Primary |
| 3630 | [划分数组得到最大异或运算和与运算之和](../problems/algorithms/3500-3999/3630_partition-array-for-maximum-xor-and-and.md) | Hard | `新题2023+` | 44.3% | 8 | Primary |
| 3644 | [排序排列](../problems/algorithms/3500-3999/3644_maximum-k-to-sort-a-permutation.md) | Medium | `新题2023+` | 55.8% | 23 | Primary |
| 3646 | [下一个特殊回文数](../problems/algorithms/3500-3999/3646_next-special-palindrome-number.md) | Hard | `新题2023+` | 41.5% | 7 | Primary |
| 3653 | [区间乘法查询后的异或 I](../problems/algorithms/3500-3999/3653_xor-after-range-multiplication-queries-i.md) | Medium | `新题2023+` | 65.9% | 17 | Secondary |
| 3655 | [区间乘法查询后的异或 II](../problems/algorithms/3500-3999/3655_xor-after-range-multiplication-queries-ii.md) | Hard | `新题2023+` | 52.6% | 26 | Secondary |
| 3670 | [没有公共位的整数最大乘积](../problems/algorithms/3500-3999/3670_maximum-product-of-two-integers-with-no-common-bits.md) | Medium | `新题2023+` | 29.0% | 11 | Primary |
| 3674 | [数组元素相等的最小操作次数](../problems/algorithms/3500-3999/3674_minimum-operations-to-equalize-array.md) | Easy | `新题2023+` | 75.9% | 5 | Secondary |
| 3677 | [统计二进制回文数字的数目](../problems/algorithms/3500-3999/3677_count-binary-palindromic-numbers.md) | Hard | `新题2023+` | 31.8% | 2 | Primary |
| 3681 | [子序列最大 XOR 值](../problems/algorithms/3500-3999/3681_maximum-xor-of-subsequences.md) | Hard | `新题2023+` | 63.1% | 7 | Primary |
| 3688 | [偶数的按位或运算](../problems/algorithms/3500-3999/3688_bitwise-or-of-even-numbers-in-an-array.md) | Easy | `新题2023+` | 85.8% | 3 | Primary |
| 3702 | [按位异或非零的最长子序列](../problems/algorithms/3500-3999/3702_longest-subsequence-with-non-zero-bitwise-xor.md) | Medium | `新题2023+` | 60.7% | 13 | Primary |
| 3750 | [最少翻转次数得到反转二进制字符串](../problems/algorithms/3500-3999/3750_minimum-number-of-flips-to-reverse-binary-string.md) | Easy | `新题2023+` | 81.1% | 1 | Primary |
| 3755 | [最大平衡异或子数组的长度](../problems/algorithms/3500-3999/3755_find-maximum-balanced-xor-subarray-length.md) | Medium | `新题2023+` | 52.6% | 16 | Secondary |
| 3757 | [有效子序列的数量](../problems/algorithms/3500-3999/3757_number-of-effective-subsequences.md) | Hard | `新题2023+` | 57.8% | 5 | Primary |
| 3766 | [将数字变成二进制回文数的最少操作](../problems/algorithms/3500-3999/3766_minimum-operations-to-make-binary-palindrome.md) | Medium | `新题2023+` | 55.1% | 4 | Primary |
| 3801 | [合并有序列表的最小成本](../problems/algorithms/3500-3999/3801_minimum-cost-to-merge-sorted-lists.md) | Hard | `新题2023+` | 58.7% | 7 | Secondary |
| 3806 | [增加操作后最大按位与的结果](../problems/algorithms/3500-3999/3806_maximum-bitwise-and-after-increment-operations.md) | Hard | `新题2023+` | 46.7% | 7 | Primary |
| 3811 | [交替按位异或分割的数目](../problems/algorithms/3500-3999/3811_number-of-alternating-xor-partitions.md) | Medium | `新题2023+` | 42.2% | 11 | Primary |
| 3821 | [二进制中恰好K个1的第N小整数](../problems/algorithms/3500-3999/3821_find-nth-smallest-integer-with-k-one-bits.md) | Hard | `新题2023+` | 55.4% | 6 | Primary |
| 3825 | [按位与结果非零的最长上升子序列](../problems/algorithms/3500-3999/3825_longest-strictly-increasing-subsequence-with-non-zero-bitwise-and.md) | Medium | `新题2023+` | 51.0% | 8 | Primary |
| 3827 | [统计单比特整数](../problems/algorithms/3500-3999/3827_count-monobit-integers.md) | Easy | `新题2023+` | 75.5% | 6 | Primary |
| 3841 | [查询树上回文路径](../problems/algorithms/3500-3999/3841_palindromic-path-queries-in-a-tree.md) | Hard | `新题2023+` | 70.7% | 22 | Secondary |
| 3845 | [最大子数组异或值](../problems/algorithms/3500-3999/3845_maximum-subarray-xor-with-bounded-range.md) | Hard | `新题2023+` | 52.6% | 8 | Secondary |
| 3849 | [重新排列后的最大按位异或值](../problems/algorithms/3500-3999/3849_maximum-bitwise-xor-after-rearrangement.md) | Medium | `新题2023+` | 77.6% | 7 | Primary |
| 3858 | [按位或的最小值](../problems/algorithms/3500-3999/3858_minimum-bitwise-or-from-grid.md) | Medium | `新题2023+` | 50.9% | 8 | Primary |
| 3877 | [达到目标异或值的最少删除次数](../problems/algorithms/3500-3999/3877_minimum-removals-to-achieve-target-xor.md) | Medium | `新题2023+` | 45.0% | 15 | Primary |
| 3878 | [统计好子数组](../problems/algorithms/3500-3999/3878_count-good-subarrays.md) | Hard | `新题2023+` | 42.5% | 6 | Secondary |
| 3882 | [网格图中最小异或路径](../problems/algorithms/3500-3999/3882_minimum-xor-path-in-a-grid.md) | Medium | `新题2023+` | 61.6% | 19 | Primary |
| 3910 | [统计节点和为偶数的连通子图](../problems/algorithms/3500-3999/3910_count-connected-subgraphs-with-even-node-sum.md) | Hard | `新题2023+` | 65.7% | 1 | Secondary |
| 3950 | [恰好一对连续置位](../problems/algorithms/3500-3999/3950_exactly-one-consecutive-set-bits-pair.md) | Easy | `新题2023+` | 52.4% | 0 | Primary |
| 3954 | [区间内的兼容数字之和 I](../problems/algorithms/3500-3999/3954_sum-of-compatible-numbers-in-range-i.md) | Easy | `新题2023+` | 63.1% | 4 | Primary |
| 3955 | [成本限制的有效二进制字符串](../problems/algorithms/3500-3999/3955_valid-binary-strings-with-cost-limit.md) | Medium | `新题2023+` | 78.5% | 2 | Primary |
| 4027 | [电梯请求 III](../problems/algorithms/4000-4499/4027_elevator-requests-iii.md) | Hard | `新题2023+` | 66.7% | 3 | Secondary |
| 4030 | [判断 ASCII 值回文](../problems/algorithms/4000-4499/4030_check-ascii-palindromic.md) | Easy | `新题2023+` | 67.9% | 2 | Primary |
| 4033 | [有效 K 个不同元素子数组 I](../problems/algorithms/4000-4499/4033_valid-k-unique-subarrays-i.md) | Hard | `新题2023+` | 56.4% | 3 | Secondary |
| 4036 | [字符对转换后字典序最大的字符串](../problems/algorithms/4000-4499/4036_lexicographically-largest-string-after-pair-transformations.md) | Medium | `新题2023+` | 57.1% | 0 | Primary |
| 4059 | [字典序最大的答案数组](../problems/algorithms/4000-4499/4059_lexicographically-largest-power-array.md) | Hard | `新题2023+` | 44.3% | 1 | Primary |
| 4083 | [使相邻元素按位异或非零的最少删除次数](../problems/algorithms/4000-4499/4083_minimum-deletions-to-make-array-sharp.md) | Easy | `新题2023+` | 85.3% | 1 | Primary |
| 4092 | [二进制位得分](../problems/algorithms/4000-4499/4092_binary-digit-score.md) | Easy | `新题2023+` | 78.7% | 2 | Secondary |
| 4100 | [平衡异或路径的最小开销](../problems/algorithms/4000-4499/4100_minimum-cost-path-with-even-xor-parity.md) | Hard | `新题2023+` | 64.8% | 1 | Secondary |
| 4111 | [统计一致子数组数目 I](../problems/algorithms/4000-4499/4111_count-consistent-subarrays-i.md) | Easy | `新题2023+` | 75.6% | 3 | Secondary |
| 4114 | [统计一致子数组数目 II](../problems/algorithms/4000-4499/4114_count-consistent-subarrays-ii.md) | Hard | `新题2023+` | 50.4% | 2 | Secondary |
| 4119 | [有效整数中最少置位数目](../problems/algorithms/4000-4499/4119_minimum-set-bits-in-a-valid-integer.md) | Hard | `新题2023+` | 56.8% | 1 | Secondary |
| LCP 04 | [覆盖](../problems/cn_special/LCP/LCP_04_broken-board-dominoes.md) | Hard | `未刷` | 43.9% | 84 | Secondary |
| LCP 13 | [寻宝](../problems/cn_special/LCP/LCP_13_xun-bao.md) | Hard | `未刷` | 58.0% | 190 | Secondary |
| LCP 49 | [环形闯关游戏](../problems/cn_special/LCP/LCP_49_K8GULz.md) | Hard | `未刷` | 40.4% | 14 | Primary |
| LCP 51 | [烹饪料理](../problems/cn_special/LCP/LCP_51_UEcfPD.md) | Easy | `未刷` | 55.7% | 58 | Primary |
| LCP 53 | [守护太空城](../problems/cn_special/LCP/LCP_53_EJvmW4.md) | Hard | `未刷` | 48.6% | 14 | Secondary |
| LCP 69 | [Hello LeetCode!](../problems/cn_special/LCP/LCP_69_rMeRt2.md) | Hard | `未刷` | 40.8% | 19 | Secondary |
| LCR 002 | [二进制求和](../problems/cn_special/LCR/LCR_002_JFETK5.md) | Easy | `未刷` | 54.0% | 91 | Primary |
| LCR 003 | [比特位计数](../problems/cn_special/LCR/LCR_003_w3tCBm.md) | Easy | `未刷` | 78.3% | 165 | Primary |
| LCR 004 | [只出现一次的数字 II](../problems/cn_special/LCR/LCR_004_WGki4K.md) | Medium | `未刷` | 70.9% | 165 | Primary |
| LCR 005 | [最大单词长度乘积](../problems/cn_special/LCR/LCR_005_aseY1I.md) | Medium | `未刷` | 71.4% | 162 | Primary |
| LCR 067 | [数组中两个数的最大异或值](../problems/cn_special/LCR/LCR_067_ms70jA.md) | Medium | `未刷` | 65.2% | 89 | Secondary |
| LCR 079 | [子集](../problems/cn_special/LCR/LCR_079_TVdhkn.md) | Medium | `未刷` | 83.7% | 104 | Primary |
| LCR 133 | [位 1 的个数](../problems/cn_special/LCR/LCR_133_er-jin-zhi-zhong-1de-ge-shu-lcof.md) | Easy | `未刷` | 76.3% | 350 | Primary |
| LCR 173 | [点名](../problems/cn_special/LCR/LCR_173_que-shi-de-shu-zi-lcof.md) | Easy | `未刷` | 44.7% | 450 | Primary |
| LCR 177 | [撞色搭配](../problems/cn_special/LCR/LCR_177_shu-zu-zhong-shu-zi-chu-xian-de-ci-shu-lcof.md) | Medium | `未刷` | 68.9% | 894 | Primary |
| LCR 178 | [训练计划 VI](../problems/cn_special/LCR/LCR_178_shu-zu-zhong-shu-zi-chu-xian-de-ci-shu-ii-lcof.md) | Medium | `未刷` | 80.5% | 484 | Primary |
| LCR 189 | [设计机械累加器](../problems/cn_special/LCR/LCR_189_qiu-12n-lcof.md) | Medium | `未刷` | 85.5% | 662 | Primary |
| LCR 190 | [加密运算](../problems/cn_special/LCR/LCR_190_bu-yong-jia-jian-cheng-chu-zuo-jia-fa-lcof.md) | Easy | `未刷` | 60.9% | 477 | Primary |
| 面试题 01.01 | [判定字符是否唯一](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_01_01_is-unique-lcci.md) | Easy | `未刷` | 71.4% | 375 | Primary |
| 面试题 01.04 | [回文排列](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_01_04_palindrome-permutation-lcci.md) | Easy | `未刷` | 53.1% | 143 | Primary |
| 面试题 05.01 | [插入](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_05_01_insert-into-bits-lcci.md) | Easy | `未刷` | 52.5% | 88 | Primary |
| 面试题 05.02 | [二进制数转字符串](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_05_02_binary-number-to-string-lcci.md) | Medium | `未刷` | 76.9% | 149 | Primary |
| 面试题 05.03 | [翻转数位](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_05_03_reverse-bits-lcci.md) | Easy | `未刷` | 38.3% | 125 | Primary |
| 面试题 05.04 | [下一个数](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_05_04_closed-number-lcci.md) | Medium | `未刷` | 35.6% | 77 | Primary |
| 面试题 05.06 | [整数转换](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_05_06_convert-integer-lcci.md) | Easy | `未刷` | 51.6% | 63 | Primary |
| 面试题 05.07 | [配对交换](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_05_07_exchange-lcci.md) | Easy | `未刷` | 71.4% | 98 | Primary |
| 面试题 05.08 | [绘制直线](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_05_08_draw-line-lcci.md) | Medium | `未刷` | 53.8% | 31 | Primary |
| 面试题 08.04 | [幂集](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_08_04_power-set-lcci.md) | Medium | `未刷` | 82.2% | 117 | Primary |
| 面试题 08.05 | [递归乘法](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_08_05_recursive-mulitply-lcci.md) | Medium | `未刷` | 65.3% | 126 | Primary |
| 面试题 16.01 | [交换数字](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_16_01_swap-numbers-lcci.md) | Medium | `未刷` | 80.2% | 112 | Primary |
| 面试题 16.07 | [最大数值](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_16_07_maximum-lcci.md) | Easy | `未刷` | 74.8% | 161 | Primary |
| 面试题 17.01 | [不用加号的加法](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_17_01_add-without-plus-lcci.md) | Easy | `未刷` | 64.6% | 108 | Primary |
| 面试题 17.04 | [消失的数字](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_17_04_missing-number-lcci.md) | Easy | `未刷` | 58.0% | 135 | Primary |
| 面试题 17.19 | [消失的两个数字](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_17_19_missing-two-lcci.md) | Hard | `未刷` | 60.2% | 253 | Primary |

### protocol_parser_codec_and_serialization

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 8 | [字符串转换整数 (atoi)](../problems/algorithms/0001-0499/0008_string-to-integer-atoi.md) | Medium | `已刷` | 22.1% | 1997 | Primary |
| 65 | [有效数字](../problems/algorithms/0001-0499/0065_valid-number.md) | Hard | `已刷` | 28.4% | 420 | Secondary |
| 116 | [填充每个节点的下一个右侧节点指针](../problems/algorithms/0001-0499/0116_populating-next-right-pointers-in-each-node.md) | Medium | `已刷` | 74.9% | 1244 | Secondary |
| 117 | [填充每个节点的下一个右侧节点指针 II](../problems/algorithms/0001-0499/0117_populating-next-right-pointers-in-each-node-ii.md) | Medium | `已刷` | 73.1% | 972 | Secondary |
| 297 | [二叉树的序列化与反序列化](../problems/algorithms/0001-0499/0297_serialize-and-deserialize-binary-tree.md) | Hard | `已刷` | 60.0% | 1342 | Secondary |
| 331 | [验证二叉树的前序序列化](../problems/algorithms/0001-0499/0331_verify-preorder-serialization-of-a-binary-tree.md) | Medium | `未刷` | 50.3% | 556 | Primary |
| 385 | [迷你语法分析器](../problems/algorithms/0001-0499/0385_mini-parser.md) | Medium | `未刷` | 55.3% | 225 | Primary |
| 394 | [字符串解码](../problems/algorithms/0001-0499/0394_decode-string.md) | Medium | `未刷` | 62.1% | 2314 | Primary |
| 427 | [建立四叉树](../problems/algorithms/0001-0499/0427_construct-quad-tree.md) | Medium | `未刷` | 74.3% | 269 | Secondary |
| 429 | [N 叉树的层序遍历](../problems/algorithms/0001-0499/0429_n-ary-tree-level-order-traversal.md) | Medium | `已刷` | 74.3% | 529 | Secondary |
| 449 | [序列化和反序列化二叉搜索树](../problems/algorithms/0001-0499/0449_serialize-and-deserialize-bst.md) | Medium | `未刷` | 62.5% | 577 | Secondary |
| 535 | [TinyURL 的加密与解密](../problems/algorithms/0500-0999/0535_encode-and-decode-tinyurl.md) | Medium | `未刷` | 86.7% | 272 | Primary |
| 559 | [N 叉树的最大深度](../problems/algorithms/0500-0999/0559_maximum-depth-of-n-ary-tree.md) | Easy | `未刷` | 75.6% | 418 | Secondary |
| 589 | [N 叉树的前序遍历](../problems/algorithms/0500-0999/0589_n-ary-tree-preorder-traversal.md) | Easy | `未刷` | 76.3% | 432 | Secondary |
| 590 | [N 叉树的后序遍历](../problems/algorithms/0500-0999/0590_n-ary-tree-postorder-traversal.md) | Easy | `未刷` | 80.0% | 348 | Secondary |
| 722 | [删除注释](../problems/algorithms/0500-0999/0722_remove-comments.md) | Medium | `未刷` | 42.9% | 164 | Secondary |
| 726 | [原子的数量](../problems/algorithms/0500-0999/0726_number-of-atoms.md) | Hard | `未刷` | 55.8% | 333 | Secondary |
| 1171 | [从链表中删去总和值为零的连续节点](../problems/algorithms/1000-1499/1171_remove-zero-sum-consecutive-nodes-from-linked-list.md) | Medium | `已刷` | 53.9% | 362 | Primary |
| 2042 | [检查句子中的数字是否递增](../problems/algorithms/2000-2499/2042_check-if-numbers-are-ascending-in-a-sentence.md) | Easy | `已刷` | 72.1% | 65 | Secondary |
| LCR 048 | [二叉树的序列化与反序列化](../problems/cn_special/LCR/LCR_048_h54YBf.md) | Hard | `未刷` | 67.0% | 91 | Secondary |
| LCR 156 | [序列化与反序列化二叉树](../problems/cn_special/LCR/LCR_156_xu-lie-hua-er-cha-shu-lcof.md) | Hard | `未刷` | 57.5% | 446 | Secondary |

### priority_queue_event_loop_and_rate_limiter

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 23 | [合并 K 个升序链表](../problems/algorithms/0001-0499/0023_merge-k-sorted-lists.md) | Hard | `已刷` | 64.3% | 3321 | Secondary |
| 215 | [数组中的第K个最大元素](../problems/algorithms/0001-0499/0215_kth-largest-element-in-an-array.md) | Medium | `已刷` | 60.0% | 3105 | Primary |
| 218 | [天际线问题](../problems/algorithms/0001-0499/0218_the-skyline-problem.md) | Hard | `已刷` | 56.1% | 928 | Secondary |
| 264 | [丑数 II](../problems/algorithms/0001-0499/0264_ugly-number-ii.md) | Medium | `已刷` | 58.2% | 1318 | Secondary |
| 332 | [重新安排行程](../problems/algorithms/0001-0499/0332_reconstruct-itinerary.md) | Hard | `已刷` | 42.4% | 1017 | Secondary |
| 347 | [前 K 个高频元素](../problems/algorithms/0001-0499/0347_top-k-frequent-elements.md) | Medium | `未刷` | 66.3% | 2252 | Primary |
| 373 | [查找和最小的 K 对数字](../problems/algorithms/0001-0499/0373_find-k-pairs-with-smallest-sums.md) | Medium | `未刷` | 43.4% | 756 | Primary |
| 378 | [有序矩阵中第 K 小的元素](../problems/algorithms/0001-0499/0378_kth-smallest-element-in-a-sorted-matrix.md) | Medium | `未刷` | 65.1% | 1187 | Secondary |
| 407 | [接雨水 II](../problems/algorithms/0001-0499/0407_trapping-rain-water-ii.md) | Hard | `未刷` | 59.4% | 846 | Secondary |
| 420 | [强密码检验器](../problems/algorithms/0001-0499/0420_strong-password-checker.md) | Hard | `未刷` | 38.5% | 229 | Secondary |
| 451 | [根据字符出现频率排序](../problems/algorithms/0001-0499/0451_sort-characters-by-frequency.md) | Medium | `未刷` | 72.5% | 578 | Primary |
| 480 | [滑动窗口中位数](../problems/algorithms/0001-0499/0480_sliding-window-median.md) | Hard | `未刷` | 40.9% | 544 | Secondary |
| 502 | [IPO](../problems/algorithms/0500-0999/0502_ipo.md) | Hard | `未刷` | 47.6% | 407 | Secondary |
| 506 | [相对名次](../problems/algorithms/0500-0999/0506_relative-ranks.md) | Easy | `已刷` | 66.5% | 269 | Primary |
| 636 | [函数的独占时间](../problems/algorithms/0500-0999/0636_exclusive-time-of-functions.md) | Medium | `未刷` | 65.4% | 382 | Primary |
| 658 | [找到 K 个最接近的元素](../problems/algorithms/0500-0999/0658_find-k-closest-elements.md) | Medium | `未刷` | 49.0% | 684 | Secondary |
| 659 | [分割数组为连续子序列](../problems/algorithms/0500-0999/0659_split-array-into-consecutive-subsequences.md) | Medium | `未刷` | 55.8% | 504 | Secondary |
| 675 | [为高尔夫比赛砍树](../problems/algorithms/0500-0999/0675_cut-off-trees-for-golf-event.md) | Hard | `未刷` | 50.6% | 259 | Secondary |
| 692 | [前K个高频单词](../problems/algorithms/0500-0999/0692_top-k-frequent-words.md) | Medium | `未刷` | 56.6% | 682 | Secondary |
| 743 | [网络延迟时间](../problems/algorithms/0500-0999/0743_network-delay-time.md) | Medium | `未刷` | 59.7% | 949 | Secondary |
| 767 | [重构字符串](../problems/algorithms/0500-0999/0767_reorganize-string.md) | Medium | `未刷` | 49.9% | 585 | Secondary |
| 786 | [第 K 个最小的质数分数](../problems/algorithms/0500-0999/0786_k-th-smallest-prime-fraction.md) | Medium | `未刷` | 67.9% | 317 | Secondary |
| 787 | [K 站中转内最便宜的航班](../problems/algorithms/0500-0999/0787_cheapest-flights-within-k-stops.md) | Medium | `未刷` | 41.4% | 744 | Secondary |
| 857 | [雇佣 K 名工人的最低成本](../problems/algorithms/0500-0999/0857_minimum-cost-to-hire-k-workers.md) | Hard | `未刷` | 65.8% | 380 | Secondary |
| 871 | [最低加油次数](../problems/algorithms/0500-0999/0871_minimum-number-of-refueling-stops.md) | Hard | `未刷` | 47.2% | 516 | Secondary |
| 882 | [细分图中的可到达节点](../problems/algorithms/0500-0999/0882_reachable-nodes-in-subdivided-graph.md) | Hard | `未刷` | 63.6% | 177 | Secondary |
| 912 | [排序数组](../problems/algorithms/0500-0999/0912_sort-an-array.md) | Medium | `未刷` | 47.7% | 1253 | Primary |
| 973 | [最接近原点的 K 个点](../problems/algorithms/0500-0999/0973_k-closest-points-to-origin.md) | Medium | `未刷` | 66.0% | 477 | Secondary |
| 1046 | [最后一块石头的重量](../problems/algorithms/1000-1499/1046_last-stone-weight.md) | Easy | `已刷` | 65.7% | 356 | Primary |
| 1054 | [距离相等的条形码](../problems/algorithms/1000-1499/1054_distant-barcodes.md) | Medium | `已刷` | 46.4% | 215 | Secondary |
| 1094 | [拼车](../problems/algorithms/1000-1499/1094_car-pooling.md) | Medium | `已刷` | 53.9% | 462 | Secondary |
| 1263 | [推箱子](../problems/algorithms/1000-1499/1263_minimum-moves-to-move-a-box-to-their-target-location.md) | Hard | `已刷` | 54.1% | 220 | Secondary |
| 1268 | [搜索推荐系统](../problems/algorithms/1000-1499/1268_search-suggestions-system.md) | Medium | `已刷` | 62.8% | 229 | Secondary |
| 1337 | [矩阵中战斗力最弱的 K 行](../problems/algorithms/1000-1499/1337_the-k-weakest-rows-in-a-matrix.md) | Easy | `已刷` | 68.7% | 248 | Secondary |
| 1338 | [数组大小减半](../problems/algorithms/1000-1499/1338_reduce-array-size-to-the-half.md) | Medium | `已刷` | 70.5% | 88 | Secondary |
| 1353 | [最多可以参加的会议数目](../problems/algorithms/1000-1499/1353_maximum-number-of-events-that-can-be-attended.md) | Medium | `已刷` | 35.3% | 362 | Secondary |
| 1354 | [多次求和构造目标数组](../problems/algorithms/1000-1499/1354_construct-target-array-with-multiple-sums.md) | Hard | `已刷` | 33.3% | 126 | Primary |
| 1368 | [使网格图至少有一条有效路径的最小代价](../problems/algorithms/1000-1499/1368_minimum-cost-to-make-at-least-one-valid-path-in-a-grid.md) | Hard | `已刷` | 65.7% | 181 | Secondary |
| 1383 | [最大的团队表现值](../problems/algorithms/1000-1499/1383_maximum-performance-of-a-team.md) | Hard | `已刷` | 38.4% | 161 | Secondary |
| 1388 | [3n 块披萨](../problems/algorithms/1000-1499/1388_pizza-with-3n-slices.md) | Hard | `已刷` | 64.5% | 254 | Secondary |
| 1405 | [最长快乐字符串](../problems/algorithms/1000-1499/1405_longest-happy-string.md) | Medium | `已刷` | 63.5% | 246 | Secondary |
| 1424 | [对角线遍历 II](../problems/algorithms/1000-1499/1424_diagonal-traverse-ii.md) | Medium | `已刷` | 44.4% | 114 | Primary |
| 1439 | [有序矩阵中的第 k 个最小数组和](../problems/algorithms/1000-1499/1439_find-the-kth-smallest-sum-of-a-matrix-with-sorted-rows.md) | Hard | `已刷` | 66.5% | 202 | Secondary |
| 1464 | [数组中两元素的最大乘积](../problems/algorithms/1000-1499/1464_maximum-product-of-two-elements-in-an-array.md) | Easy | `已刷` | 78.4% | 133 | Primary |
| 1488 | [避免洪水泛滥](../problems/algorithms/1000-1499/1488_avoid-flood-in-the-city.md) | Medium | `已刷` | 33.2% | 279 | Secondary |
| 1514 | [概率最大的路径](../problems/algorithms/1500-1999/1514_path-with-maximum-probability.md) | Medium | `已刷` | 44.8% | 201 | Secondary |
| 1606 | [找到处理最多请求的服务器](../problems/algorithms/1500-1999/1606_find-servers-that-handled-most-number-of-requests.md) | Hard | `已刷` | 51.0% | 195 | Secondary |
| 1642 | [可以到达的最远建筑](../problems/algorithms/1500-1999/1642_furthest-building-you-can-reach.md) | Medium | `已刷` | 51.5% | 209 | Secondary |
| 1648 | [销售价值减少的颜色球](../problems/algorithms/1500-1999/1648_sell-diminishing-valued-colored-balls.md) | Medium | `已刷` | 34.5% | 110 | Secondary |
| 1675 | [数组的最小偏移量](../problems/algorithms/1500-1999/1675_minimize-deviation-in-array.md) | Hard | `已刷` | 47.6% | 130 | Secondary |
| 1686 | [石子游戏 VI](../problems/algorithms/1500-1999/1686_stone-game-vi.md) | Medium | `已刷` | 65.6% | 129 | Secondary |
| 1705 | [吃苹果的最大数目](../problems/algorithms/1500-1999/1705_maximum-number-of-eaten-apples.md) | Medium | `已刷` | 48.4% | 263 | Secondary |
| 1753 | [移除石子的最大得分](../problems/algorithms/1500-1999/1753_maximum-score-from-removing-stones.md) | Medium | `已刷` | 70.9% | 113 | Secondary |
| 1776 | [车队 II](../problems/algorithms/1500-1999/1776_car-fleet-ii.md) | Hard | `已刷` | 54.2% | 94 | Secondary |
| 1786 | [从第一个节点出发到最后一个节点的受限路径数](../problems/algorithms/1500-1999/1786_number-of-restricted-paths-from-first-to-last-node.md) | Medium | `已刷` | 39.6% | 123 | Secondary |
| 1792 | [最大平均通过率](../problems/algorithms/1500-1999/1792_maximum-average-pass-ratio.md) | Medium | `已刷` | 61.7% | 203 | Secondary |
| 1801 | [积压订单中的订单总数](../problems/algorithms/1500-1999/1801_number-of-orders-in-the-backlog.md) | Medium | `已刷` | 54.3% | 120 | Primary |
| 1834 | [单线程 CPU](../problems/algorithms/1500-1999/1834_single-threaded-cpu.md) | Medium | `已刷` | 40.7% | 144 | Primary |
| 1851 | [包含每个查询的最小区间](../problems/algorithms/1500-1999/1851_minimum-interval-to-include-each-query.md) | Hard | `已刷` | 53.4% | 178 | Secondary |
| 1878 | [矩阵中最大的三个菱形和](../problems/algorithms/1500-1999/1878_get-biggest-three-rhombus-sums-in-a-grid.md) | Medium | `已刷` | 62.4% | 55 | Secondary |
| 1882 | [使用服务器处理任务](../problems/algorithms/1500-1999/1882_process-tasks-using-servers.md) | Medium | `已刷` | 41.4% | 111 | Primary |
| 1942 | [最小未被占据椅子的编号](../problems/algorithms/1500-1999/1942_the-number-of-the-smallest-unoccupied-chair.md) | Medium | `已刷` | 48.0% | 68 | Primary |
| 1962 | [移除石子使总数最小](../problems/algorithms/1500-1999/1962_remove-stones-to-minimize-the-total.md) | Medium | `已刷` | 62.6% | 66 | Secondary |
| 1985 | [找出数组中的第 K 大整数](../problems/algorithms/1500-1999/1985_find-the-kth-largest-integer-in-the-array.md) | Medium | `已刷` | 45.0% | 60 | Primary |
| 2099 | [找到和最大的长度为 K 的子序列](../problems/algorithms/2000-2499/2099_find-subsequence-of-length-k-with-the-largest-sum.md) | Easy | `已刷` | 58.0% | 80 | Primary |
| 2146 | [价格范围内最高排名的 K 样物品](../problems/algorithms/2000-2499/2146_k-highest-ranked-items-within-a-price-range.md) | Medium | `已刷` | 45.5% | 48 | Secondary |
| 2163 | [删除元素后和的最小差值](../problems/algorithms/2000-2499/2163_minimum-difference-in-sums-after-removal-of-elements.md) | Hard | `已刷` | 60.6% | 81 | Secondary |
| 2182 | [构造限制重复的字符串](../problems/algorithms/2000-2499/2182_construct-string-with-repeat-limit.md) | Medium | `已刷` | 60.7% | 93 | Secondary |
| 2203 | [包含要求路径的最小带权子图](../problems/algorithms/2000-2499/2203_minimum-weighted-subgraph-with-the-required-paths.md) | Hard | `已刷` | 42.3% | 78 | Secondary |
| 2208 | [将数组和减半的最少操作次数](../problems/algorithms/2000-2499/2208_minimum-operations-to-halve-array-sum.md) | Medium | `已刷` | 47.8% | 104 | Secondary |
| 2231 | [按奇偶性交换后的最大数字](../problems/algorithms/2000-2499/2231_largest-number-after-digit-swaps-by-parity.md) | Easy | `已刷` | 65.9% | 35 | Primary |
| 2233 | [K 次增加后的最大乘积](../problems/algorithms/2000-2499/2233_maximum-product-after-k-increments.md) | Medium | `已刷` | 40.5% | 45 | Secondary |
| 2285 | [道路的最大总重要性](../problems/algorithms/2000-2499/2285_maximum-total-importance-of-roads.md) | Medium | `已刷` | 59.6% | 30 | Secondary |
| 2290 | [到达角落需要移除障碍物的最小数目](../problems/algorithms/2000-2499/2290_minimum-obstacle-removal-to-reach-corner.md) | Hard | `已刷` | 63.5% | 78 | Secondary |
| 2333 | [最小差值平方和](../problems/algorithms/2000-2499/2333_minimum-sum-of-squared-difference.md) | Medium | `已刷` | 33.9% | 76 | Secondary |
| 2335 | [装满杯子需要的最短总时长](../problems/algorithms/2000-2499/2335_minimum-amount-of-time-to-fill-cups.md) | Easy | `已刷` | 65.0% | 134 | Secondary |
| 2342 | [数位和相等数对的最大和](../problems/algorithms/2000-2499/2342_max-sum-of-a-pair-with-equal-sum-of-digits.md) | Medium | `已刷` | 64.6% | 112 | Primary |
| 2343 | [裁剪数字后查询第 K 小的数字](../problems/algorithms/2000-2499/2343_query-kth-smallest-trimmed-number.md) | Medium | `已刷` | 44.0% | 45 | Primary |
| 2344 | [使数组可以被整除的最少删除次数](../problems/algorithms/2000-2499/2344_minimum-deletions-to-make-array-divisible.md) | Hard | `已刷` | 55.5% | 28 | Secondary |
| 2357 | [使数组中所有元素都等于零](../problems/algorithms/2000-2499/2357_make-array-zero-by-subtracting-equal-amounts.md) | Easy | `已刷` | 75.2% | 122 | Secondary |
| 2386 | [找出数组的第 K 大和](../problems/algorithms/2000-2499/2386_find-the-k-sum-of-an-array.md) | Hard | `未刷` | 55.3% | 153 | Primary |
| 2402 | [会议室 III](../problems/algorithms/2000-2499/2402_meeting-rooms-iii.md) | Hard | `已刷` | 41.9% | 83 | Secondary |
| 2454 | [下一个更大元素 IV](../problems/algorithms/2000-2499/2454_next-greater-element-iv.md) | Hard | `已刷` | 55.0% | 161 | Secondary |
| 2456 | [最流行的视频创作者](../problems/algorithms/2000-2499/2456_most-popular-video-creator.md) | Medium | `已刷` | 39.7% | 24 | Primary |
| 2462 | [雇佣 K 位工人的总代价](../problems/algorithms/2000-2499/2462_total-cost-to-hire-k-workers.md) | Medium | `已刷` | 44.7% | 136 | Primary |
| 2497 | [图中最大星和](../problems/algorithms/2000-2499/2497_maximum-star-sum-of-a-graph.md) | Medium | `已刷` | 40.6% | 15 | Secondary |
| 2500 | [删除每行中的最大值](../problems/algorithms/2500-2999/2500_delete-greatest-value-in-each-row.md) | Easy | `已刷` | 82.5% | 68 | Secondary |
| 2503 | [矩阵查询可获得的最大分数](../problems/algorithms/2500-2999/2503_maximum-number-of-points-from-grid-queries.md) | Hard | `已刷` | 48.7% | 59 | Secondary |
| 2512 | [奖励最顶尖的 K 名学生](../problems/algorithms/2500-2999/2512_reward-top-k-students.md) | Medium | `已刷` | 53.6% | 75 | Primary |
| 2530 | [执行 K 次操作后的最大分数](../problems/algorithms/2500-2999/2530_maximal-score-after-applying-k-operations.md) | Medium | `已刷` | 55.8% | 102 | Secondary |
| 2532 | [过桥的时间](../problems/algorithms/2500-2999/2532_time-to-cross-a-bridge.md) | Hard | `已刷` | 67.2% | 95 | Primary |
| 2542 | [最大子序列的分数](../problems/algorithms/2500-2999/2542_maximum-subsequence-score.md) | Medium | `已刷` | 54.3% | 133 | Secondary |
| 2551 | [将珠子放入背包中](../problems/algorithms/2500-2999/2551_put-marbles-in-bags.md) | Hard | `已刷` | 55.6% | 87 | Secondary |
| 2558 | [从数量最多的堆取走礼物](../problems/algorithms/2500-2999/2558_take-gifts-from-the-richest-pile.md) | Easy | `已刷` | 72.1% | 72 | Primary |
| 2577 | [在网格图中访问一个格子的最少时间](../problems/algorithms/2500-2999/2577_minimum-time-to-visit-a-cell-in-a-grid.md) | Hard | `已刷` | 43.3% | 57 | Secondary |
| 2593 | [标记所有元素后数组的分数](../problems/algorithms/2500-2999/2593_find-score-of-an-array-after-marking-all-elements.md) | Medium | `未刷` | 56.6% | 18 | Primary |
| 2611 | [老鼠和奶酪](../problems/algorithms/2500-2999/2611_mice-and-cheese.md) | Medium | `已刷` | 58.7% | 119 | Secondary |
| 2662 | [前往目标的最小代价](../problems/algorithms/2500-2999/2662_minimum-cost-of-a-path-with-special-roads.md) | Medium | `已刷` | 44.1% | 59 | Secondary |
| 2679 | [矩阵中的和](../problems/algorithms/2500-2999/2679_sum-in-a-matrix.md) | Medium | `已刷` | 77.3% | 72 | Secondary |
| 2699 | [修改图中的边权](../problems/algorithms/2500-2999/2699_modify-graph-edge-weights.md) | Hard | `已刷` | 51.3% | 124 | Secondary |
| 2813 | [子序列最大优雅度](../problems/algorithms/2500-2999/2813_maximum-elegance-of-a-k-length-subsequence.md) | Hard | `已刷` | 53.2% | 75 | Secondary |
| 2931 | [购买物品的最大开销](../problems/algorithms/2500-2999/2931_maximum-spending-after-buying-items.md) | Hard | `新题2023+` | 71.8% | 37 | Secondary |
| 2973 | [树中每个节点放置的金币数目](../problems/algorithms/2500-2999/2973_find-number-of-coins-to-place-in-tree-nodes.md) | Hard | `新题2023+` | 47.3% | 9 | Secondary |
| 2974 | [最小数字游戏](../problems/algorithms/2500-2999/2974_minimum-number-game.md) | Easy | `新题2023+` | 87.6% | 26 | Primary |
| 3013 | [将数组分成最小总代价的子数组 II](../problems/algorithms/3000-3499/3013_divide-an-array-into-subarrays-with-minimum-cost-ii.md) | Hard | `新题2023+` | 53.1% | 38 | Secondary |
| 3049 | [标记所有下标的最早秒数 II](../problems/algorithms/3000-3499/3049_earliest-second-to-mark-indices-ii.md) | Hard | `新题2023+` | 26.9% | 24 | Secondary |
| 3066 | [超过阈值的最少操作数 II](../problems/algorithms/3000-3499/3066_minimum-operations-to-exceed-threshold-value-ii.md) | Medium | `新题2023+` | 47.4% | 39 | Primary |
| 3080 | [执行操作标记数组中的元素](../problems/algorithms/3000-3499/3080_mark-elements-on-array-by-performing-queries.md) | Medium | `新题2023+` | 48.8% | 12 | Primary |
| 3081 | [替换字符串中的问号使分数最小](../problems/algorithms/3000-3499/3081_replace-question-marks-in-string-to-minimize-its-value.md) | Medium | `新题2023+` | 38.2% | 21 | Secondary |
| 3092 | [最高频率的 ID](../problems/algorithms/3000-3499/3092_most-frequent-ids.md) | Medium | `新题2023+` | 44.2% | 17 | Primary |
| 3112 | [访问消失节点的最少时间](../problems/algorithms/3000-3499/3112_minimum-time-to-visit-disappearing-nodes.md) | Medium | `新题2023+` | 49.6% | 60 | Secondary |
| 3123 | [最短路径中的边](../problems/algorithms/3000-3499/3123_find-edges-in-shortest-paths.md) | Hard | `新题2023+` | 49.9% | 29 | Secondary |
| 3170 | [删除星号以后字典序最小的字符串](../problems/algorithms/3000-3499/3170_lexicographically-minimum-string-after-removing-stars.md) | Medium | `新题2023+` | 51.1% | 58 | Secondary |
| 3264 | [K 次乘运算后的最终数组 I](../problems/algorithms/3000-3499/3264_final-array-state-after-k-multiplication-operations-i.md) | Easy | `新题2023+` | 82.1% | 35 | Primary |
| 3266 | [K 次乘运算后的最终数组 II](../problems/algorithms/3000-3499/3266_final-array-state-after-k-multiplication-operations-ii.md) | Hard | `新题2023+` | 37.2% | 45 | Primary |
| 3275 | [第 K 近障碍物查询](../problems/algorithms/3000-3499/3275_k-th-nearest-obstacle-queries.md) | Medium | `新题2023+` | 48.4% | 13 | Primary |
| 3286 | [穿越网格图的安全路径](../problems/algorithms/3000-3499/3286_find-a-safe-walk-through-a-grid.md) | Medium | `新题2023+` | 57.5% | 38 | Secondary |
| 3296 | [移山所需的最少秒数](../problems/algorithms/3000-3499/3296_minimum-number-of-seconds-to-make-mountain-height-zero.md) | Medium | `新题2023+` | 51.6% | 71 | Secondary |
| 3318 | [计算子数组的 x-sum I](../problems/algorithms/3000-3499/3318_find-x-sum-of-all-k-long-subarrays-i.md) | Easy | `新题2023+` | 71.5% | 27 | Secondary |
| 3321 | [计算子数组的 x-sum II](../problems/algorithms/3000-3499/3321_find-x-sum-of-all-k-long-subarrays-ii.md) | Hard | `新题2023+` | 44.0% | 44 | Secondary |
| 3341 | [到达最后一个房间的最少时间 I](../problems/algorithms/3000-3499/3341_find-minimum-time-to-reach-last-room-i.md) | Medium | `新题2023+` | 50.3% | 66 | Secondary |
| 3342 | [到达最后一个房间的最少时间 II](../problems/algorithms/3000-3499/3342_find-minimum-time-to-reach-last-room-ii.md) | Medium | `新题2023+` | 59.6% | 53 | Secondary |
| 3377 | [使两个整数相等的数位操作](../problems/algorithms/3000-3499/3377_digit-operations-to-make-two-integers-equal.md) | Medium | `新题2023+` | 40.0% | 12 | Secondary |
| 3462 | [提取至多 K 个元素的最大总和](../problems/algorithms/3000-3499/3462_maximum-sum-with-at-most-k-elements.md) | Medium | `新题2023+` | 60.6% | 14 | Secondary |
| 3478 | [选出和最大的 K 个元素](../problems/algorithms/3000-3499/3478_choose-k-elements-with-maximum-sum.md) | Medium | `新题2023+` | 40.4% | 23 | Primary |
| 3505 | [使 K 个子数组内元素相等的最少操作数](../problems/algorithms/3500-3999/3505_minimum-operations-to-make-elements-within-k-subarrays-equal.md) | Hard | `新题2023+` | 58.3% | 18 | Secondary |
| 3572 | [选择不同 X 值三元组使 Y 值之和最大](../problems/algorithms/3500-3999/3572_maximize-ysum-by-picking-a-triplet-of-distinct-xvalues.md) | Medium | `新题2023+` | 65.1% | 5 | Secondary |
| 3604 | [有向图中到达终点的最少时间](../problems/algorithms/3500-3999/3604_minimum-time-to-reach-destination-in-directed-graph.md) | Medium | `新题2023+` | 48.9% | 10 | Secondary |
| 3607 | [电网维护](../problems/algorithms/3500-3999/3607_power-grid-maintenance.md) | Medium | `新题2023+` | 52.1% | 43 | Secondary |
| 3645 | [最优激活顺序得到的最大总和](../problems/algorithms/3500-3999/3645_maximum-total-from-optimal-activation-order.md) | Medium | `新题2023+` | 55.0% | 12 | Secondary |
| 3650 | [边反转的最小路径总成本](../problems/algorithms/3500-3999/3650_minimum-cost-path-with-edge-reversals.md) | Medium | `新题2023+` | 58.6% | 29 | Secondary |
| 3691 | [最大子数组总值 II](../problems/algorithms/3500-3999/3691_maximum-total-subarray-value-ii.md) | Hard | `新题2023+` | 51.7% | 39 | Secondary |
| 3767 | [选择 K 个任务的最大总分数](../problems/algorithms/3500-3999/3767_maximize-points-after-choosing-k-tasks.md) | Medium | `新题2023+` | 66.7% | 4 | Secondary |
| 3780 | [能被 3 整除的三元组最大和](../problems/algorithms/3500-3999/3780_maximum-sum-of-three-numbers-divisible-by-three.md) | Medium | `新题2023+` | 55.6% | 7 | Secondary |
| 3781 | [二进制交换后的最大分数](../problems/algorithms/3500-3999/3781_maximum-score-after-binary-swaps.md) | Medium | `新题2023+` | 46.6% | 5 | Secondary |
| 3928 | [购买苹果的最低成本 II](../problems/algorithms/3500-3999/3928_minimum-cost-to-buy-apples-ii.md) | Hard | `新题2023+` | 48.4% | 4 | Secondary |
| 3947 | [购买最多物品数目 II](../problems/algorithms/3500-3999/3947_maximum-number-of-items-from-sale-ii.md) | Medium | `新题2023+` | 58.4% | 9 | Secondary |
| 3962 | [至多 K 次交换后最大子数组和](../problems/algorithms/3500-3999/3962_maximum-subarray-sum-after-at-most-k-swaps.md) | Hard | `新题2023+` | 50.5% | 2 | Secondary |
| 3970 | [最多 K 个连续相同字符的最短路径](../problems/algorithms/3500-3999/3970_shortest-path-with-at-most-k-consecutive-identical-characters.md) | Medium | `新题2023+` | 59.7% | 17 | Secondary |
| 3977 | [有限电量到达目标节点的最少时间](../problems/algorithms/3500-3999/3977_minimum-time-to-reach-target-with-limited-power.md) | Hard | `新题2023+` | 53.7% | 3 | Secondary |
| 4003 | [交替方向的最小路径代价 III](../problems/algorithms/4000-4499/4003_minimum-cost-path-with-alternating-directions-iii.md) | Hard | `新题2023+` | 73.8% | 0 | Secondary |
| 4046 | [至多 K 次转向的最小路径代价](../problems/algorithms/4000-4499/4046_minimum-cost-path-with-at-most-k-turns.md) | Hard | `新题2023+` | 59.4% | 4 | Secondary |
| 4065 | [移除不同值重排数组](../problems/algorithms/4000-4499/4065_rearrange-array-by-removing-distinct-values.md) | Easy | `新题2023+` | 82.1% | 2 | Primary |
| LCP 24 | [数字游戏](../problems/cn_special/LCP/LCP_24_5TxKeK.md) | Hard | `未刷` | 58.9% | 92 | Primary |
| LCP 30 | [魔塔游戏](../problems/cn_special/LCP/LCP_30_p0NxJO.md) | Medium | `未刷` | 46.7% | 133 | Secondary |
| LCP 32 | [批量处理任务](../problems/cn_special/LCP/LCP_32_t3fKg1.md) | Hard | `未刷` | 40.7% | 55 | Secondary |
| LCP 33 | [蓄水](../problems/cn_special/LCP/LCP_33_o8SXZn.md) | Easy | `未刷` | 35.6% | 225 | Secondary |
| LCP 35 | [电动车游城市](../problems/cn_special/LCP/LCP_35_DFPeFJ.md) | Hard | `未刷` | 57.1% | 55 | Secondary |
| LCP 56 | [信物传送](../problems/cn_special/LCP/LCP_56_6UEx57.md) | Medium | `未刷` | 50.5% | 34 | Secondary |
| LCR 060 | [前 K 个高频元素](../problems/cn_special/LCR/LCR_060_g5c51o.md) | Medium | `未刷` | 67.5% | 77 | Primary |
| LCR 061 | [查找和最小的 K 对数字](../problems/cn_special/LCR/LCR_061_qn8gGX.md) | Medium | `未刷` | 53.8% | 93 | Primary |
| LCR 076 | [数组中的第 K 个最大元素](../problems/cn_special/LCR/LCR_076_xx4gT2.md) | Medium | `未刷` | 65.7% | 116 | Primary |
| LCR 078 | [合并 K 个升序链表](../problems/cn_special/LCR/LCR_078_vvXgSW.md) | Hard | `未刷` | 65.7% | 125 | Secondary |
| LCR 159 | [库存管理 III](../problems/cn_special/LCR/LCR_159_zui-xiao-de-kge-shu-lcof.md) | Easy | `未刷` | 57.7% | 608 | Primary |
| LCR 168 | [丑数](../problems/cn_special/LCR/LCR_168_chou-shu-lcof.md) | Medium | `未刷` | 63.9% | 525 | Secondary |
| 面试题 17.09 | [第 k 个数](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_17_09_get-kth-magic-number-lcci.md) | Medium | `未刷` | 55.3% | 261 | Secondary |
| 面试题 17.14 | [最小K个数](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_17_14_smallest-k-lcci.md) | Medium | `未刷` | 56.6% | 257 | Primary |
