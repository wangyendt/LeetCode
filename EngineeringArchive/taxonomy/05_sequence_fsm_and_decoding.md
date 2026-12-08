# D05 — 手势/语音序列切分、在线状态机、模板匹配与滞回 DP

[Taxonomy index](README.md)

## Domain Engineering Rationale & Project Mapping

把事件序列转成有限状态、对齐路径或切分边界；显式表示冷却期和历史状态。

- `Wearable Gesture FSM & Hysteresis`
- `Micro-Gesture Sequence Decoding`
- `EMG & Silent-Speech Segmentation`
- `Edge Keyword Spotting (KWS)`
- `DTW Template Alignment`

## Subpattern Summary

| Subpattern | Primary | Secondary | Solved | New & unsolved |
| --- | --- | --- | --- | --- |
| `hysteresis_cooldown_and_state_machine_dp` | 8 | 2 | 4 | 2 |
| `sequence_alignment_dtw_and_edit_dp` | 21 | 6 | 15 | 4 |
| `segmentation_and_partition_dp` | 330 | 309 | 249 | 209 |
| `trie_kmp_automaton_and_pattern_matching` | 91 | 18 | 45 | 30 |

## Top 25 Post-2023 Unsolved Gems

245 in this domain (front-end numeric ID > 2750).

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 3149 | [找出分数最低的排列](../problems/algorithms/3000-3499/3149_find-the-minimum-cost-array-permutation.md) | Hard | `新题2023+` | 40.7% | 18 | Primary |
| 3500 | [将数组分割为子数组的最小代价](../problems/algorithms/3500-3999/3500_minimum-cost-to-divide-array-into-subarrays.md) | Hard | `新题2023+` | 45.6% | 10 | Primary |
| 2850 | [将石头分散到网格图的最少移动次数](../problems/algorithms/2500-2999/2850_minimum-moves-to-spread-stones-over-grid.md) | Medium | `新题2023+` | 60.0% | 85 | Primary |
| 3003 | [执行操作后的最大分割数量](../problems/algorithms/3000-3499/3003_maximize-the-number-of-partitions-after-operations.md) | Hard | `新题2023+` | 46.8% | 39 | Secondary |
| 3539 | [魔法序列的数组乘积之和](../problems/algorithms/3500-3999/3539_find-sum-of-array-product-of-magical-sequences.md) | Hard | `新题2023+` | 70.0% | 25 | Secondary |
| 3376 | [破解锁的最少时间 I](../problems/algorithms/3000-3499/3376_minimum-time-to-break-locks-i.md) | Medium | `新题2023+` | 53.2% | 22 | Primary |
| 3276 | [选择矩阵中单元格的最大得分](../problems/algorithms/3000-3499/3276_select-cells-in-grid-with-maximum-score.md) | Hard | `新题2023+` | 28.5% | 21 | Primary |
| 2915 | [和为目标值的最长子序列的长度](../problems/algorithms/2500-2999/2915_length-of-the-longest-subsequence-that-sums-to-target.md) | Medium | `新题2023+` | 54.1% | 91 | Primary |
| 3533 | [判断连接可整除性](../problems/algorithms/3500-3999/3533_concatenated-divisibility.md) | Hard | `新题2023+` | 44.5% | 9 | Primary |
| 3444 | [使数组包含目标值倍数的最少增量](../problems/algorithms/3000-3499/3444_minimum-increments-for-target-multiples-in-an-array.md) | Hard | `新题2023+` | 46.1% | 8 | Primary |
| 3530 | [有向无环图中合法拓扑排序的最大利润](../problems/algorithms/3500-3999/3530_maximum-profit-from-valid-topological-order-in-dag.md) | Hard | `新题2023+` | 43.7% | 7 | Secondary |
| 3615 | [图中的最长回文路径](../problems/algorithms/3500-3999/3615_longest-palindromic-path-in-graph.md) | Hard | `新题2023+` | 40.9% | 7 | Primary |
| 3291 | [形成目标字符串需要的最少字符串数 I](../problems/algorithms/3000-3499/3291_minimum-number-of-valid-strings-to-form-target-i.md) | Medium | `新题2023+` | 39.4% | 48 | Primary |
| 2977 | [转换字符串的最小成本 II](../problems/algorithms/2500-2999/2977_minimum-cost-to-convert-string-ii.md) | Hard | `新题2023+` | 49.1% | 43 | Primary |
| 3043 | [最长公共前缀的长度](../problems/algorithms/3000-3499/3043_find-the-length-of-the-longest-common-prefix.md) | Medium | `新题2023+` | 56.0% | 38 | Primary |
| 3292 | [形成目标字符串需要的最少字符串数 II](../problems/algorithms/3000-3499/3292_minimum-number-of-valid-strings-to-form-target-ii.md) | Hard | `新题2023+` | 56.8% | 38 | Primary |
| 3575 | [最大好子树分数](../problems/algorithms/3500-3999/3575_maximum-good-subtree-score.md) | Hard | `新题2023+` | 54.5% | 4 | Secondary |
| 2902 | [和带限制的子多重集合的数目](../problems/algorithms/2500-2999/2902_count-of-sub-multisets-with-bounded-sum.md) | Hard | `新题2023+` | 35.0% | 33 | Primary |
| 3093 | [最长公共后缀查询](../problems/algorithms/3000-3499/3093_longest-common-suffix-queries.md) | Hard | `新题2023+` | 45.9% | 31 | Primary |
| 3857 | [拆分到 1 的最小总代价](../problems/algorithms/3500-3999/3857_minimum-cost-to-split-into-ones.md) | Medium | `新题2023+` | 79.9% | 3 | Primary |
| 4027 | [电梯请求 III](../problems/algorithms/4000-4499/4027_elevator-requests-iii.md) | Hard | `新题2023+` | 66.7% | 3 | Primary |
| 3045 | [统计前后缀下标对 II](../problems/algorithms/3000-3499/3045_count-prefix-and-suffix-pairs-ii.md) | Hard | `新题2023+` | 35.0% | 27 | Primary |
| 3213 | [最小代价构造字符串](../problems/algorithms/3000-3499/3213_construct-string-with-minimum-cost.md) | Hard | `新题2023+` | 25.4% | 22 | Primary |
| 2935 | [找出强数对的最大异或值 II](../problems/algorithms/2500-2999/2935_maximum-strong-pair-xor-ii.md) | Hard | `新题2023+` | 43.3% | 20 | Secondary |
| 3573 | [买卖股票的最佳时机 V](../problems/algorithms/3500-3999/3573_best-time-to-buy-and-sell-stock-v.md) | Medium | `新题2023+` | 63.0% | 43 | Primary |

## Canonical Classics

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 309 | [买卖股票的最佳时机含冷冻期](../problems/algorithms/0001-0499/0309_best-time-to-buy-and-sell-stock-with-cooldown.md) | Medium | `未刷` | 65.6% | 1947 | Primary |
| 208 | [实现 Trie (前缀树)](../problems/algorithms/0001-0499/0208_implement-trie-prefix-tree.md) | Medium | `已刷` | 72.4% | 2013 | Primary |
| 1143 | [最长公共子序列](../problems/algorithms/1000-1499/1143_longest-common-subsequence.md) | Medium | `已刷` | 67.9% | 1973 | Primary |
| 131 | [分割回文串](../problems/algorithms/0001-0499/0131_palindrome-partitioning.md) | Medium | `已刷` | 75.0% | 2281 | Primary |
| 132 | [分割回文串 II](../problems/algorithms/0001-0499/0132_palindrome-partitioning-ii.md) | Hard | `已刷` | 51.3% | 870 | Primary |
| 1745 | [分割回文串 IV](../problems/algorithms/1500-1999/1745_palindrome-partitioning-iv.md) | Hard | `已刷` | 59.8% | 92 | Primary |
| 139 | [单词拆分](../problems/algorithms/0001-0499/0139_word-break.md) | Medium | `已刷` | 60.9% | 3044 | Primary |
| 91 | [解码方法](../problems/algorithms/0001-0499/0091_decode-ways.md) | Medium | `已刷` | 35.2% | 1683 | Primary |
| 140 | [单词拆分 II](../problems/algorithms/0001-0499/0140_word-break-ii.md) | Hard | `已刷` | 61.7% | 824 | Primary |
| 639 | [解码方法 II](../problems/algorithms/0500-0999/0639_decode-ways-ii.md) | Hard | `未刷` | 36.2% | 269 | Primary |
| 72 | [编辑距离](../problems/algorithms/0001-0499/0072_edit-distance.md) | Medium | `已刷` | 64.2% | 3993 | Primary |
| 1278 | [分割回文串 III](../problems/algorithms/1000-1499/1278_palindrome-partitioning-iii.md) | Hard | `已刷` | 71.0% | 185 | Primary |
| 698 | [划分为k个相等的子集](../problems/algorithms/0500-0999/0698_partition-to-k-equal-sum-subsets.md) | Medium | `未刷` | 42.6% | 1171 | Primary |
| LCR 062 | [实现 Trie (前缀树)](../problems/cn_special/LCR/LCR_062_QC3q1f.md) | Medium | `未刷` | 75.0% | 69 | Primary |
| 1125 | [最小的必要团队](../problems/algorithms/1000-1499/1125_smallest-sufficient-team.md) | Hard | `已刷` | 60.8% | 223 | Primary |
| 1994 | [好子集的数目](../problems/algorithms/1500-1999/1994_the-number-of-good-subsets.md) | Hard | `已刷` | 55.1% | 161 | Primary |
| 2305 | [公平分发饼干](../problems/algorithms/2000-2499/2305_fair-distribution-of-cookies.md) | Medium | `已刷` | 74.3% | 121 | Primary |
| 1986 | [完成任务的最少工作时间段](../problems/algorithms/1500-1999/1986_minimum-number-of-work-sessions-to-finish-the-tasks.md) | Medium | `已刷` | 38.4% | 112 | Primary |
| 2035 | [将数组分成两个数组并最小化数组和的差](../problems/algorithms/2000-2499/2035_partition-array-into-two-arrays-to-minimize-sum-difference.md) | Hard | `已刷` | 39.9% | 92 | Primary |
| 1879 | [两个数组最小的异或值之和](../problems/algorithms/1500-1999/1879_minimum-xor-sum-of-two-arrays.md) | Hard | `已刷` | 58.9% | 63 | Primary |
| 2547 | [拆分数组的最小代价](../problems/algorithms/2500-2999/2547_minimum-cost-to-split-an-array.md) | Hard | `已刷` | 63.1% | 51 | Primary |
| 410 | [分割数组的最大值](../problems/algorithms/0001-0499/0410_split-array-largest-sum.md) | Hard | `未刷` | 61.0% | 1148 | Primary |
| 3149 | [找出分数最低的排列](../problems/algorithms/3000-3499/3149_find-the-minimum-cost-array-permutation.md) | Hard | `新题2023+` | 40.7% | 18 | Primary |
| LCR 094 | [分割回文串 II](../problems/cn_special/LCR/LCR_094_omKAoA.md) | Hard | `未刷` | 56.5% | 86 | Primary |
| 847 | [访问所有节点的最短路径](../problems/algorithms/0500-0999/0847_shortest-path-visiting-all-nodes.md) | Hard | `已刷` | 67.7% | 442 | Primary |

## Complete Problem Index

### hysteresis_cooldown_and_state_machine_dp

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 121 | [买卖股票的最佳时机](../problems/algorithms/0001-0499/0121_best-time-to-buy-and-sell-stock.md) | Easy | `已刷` | 60.5% | 4163 | Primary |
| 122 | [买卖股票的最佳时机 II](../problems/algorithms/0001-0499/0122_best-time-to-buy-and-sell-stock-ii.md) | Medium | `已刷` | 75.9% | 2920 | Primary |
| 123 | [买卖股票的最佳时机 III](../problems/algorithms/0001-0499/0123_best-time-to-buy-and-sell-stock-iii.md) | Hard | `已刷` | 63.0% | 1969 | Primary |
| 188 | [买卖股票的最佳时机 IV](../problems/algorithms/0001-0499/0188_best-time-to-buy-and-sell-stock-iv.md) | Hard | `已刷` | 55.2% | 1384 | Primary |
| 309 | [买卖股票的最佳时机含冷冻期](../problems/algorithms/0001-0499/0309_best-time-to-buy-and-sell-stock-with-cooldown.md) | Medium | `未刷` | 65.6% | 1947 | Primary |
| 458 | [可怜的小猪](../problems/algorithms/0001-0499/0458_poor-pigs.md) | Hard | `未刷` | 64.2% | 450 | Primary |
| 621 | [任务调度器](../problems/algorithms/0500-0999/0621_task-scheduler.md) | Medium | `未刷` | 61.3% | 1380 | Secondary |
| 714 | [买卖股票的最佳时机含手续费](../problems/algorithms/0500-0999/0714_best-time-to-buy-and-sell-stock-with-transaction-fee.md) | Medium | `未刷` | 77.7% | 1200 | Primary |
| 3573 | [买卖股票的最佳时机 V](../problems/algorithms/3500-3999/3573_best-time-to-buy-and-sell-stock-v.md) | Medium | `新题2023+` | 63.0% | 43 | Primary |
| 3652 | [按策略买卖股票的最佳时机](../problems/algorithms/3500-3999/3652_best-time-to-buy-and-sell-stock-using-strategy.md) | Medium | `新题2023+` | 53.4% | 56 | Secondary |

### sequence_alignment_dtw_and_edit_dp

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 72 | [编辑距离](../problems/algorithms/0001-0499/0072_edit-distance.md) | Medium | `已刷` | 64.2% | 3993 | Primary |
| 300 | [最长递增子序列](../problems/algorithms/0001-0499/0300_longest-increasing-subsequence.md) | Medium | `未刷` | 59.2% | 4344 | Primary |
| 334 | [递增的三元子序列](../problems/algorithms/0001-0499/0334_increasing-triplet-subsequence.md) | Medium | `未刷` | 43.1% | 940 | Primary |
| 354 | [俄罗斯套娃信封问题](../problems/algorithms/0001-0499/0354_russian-doll-envelopes.md) | Hard | `已刷` | 35.2% | 1161 | Primary |
| 583 | [两个字符串的删除操作](../problems/algorithms/0500-0999/0583_delete-operation-for-two-strings.md) | Medium | `未刷` | 68.8% | 777 | Primary |
| 646 | [最长数对链](../problems/algorithms/0500-0999/0646_maximum-length-of-pair-chain.md) | Medium | `未刷` | 64.6% | 505 | Primary |
| 673 | [最长递增子序列的个数](../problems/algorithms/0500-0999/0673_number-of-longest-increasing-subsequence.md) | Medium | `未刷` | 46.2% | 1009 | Primary |
| 712 | [两个字符串的最小ASCII删除和](../problems/algorithms/0500-0999/0712_minimum-ascii-delete-sum-for-two-strings.md) | Medium | `未刷` | 74.7% | 482 | Primary |
| 944 | [删列造序](../problems/algorithms/0500-0999/0944_delete-columns-to-make-sorted.md) | Easy | `未刷` | 70.6% | 131 | Primary |
| 1035 | [不相交的线](../problems/algorithms/1000-1499/1035_uncrossed-lines.md) | Medium | `已刷` | 75.5% | 699 | Primary |
| 1092 | [最短公共超序列](../problems/algorithms/1000-1499/1092_shortest-common-supersequence.md) | Hard | `已刷` | 55.5% | 304 | Primary |
| 1143 | [最长公共子序列](../problems/algorithms/1000-1499/1143_longest-common-subsequence.md) | Medium | `已刷` | 67.9% | 1973 | Primary |
| 1187 | [使数组严格递增](../problems/algorithms/1000-1499/1187_make-array-strictly-increasing.md) | Hard | `已刷` | 60.4% | 260 | Primary |
| 1458 | [两个子序列的最大点积](../problems/algorithms/1000-1499/1458_max-dot-product-of-two-subsequences.md) | Hard | `已刷` | 61.4% | 167 | Primary |
| 1626 | [无矛盾的最佳球队](../problems/algorithms/1500-1999/1626_best-team-with-no-conflicts.md) | Medium | `已刷` | 56.0% | 251 | Primary |
| 1713 | [得到子序列的最少操作次数](../problems/algorithms/1500-1999/1713_minimum-operations-to-make-a-subsequence.md) | Hard | `已刷` | 50.6% | 230 | Primary |
| 1964 | [找出到每个位置为止最长的有效障碍赛跑路线](../problems/algorithms/1500-1999/1964_find-the-longest-valid-obstacle-course-at-each-position.md) | Hard | `已刷` | 51.4% | 102 | Primary |
| 2111 | [使数组 K 递增的最少操作次数](../problems/algorithms/2000-2499/2111_minimum-operations-to-make-the-array-k-increasing.md) | Hard | `已刷` | 46.5% | 103 | Primary |
| 2207 | [字符串中最多数目的子序列](../problems/algorithms/2000-2499/2207_maximize-number-of-subsequences-in-a-string.md) | Medium | `已刷` | 41.2% | 65 | Secondary |
| 2407 | [最长递增子序列 II](../problems/algorithms/2000-2499/2407_longest-increasing-subsequence-ii.md) | Hard | `已刷` | 33.7% | 107 | Secondary |
| 2486 | [追加字符以获得子序列](../problems/algorithms/2000-2499/2486_append-characters-to-string-to-make-subsequence.md) | Medium | `已刷` | 70.6% | 34 | Secondary |
| 2565 | [最少得分子序列](../problems/algorithms/2500-2999/2565_subsequence-with-the-minimum-score.md) | Hard | `已刷` | 39.4% | 52 | Secondary |
| 2771 | [构造最长非递减子数组](../problems/algorithms/2500-2999/2771_longest-non-decreasing-subarray-from-two-arrays.md) | Medium | `新题2023+` | 39.2% | 50 | Primary |
| 2800 | [包含三个字符串的最短字符串](../problems/algorithms/2500-2999/2800_shortest-string-that-contains-three-strings.md) | Medium | `新题2023+` | 37.3% | 25 | Secondary |
| 2937 | [使三个字符串相等](../problems/algorithms/2500-2999/2937_make-three-strings-equal.md) | Easy | `新题2023+` | 49.6% | 11 | Secondary |
| 3288 | [最长上升路径的长度](../problems/algorithms/3000-3499/3288_length-of-the-longest-increasing-path.md) | Hard | `新题2023+` | 26.1% | 13 | Primary |
| LCR 095 | [最长公共子序列](../problems/cn_special/LCR/LCR_095_qJnOS7.md) | Medium | `未刷` | 64.6% | 195 | Primary |

### segmentation_and_partition_dp

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 5 | [最长回文子串](../problems/algorithms/0001-0499/0005_longest-palindromic-substring.md) | Medium | `已刷` | 41.4% | 8220 | Secondary |
| 42 | [接雨水](../problems/algorithms/0001-0499/0042_trapping-rain-water.md) | Hard | `已刷` | 66.2% | 6500 | Secondary |
| 45 | [跳跃游戏 II](../problems/algorithms/0001-0499/0045_jump-game-ii.md) | Medium | `已刷` | 46.2% | 3129 | Primary |
| 53 | [最大子数组和](../problems/algorithms/0001-0499/0053_maximum-subarray.md) | Medium | `已刷` | 57.0% | 7537 | Primary |
| 55 | [跳跃游戏](../problems/algorithms/0001-0499/0055_jump-game.md) | Medium | `已刷` | 45.6% | 3343 | Primary |
| 62 | [不同路径](../problems/algorithms/0001-0499/0062_unique-paths.md) | Medium | `已刷` | 70.6% | 2405 | Secondary |
| 63 | [不同路径 II](../problems/algorithms/0001-0499/0063_unique-paths-ii.md) | Medium | `已刷` | 42.7% | 1525 | Secondary |
| 64 | [最小路径和](../problems/algorithms/0001-0499/0064_minimum-path-sum.md) | Medium | `已刷` | 72.5% | 1983 | Secondary |
| 70 | [爬楼梯](../problems/algorithms/0001-0499/0070_climbing-stairs.md) | Easy | `已刷` | 55.9% | 4160 | Secondary |
| 85 | [最大矩形](../problems/algorithms/0001-0499/0085_maximal-rectangle.md) | Hard | `已刷` | 57.1% | 1863 | Secondary |
| 87 | [扰乱字符串](../problems/algorithms/0001-0499/0087_scramble-string.md) | Hard | `已刷` | 47.6% | 634 | Primary |
| 91 | [解码方法](../problems/algorithms/0001-0499/0091_decode-ways.md) | Medium | `已刷` | 35.2% | 1683 | Primary |
| 95 | [不同的二叉搜索树 II](../problems/algorithms/0001-0499/0095_unique-binary-search-trees-ii.md) | Medium | `已刷` | 74.7% | 1674 | Secondary |
| 96 | [不同的二叉搜索树](../problems/algorithms/0001-0499/0096_unique-binary-search-trees.md) | Medium | `已刷` | 71.4% | 2755 | Secondary |
| 97 | [交错字符串](../problems/algorithms/0001-0499/0097_interleaving-string.md) | Medium | `已刷` | 47.1% | 1226 | Primary |
| 115 | [不同的子序列](../problems/algorithms/0001-0499/0115_distinct-subsequences.md) | Hard | `已刷` | 53.9% | 1461 | Primary |
| 118 | [杨辉三角](../problems/algorithms/0001-0499/0118_pascals-triangle.md) | Easy | `已刷` | 77.8% | 1404 | Primary |
| 119 | [杨辉三角 II](../problems/algorithms/0001-0499/0119_pascals-triangle-ii.md) | Easy | `已刷` | 69.6% | 620 | Primary |
| 120 | [三角形最小路径和](../problems/algorithms/0001-0499/0120_triangle.md) | Medium | `已刷` | 69.7% | 1568 | Primary |
| 124 | [二叉树中的最大路径和](../problems/algorithms/0001-0499/0124_binary-tree-maximum-path-sum.md) | Hard | `已刷` | 48.6% | 2646 | Secondary |
| 131 | [分割回文串](../problems/algorithms/0001-0499/0131_palindrome-partitioning.md) | Medium | `已刷` | 75.0% | 2281 | Primary |
| 132 | [分割回文串 II](../problems/algorithms/0001-0499/0132_palindrome-partitioning-ii.md) | Hard | `已刷` | 51.3% | 870 | Primary |
| 139 | [单词拆分](../problems/algorithms/0001-0499/0139_word-break.md) | Medium | `已刷` | 60.9% | 3044 | Primary |
| 140 | [单词拆分 II](../problems/algorithms/0001-0499/0140_word-break-ii.md) | Hard | `已刷` | 61.7% | 824 | Primary |
| 152 | [乘积最大子数组](../problems/algorithms/0001-0499/0152_maximum-product-subarray.md) | Medium | `已刷` | 45.0% | 2657 | Primary |
| 174 | [地下城游戏](../problems/algorithms/0001-0499/0174_dungeon-game.md) | Hard | `已刷` | 49.1% | 976 | Secondary |
| 198 | [打家劫舍](../problems/algorithms/0001-0499/0198_house-robber.md) | Medium | `已刷` | 56.6% | 3604 | Primary |
| 213 | [打家劫舍 II](../problems/algorithms/0001-0499/0213_house-robber-ii.md) | Medium | `已刷` | 46.3% | 1815 | Primary |
| 221 | [最大正方形](../problems/algorithms/0001-0499/0221_maximal-square.md) | Medium | `已刷` | 52.2% | 1956 | Secondary |
| 233 | [数字 1 的个数](../problems/algorithms/0001-0499/0233_number-of-digit-one.md) | Hard | `已刷` | 50.0% | 641 | Primary |
| 264 | [丑数 II](../problems/algorithms/0001-0499/0264_ugly-number-ii.md) | Medium | `已刷` | 58.2% | 1318 | Primary |
| 279 | [完全平方数](../problems/algorithms/0001-0499/0279_perfect-squares.md) | Medium | `已刷` | 68.2% | 2410 | Primary |
| 312 | [戳气球](../problems/algorithms/0001-0499/0312_burst-balloons.md) | Hard | `已刷` | 71.0% | 1528 | Primary |
| 313 | [超级丑数](../problems/algorithms/0001-0499/0313_super-ugly-number.md) | Medium | `未刷` | 54.7% | 445 | Primary |
| 322 | [零钱兑换](../problems/algorithms/0001-0499/0322_coin-change.md) | Medium | `未刷` | 53.7% | 3325 | Primary |
| 329 | [矩阵中的最长递增路径](../problems/algorithms/0001-0499/0329_longest-increasing-path-in-a-matrix.md) | Hard | `已刷` | 53.9% | 950 | Secondary |
| 337 | [打家劫舍 III](../problems/algorithms/0001-0499/0337_house-robber-iii.md) | Medium | `未刷` | 62.7% | 2214 | Secondary |
| 338 | [比特位计数](../problems/algorithms/0001-0499/0338_counting-bits.md) | Easy | `未刷` | 78.9% | 1448 | Secondary |
| 343 | [整数拆分](../problems/algorithms/0001-0499/0343_integer-break.md) | Medium | `未刷` | 65.1% | 1567 | Primary |
| 357 | [统计各位数字都不同的数字个数](../problems/algorithms/0001-0499/0357_count-numbers-with-unique-digits.md) | Medium | `未刷` | 61.0% | 378 | Primary |
| 368 | [最大整除子集](../problems/algorithms/0001-0499/0368_largest-divisible-subset.md) | Medium | `未刷` | 47.5% | 662 | Primary |
| 375 | [猜数字大小 II](../problems/algorithms/0001-0499/0375_guess-number-higher-or-lower-ii.md) | Medium | `未刷` | 64.3% | 661 | Secondary |
| 376 | [摆动序列](../problems/algorithms/0001-0499/0376_wiggle-subsequence.md) | Medium | `已刷` | 46.1% | 1327 | Primary |
| 377 | [组合总和 Ⅳ](../problems/algorithms/0001-0499/0377_combination-sum-iv.md) | Medium | `未刷` | 53.7% | 1243 | Primary |
| 392 | [判断子序列](../problems/algorithms/0001-0499/0392_is-subsequence.md) | Easy | `未刷` | 53.2% | 1280 | Primary |
| 396 | [旋转函数](../problems/algorithms/0001-0499/0396_rotate-function.md) | Medium | `未刷` | 54.3% | 325 | Primary |
| 397 | [整数替换](../problems/algorithms/0001-0499/0397_integer-replacement.md) | Medium | `未刷` | 42.4% | 340 | Secondary |
| 403 | [青蛙过河](../problems/algorithms/0001-0499/0403_frog-jump.md) | Hard | `未刷` | 47.1% | 598 | Primary |
| 410 | [分割数组的最大值](../problems/algorithms/0001-0499/0410_split-array-largest-sum.md) | Hard | `未刷` | 61.0% | 1148 | Primary |
| 413 | [等差数列划分](../problems/algorithms/0001-0499/0413_arithmetic-slices.md) | Medium | `已刷` | 69.3% | 620 | Secondary |
| 416 | [分割等和子集](../problems/algorithms/0001-0499/0416_partition-equal-subset-sum.md) | Medium | `未刷` | 54.4% | 2626 | Primary |
| 435 | [无重叠区间](../problems/algorithms/0001-0499/0435_non-overlapping-intervals.md) | Medium | `未刷` | 53.7% | 1304 | Secondary |
| 446 | [等差数列划分 II - 子序列](../problems/algorithms/0001-0499/0446_arithmetic-slices-ii-subsequence.md) | Hard | `未刷` | 53.7% | 353 | Primary |
| 464 | [我能赢吗](../problems/algorithms/0001-0499/0464_can-i-win.md) | Medium | `未刷` | 40.9% | 596 | Primary |
| 466 | [统计重复个数](../problems/algorithms/0001-0499/0466_count-the-repetitions.md) | Hard | `未刷` | 41.8% | 283 | Primary |
| 467 | [环绕字符串中唯一的子字符串](../problems/algorithms/0001-0499/0467_unique-substrings-in-wraparound-string.md) | Medium | `未刷` | 53.2% | 469 | Primary |
| 472 | [连接词](../problems/algorithms/0001-0499/0472_concatenated-words.md) | Hard | `未刷` | 52.5% | 351 | Primary |
| 473 | [火柴拼正方形](../problems/algorithms/0001-0499/0473_matchsticks-to-square.md) | Medium | `未刷` | 47.3% | 591 | Secondary |
| 474 | [一和零](../problems/algorithms/0001-0499/0474_ones-and-zeroes.md) | Medium | `未刷` | 67.9% | 1366 | Primary |
| 486 | [预测赢家](../problems/algorithms/0001-0499/0486_predict-the-winner.md) | Medium | `未刷` | 60.5% | 803 | Secondary |
| 488 | [祖玛游戏](../problems/algorithms/0001-0499/0488_zuma-game.md) | Hard | `未刷` | 47.0% | 299 | Secondary |
| 494 | [目标和](../problems/algorithms/0001-0499/0494_target-sum.md) | Medium | `未刷` | 49.0% | 2340 | Primary |
| 509 | [斐波那契数](../problems/algorithms/0500-0999/0509_fibonacci-number.md) | Easy | `已刷` | 65.3% | 919 | Secondary |
| 514 | [自由之路](../problems/algorithms/0500-0999/0514_freedom-trail.md) | Hard | `未刷` | 54.7% | 355 | Secondary |
| 516 | [最长回文子序列](../problems/algorithms/0500-0999/0516_longest-palindromic-subsequence.md) | Medium | `未刷` | 67.6% | 1451 | Primary |
| 518 | [零钱兑换 II](../problems/algorithms/0500-0999/0518_coin-change-ii.md) | Medium | `未刷` | 65.0% | 1516 | Primary |
| 526 | [优美的排列](../problems/algorithms/0500-0999/0526_beautiful-arrangement.md) | Medium | `未刷` | 71.7% | 463 | Primary |
| 542 | [01 矩阵](../problems/algorithms/0500-0999/0542_01-matrix.md) | Medium | `未刷` | 48.2% | 1054 | Secondary |
| 546 | [移除盒子](../problems/algorithms/0500-0999/0546_remove-boxes.md) | Hard | `未刷` | 60.1% | 472 | Primary |
| 552 | [学生出勤记录 II](../problems/algorithms/0500-0999/0552_student-attendance-record-ii.md) | Hard | `未刷` | 62.6% | 364 | Primary |
| 553 | [最优除法](../problems/algorithms/0500-0999/0553_optimal-division.md) | Medium | `未刷` | 64.9% | 242 | Secondary |
| 576 | [出界的路径数](../problems/algorithms/0500-0999/0576_out-of-boundary-paths.md) | Medium | `未刷` | 47.6% | 346 | Primary |
| 600 | [不含连续1的非负整数](../problems/algorithms/0500-0999/0600_non-negative-integers-without-consecutive-ones.md) | Hard | `未刷` | 52.0% | 421 | Primary |
| 629 | [K 个逆序对数组](../problems/algorithms/0500-0999/0629_k-inverse-pairs-array.md) | Hard | `未刷` | 49.9% | 341 | Primary |
| 638 | [大礼包](../problems/algorithms/0500-0999/0638_shopping-offers.md) | Medium | `未刷` | 62.1% | 464 | Primary |
| 639 | [解码方法 II](../problems/algorithms/0500-0999/0639_decode-ways-ii.md) | Hard | `未刷` | 36.2% | 269 | Primary |
| 647 | [回文子串](../problems/algorithms/0500-0999/0647_palindromic-substrings.md) | Medium | `未刷` | 68.3% | 1535 | Primary |
| 650 | [两个键的键盘](../problems/algorithms/0500-0999/0650_2-keys-keyboard.md) | Medium | `未刷` | 58.0% | 588 | Primary |
| 664 | [奇怪的打印机](../problems/algorithms/0500-0999/0664_strange-printer.md) | Hard | `未刷` | 65.1% | 371 | Primary |
| 688 | [骑士在棋盘上的概率](../problems/algorithms/0500-0999/0688_knight-probability-in-chessboard.md) | Medium | `未刷` | 60.0% | 411 | Primary |
| 689 | [三个无重叠子数组的最大和](../problems/algorithms/0500-0999/0689_maximum-sum-of-3-non-overlapping-subarrays.md) | Hard | `未刷` | 58.6% | 451 | Secondary |
| 691 | [贴纸拼词](../problems/algorithms/0500-0999/0691_stickers-to-spell-word.md) | Hard | `未刷` | 57.1% | 329 | Primary |
| 698 | [划分为k个相等的子集](../problems/algorithms/0500-0999/0698_partition-to-k-equal-sum-subsets.md) | Medium | `未刷` | 42.6% | 1171 | Primary |
| 718 | [最长重复子数组](../problems/algorithms/0500-0999/0718_maximum-length-of-repeated-subarray.md) | Medium | `未刷` | 57.0% | 1265 | Secondary |
| 730 | [统计不同回文子序列](../problems/algorithms/0500-0999/0730_count-different-palindromic-subsequences.md) | Hard | `未刷` | 62.2% | 390 | Primary |
| 740 | [删除并获得点数](../problems/algorithms/0500-0999/0740_delete-and-earn.md) | Medium | `未刷` | 59.9% | 1271 | Primary |
| 741 | [摘樱桃](../problems/algorithms/0500-0999/0741_cherry-pickup.md) | Hard | `未刷` | 54.7% | 515 | Secondary |
| 746 | [使用最小花费爬楼梯](../problems/algorithms/0500-0999/0746_min-cost-climbing-stairs.md) | Easy | `未刷` | 68.0% | 1817 | Primary |
| 764 | [最大加号标志](../problems/algorithms/0500-0999/0764_largest-plus-sign.md) | Medium | `未刷` | 54.5% | 235 | Primary |
| 773 | [滑动谜题](../problems/algorithms/0500-0999/0773_sliding-puzzle.md) | Hard | `未刷` | 71.0% | 380 | Secondary |
| 787 | [K 站中转内最便宜的航班](../problems/algorithms/0500-0999/0787_cheapest-flights-within-k-stops.md) | Medium | `未刷` | 41.4% | 744 | Secondary |
| 788 | [旋转数字](../problems/algorithms/0500-0999/0788_rotated-digits.md) | Medium | `未刷` | 67.8% | 246 | Primary |
| 790 | [多米诺和托米诺平铺](../problems/algorithms/0500-0999/0790_domino-and-tromino-tiling.md) | Medium | `未刷` | 51.4% | 474 | Primary |
| 799 | [香槟塔](../problems/algorithms/0500-0999/0799_champagne-tower.md) | Medium | `未刷` | 56.5% | 341 | Secondary |
| 801 | [使序列递增的最小交换次数](../problems/algorithms/0500-0999/0801_minimum-swaps-to-make-sequences-increasing.md) | Hard | `未刷` | 51.5% | 480 | Primary |
| 805 | [数组的均值分割](../problems/algorithms/0500-0999/0805_split-array-with-same-average.md) | Hard | `未刷` | 42.5% | 325 | Primary |
| 808 | [分汤](../problems/algorithms/0500-0999/0808_soup-servings.md) | Medium | `未刷` | 58.8% | 295 | Secondary |
| 813 | [最大平均值和的分组](../problems/algorithms/0500-0999/0813_largest-sum-of-averages.md) | Medium | `未刷` | 63.7% | 459 | Secondary |
| 818 | [赛车](../problems/algorithms/0500-0999/0818_race-car.md) | Hard | `未刷` | 46.9% | 187 | Secondary |
| 823 | [带因子的二叉树](../problems/algorithms/0500-0999/0823_binary-trees-with-factors.md) | Medium | `未刷` | 47.4% | 246 | Primary |
| 828 | [统计子串中的唯一字符](../problems/algorithms/0500-0999/0828_count-unique-characters-of-all-substrings-of-a-given-string.md) | Hard | `未刷` | 68.5% | 399 | Primary |
| 834 | [树中距离之和](../problems/algorithms/0500-0999/0834_sum-of-distances-in-tree.md) | Hard | `未刷` | 62.2% | 555 | Secondary |
| 837 | [新 21 点](../problems/algorithms/0500-0999/0837_new-21-game.md) | Medium | `未刷` | 42.8% | 460 | Secondary |
| 838 | [推多米诺](../problems/algorithms/0500-0999/0838_push-dominoes.md) | Medium | `未刷` | 58.8% | 386 | Primary |
| 845 | [数组中的最长山脉](../problems/algorithms/0500-0999/0845_longest-mountain-in-array.md) | Medium | `未刷` | 43.6% | 318 | Secondary |
| 847 | [访问所有节点的最短路径](../problems/algorithms/0500-0999/0847_shortest-path-visiting-all-nodes.md) | Hard | `已刷` | 67.7% | 442 | Primary |
| 871 | [最低加油次数](../problems/algorithms/0500-0999/0871_minimum-number-of-refueling-stops.md) | Hard | `未刷` | 47.2% | 516 | Primary |
| 873 | [最长的斐波那契子序列的长度](../problems/algorithms/0500-0999/0873_length-of-longest-fibonacci-subsequence.md) | Medium | `未刷` | 56.2% | 434 | Secondary |
| 877 | [石子游戏](../problems/algorithms/0500-0999/0877_stone-game.md) | Medium | `未刷` | 77.6% | 588 | Secondary |
| 879 | [盈利计划](../problems/algorithms/0500-0999/0879_profitable-schemes.md) | Hard | `未刷` | 54.5% | 363 | Primary |
| 887 | [鸡蛋掉落](../problems/algorithms/0500-0999/0887_super-egg-drop.md) | Hard | `未刷` | 33.4% | 1119 | Primary |
| 894 | [所有可能的真二叉树](../problems/algorithms/0500-0999/0894_all-possible-full-binary-trees.md) | Medium | `未刷` | 80.4% | 435 | Secondary |
| 898 | [子数组按位或操作](../problems/algorithms/0500-0999/0898_bitwise-ors-of-subarrays.md) | Medium | `未刷` | 44.9% | 174 | Secondary |
| 902 | [最大为 N 的数字组合](../problems/algorithms/0500-0999/0902_numbers-at-most-n-given-digit-set.md) | Hard | `未刷` | 49.0% | 320 | Primary |
| 903 | [DI 序列的有效排列](../problems/algorithms/0500-0999/0903_valid-permutations-for-di-sequence.md) | Hard | `未刷` | 60.7% | 164 | Secondary |
| 907 | [子数组的最小值之和](../problems/algorithms/0500-0999/0907_sum-of-subarray-minimums.md) | Medium | `未刷` | 41.0% | 924 | Secondary |
| 918 | [环形子数组的最大和](../problems/algorithms/0500-0999/0918_maximum-sum-circular-subarray.md) | Medium | `未刷` | 47.2% | 917 | Secondary |
| 920 | [播放列表的数量](../problems/algorithms/0500-0999/0920_number-of-music-playlists.md) | Hard | `未刷` | 57.3% | 153 | Secondary |
| 926 | [将字符串翻转到单调递增](../problems/algorithms/0500-0999/0926_flip-string-to-monotone-increasing.md) | Medium | `未刷` | 64.1% | 394 | Primary |
| 931 | [下降路径最小和](../problems/algorithms/0500-0999/0931_minimum-falling-path-sum.md) | Medium | `未刷` | 67.7% | 468 | Secondary |
| 935 | [骑士拨号器](../problems/algorithms/0500-0999/0935_knight-dialer.md) | Medium | `未刷` | 68.6% | 208 | Primary |
| 940 | [不同的子序列 II](../problems/algorithms/0500-0999/0940_distinct-subsequences-ii.md) | Hard | `未刷` | 54.2% | 397 | Primary |
| 943 | [最短超级串](../problems/algorithms/0500-0999/0943_find-the-shortest-superstring.md) | Hard | `未刷` | 53.7% | 170 | Secondary |
| 956 | [最高的广告牌](../problems/algorithms/0500-0999/0956_tallest-billboard.md) | Hard | `未刷` | 50.7% | 222 | Primary |
| 960 | [删列造序 III](../problems/algorithms/0500-0999/0960_delete-columns-to-make-sorted-iii.md) | Hard | `未刷` | 70.0% | 108 | Primary |
| 964 | [表示数字的最少运算符](../problems/algorithms/0500-0999/0964_least-operators-to-express-number.md) | Hard | `未刷` | 48.4% | 72 | Secondary |
| 968 | [监控二叉树](../problems/algorithms/0500-0999/0968_binary-tree-cameras.md) | Hard | `未刷` | 53.3% | 833 | Secondary |
| 975 | [奇偶跳](../problems/algorithms/0500-0999/0975_odd-even-jump.md) | Hard | `未刷` | 51.0% | 199 | Secondary |
| 978 | [最长湍流子数组](../problems/algorithms/0500-0999/0978_longest-turbulent-subarray.md) | Medium | `未刷` | 48.3% | 280 | Secondary |
| 983 | [最低票价](../problems/algorithms/0500-0999/0983_minimum-cost-for-tickets.md) | Medium | `未刷` | 63.8% | 733 | Primary |
| 996 | [平方数组的数目](../problems/algorithms/0500-0999/0996_number-of-squareful-arrays.md) | Hard | `未刷` | 55.2% | 140 | Primary |
| 1000 | [合并石头的最低成本](../problems/algorithms/1000-1499/1000_minimum-cost-to-merge-stones.md) | Hard | `未刷` | 55.5% | 438 | Secondary |
| 1012 | [至少有 1 位重复的数字](../problems/algorithms/1000-1499/1012_numbers-with-repeated-digits.md) | Hard | `未刷` | 55.5% | 292 | Primary |
| 1014 | [最佳观光组合](../problems/algorithms/1000-1499/1014_best-sightseeing-pair.md) | Medium | `未刷` | 59.4% | 509 | Primary |
| 1024 | [视频拼接](../problems/algorithms/1000-1499/1024_video-stitching.md) | Medium | `未刷` | 53.3% | 389 | Primary |
| 1025 | [除数博弈](../problems/algorithms/1000-1499/1025_divisor-game.md) | Easy | `未刷` | 71.1% | 455 | Secondary |
| 1027 | [最长等差数列](../problems/algorithms/1000-1499/1027_longest-arithmetic-subsequence.md) | Medium | `未刷` | 51.5% | 448 | Primary |
| 1031 | [两个无重叠子数组的最大和](../problems/algorithms/1000-1499/1031_maximum-sum-of-two-non-overlapping-subarrays.md) | Medium | `已刷` | 67.1% | 330 | Secondary |
| 1039 | [多边形三角剖分的最低得分](../problems/algorithms/1000-1499/1039_minimum-score-triangulation-of-polygon.md) | Medium | `已刷` | 69.8% | 385 | Secondary |
| 1043 | [分隔数组以得到最大和](../problems/algorithms/1000-1499/1043_partition-array-for-maximum-sum.md) | Medium | `已刷` | 75.6% | 330 | Primary |
| 1048 | [最长字符串链](../problems/algorithms/1000-1499/1048_longest-string-chain.md) | Medium | `已刷` | 57.8% | 377 | Primary |
| 1049 | [最后一块石头的重量 II](../problems/algorithms/1000-1499/1049_last-stone-weight-ii.md) | Medium | `已刷` | 72.0% | 1082 | Primary |
| 1105 | [填充书架](../problems/algorithms/1000-1499/1105_filling-bookcase-shelves.md) | Medium | `已刷` | 68.4% | 322 | Primary |
| 1125 | [最小的必要团队](../problems/algorithms/1000-1499/1125_smallest-sufficient-team.md) | Hard | `已刷` | 60.8% | 223 | Primary |
| 1130 | [叶值的最小代价生成树](../problems/algorithms/1000-1499/1130_minimum-cost-tree-from-leaf-values.md) | Medium | `已刷` | 71.6% | 436 | Secondary |
| 1137 | [第 N 个泰波那契数](../problems/algorithms/1000-1499/1137_n-th-tribonacci-number.md) | Easy | `已刷` | 60.7% | 367 | Secondary |
| 1139 | [最大的以 1 为边界的正方形](../problems/algorithms/1000-1499/1139_largest-1-bordered-square.md) | Medium | `已刷` | 56.2% | 240 | Secondary |
| 1147 | [段式回文](../problems/algorithms/1000-1499/1147_longest-chunked-palindrome-decomposition.md) | Hard | `已刷` | 58.5% | 165 | Secondary |
| 1155 | [掷骰子等于目标和的方法数](../problems/algorithms/1000-1499/1155_number-of-dice-rolls-with-target-sum.md) | Medium | `已刷` | 66.1% | 321 | Primary |
| 1162 | [地图分析](../problems/algorithms/1000-1499/1162_as-far-from-land-as-possible.md) | Medium | `已刷` | 47.9% | 438 | Secondary |
| 1186 | [删除一次得到子数组最大和](../problems/algorithms/1000-1499/1186_maximum-subarray-sum-with-one-deletion.md) | Medium | `已刷` | 53.1% | 403 | Primary |
| 1191 | [K 次串联后最大子数组之和](../problems/algorithms/1000-1499/1191_k-concatenation-maximum-sum.md) | Medium | `已刷` | 29.6% | 181 | Primary |
| 1218 | [最长定差子序列](../problems/algorithms/1000-1499/1218_longest-arithmetic-subsequence-of-given-difference.md) | Medium | `已刷` | 49.3% | 355 | Primary |
| 1220 | [统计元音字母序列的数目](../problems/algorithms/1000-1499/1220_count-vowels-permutation.md) | Hard | `已刷` | 61.0% | 206 | Primary |
| 1223 | [掷骰子模拟](../problems/algorithms/1000-1499/1223_dice-roll-simulation.md) | Hard | `已刷` | 62.1% | 240 | Primary |
| 1227 | [飞机座位分配概率](../problems/algorithms/1000-1499/1227_airplane-seat-assignment-probability.md) | Medium | `未刷` | 70.2% | 185 | Secondary |
| 1235 | [规划兼职工作](../problems/algorithms/1000-1499/1235_maximum-profit-in-job-scheduling.md) | Hard | `已刷` | 60.3% | 513 | Secondary |
| 1255 | [得分最高的单词集合](../problems/algorithms/1000-1499/1255_maximum-score-words-formed-by-letters.md) | Hard | `已刷` | 79.3% | 168 | Secondary |
| 1262 | [可被三整除的最大和](../problems/algorithms/1000-1499/1262_greatest-sum-divisible-by-three.md) | Medium | `已刷` | 58.8% | 427 | Primary |
| 1269 | [停在原地的方案数](../problems/algorithms/1000-1499/1269_number-of-ways-to-stay-in-the-same-place-after-some-steps.md) | Hard | `已刷` | 49.5% | 240 | Primary |
| 1277 | [统计全为 1 的正方形子矩阵](../problems/algorithms/1000-1499/1277_count-square-submatrices-with-all-ones.md) | Medium | `已刷` | 76.4% | 398 | Secondary |
| 1278 | [分割回文串 III](../problems/algorithms/1000-1499/1278_palindrome-partitioning-iii.md) | Hard | `已刷` | 71.0% | 185 | Primary |
| 1289 | [下降路径最小和  II](../problems/algorithms/1000-1499/1289_minimum-falling-path-sum-ii.md) | Hard | `已刷` | 62.7% | 239 | Secondary |
| 1301 | [最大得分的路径数目](../problems/algorithms/1000-1499/1301_number-of-paths-with-max-score.md) | Hard | `已刷` | 46.6% | 120 | Secondary |
| 1312 | [让字符串成为回文串的最少插入次数](../problems/algorithms/1000-1499/1312_minimum-insertion-steps-to-make-a-string-palindrome.md) | Hard | `已刷` | 71.4% | 309 | Primary |
| 1320 | [二指输入的的最小距离](../problems/algorithms/1000-1499/1320_minimum-distance-to-type-a-word-using-two-fingers.md) | Hard | `已刷` | 72.9% | 129 | Primary |
| 1326 | [灌溉花园的最少水龙头数目](../problems/algorithms/1000-1499/1326_minimum-number-of-taps-to-open-to-water-a-garden.md) | Hard | `已刷` | 54.8% | 305 | Secondary |
| 1334 | [阈值距离内邻居最少的城市](../problems/algorithms/1000-1499/1334_find-the-city-with-the-smallest-number-of-neighbors-at-a-threshold-distance.md) | Medium | `已刷` | 64.2% | 242 | Secondary |
| 1335 | [工作计划的最低难度](../problems/algorithms/1000-1499/1335_minimum-difficulty-of-a-job-schedule.md) | Hard | `已刷` | 67.7% | 232 | Secondary |
| 1340 | [跳跃游戏 V](../problems/algorithms/1000-1499/1340_jump-game-v.md) | Hard | `已刷` | 68.4% | 153 | Primary |
| 1349 | [参加考试的最大学生数](../problems/algorithms/1000-1499/1349_maximum-students-taking-exam.md) | Hard | `已刷` | 63.6% | 251 | Primary |
| 1359 | [有效的快递序列数目](../problems/algorithms/1000-1499/1359_count-all-valid-pickup-and-delivery-options.md) | Hard | `已刷` | 61.1% | 80 | Secondary |
| 1363 | [形成三的最大倍数](../problems/algorithms/1000-1499/1363_largest-multiple-of-three.md) | Hard | `已刷` | 37.6% | 102 | Primary |
| 1372 | [二叉树中的最长交错路径](../problems/algorithms/1000-1499/1372_longest-zigzag-path-in-a-binary-tree.md) | Medium | `已刷` | 61.2% | 234 | Secondary |
| 1373 | [二叉搜索子树的最大键值和](../problems/algorithms/1000-1499/1373_maximum-sum-bst-in-binary-tree.md) | Hard | `已刷` | 50.2% | 238 | Secondary |
| 1387 | [将整数按权重排序](../problems/algorithms/1000-1499/1387_sort-integers-by-the-power-value.md) | Medium | `已刷` | 73.5% | 104 | Primary |
| 1388 | [3n 块披萨](../problems/algorithms/1000-1499/1388_pizza-with-3n-slices.md) | Hard | `已刷` | 64.5% | 254 | Primary |
| 1395 | [统计作战单位数](../problems/algorithms/1000-1499/1395_count-number-of-teams.md) | Medium | `已刷` | 70.2% | 172 | Secondary |
| 1402 | [做菜顺序](../problems/algorithms/1000-1499/1402_reducing-dishes.md) | Hard | `已刷` | 79.2% | 224 | Primary |
| 1406 | [石子游戏 III](../problems/algorithms/1000-1499/1406_stone-game-iii.md) | Hard | `已刷` | 65.4% | 159 | Secondary |
| 1411 | [给 N x 3 网格图涂色的方案数](../problems/algorithms/1000-1499/1411_number-of-ways-to-paint-n-3-grid.md) | Hard | `已刷` | 69.0% | 160 | Primary |
| 1416 | [恢复数组](../problems/algorithms/1000-1499/1416_restore-the-array.md) | Hard | `已刷` | 43.4% | 99 | Primary |
| 1420 | [生成数组](../problems/algorithms/1000-1499/1420_build-array-where-you-can-find-the-maximum-exactly-k-comparisons.md) | Hard | `已刷` | 63.9% | 101 | Secondary |
| 1425 | [带限制的子序列和](../problems/algorithms/1000-1499/1425_constrained-subsequence-sum.md) | Hard | `已刷` | 50.3% | 153 | Secondary |
| 1434 | [每个人戴不同帽子的方案数](../problems/algorithms/1000-1499/1434_number-of-ways-to-wear-different-hats-to-each-other.md) | Hard | `已刷` | 55.6% | 131 | Primary |
| 1444 | [切披萨的方案数](../problems/algorithms/1000-1499/1444_number-of-ways-of-cutting-a-pizza.md) | Hard | `已刷` | 61.6% | 240 | Secondary |
| 1449 | [数位成本和为目标值的最大数字](../problems/algorithms/1000-1499/1449_form-largest-integer-with-digits-that-add-up-to-target.md) | Hard | `已刷` | 63.1% | 218 | Primary |
| 1463 | [摘樱桃 II](../problems/algorithms/1000-1499/1463_cherry-pickup-ii.md) | Hard | `已刷` | 71.9% | 150 | Secondary |
| 1467 | [两个盒子中球的颜色数相同的概率](../problems/algorithms/1000-1499/1467_probability-of-a-two-boxes-having-the-same-number-of-distinct-balls.md) | Hard | `已刷` | 62.2% | 66 | Secondary |
| 1473 | [粉刷房子 III](../problems/algorithms/1000-1499/1473_paint-house-iii.md) | Hard | `已刷` | 65.8% | 232 | Primary |
| 1477 | [找两个和为目标值且不重叠的子数组](../problems/algorithms/1000-1499/1477_find-two-non-overlapping-sub-arrays-each-with-target-sum.md) | Medium | `已刷` | 41.2% | 203 | Secondary |
| 1478 | [安排邮筒](../problems/algorithms/1000-1499/1478_allocate-mailboxes.md) | Hard | `已刷` | 64.8% | 143 | Primary |
| 1483 | [树节点的第 K 个祖先](../problems/algorithms/1000-1499/1483_kth-ancestor-of-a-tree-node.md) | Hard | `已刷` | 50.1% | 296 | Secondary |
| 1493 | [删掉一个元素以后全为 1 的最长子数组](../problems/algorithms/1000-1499/1493_longest-subarray-of-1s-after-deleting-one-element.md) | Medium | `已刷` | 68.7% | 252 | Secondary |
| 1494 | [并行课程 II](../problems/algorithms/1000-1499/1494_parallel-courses-ii.md) | Hard | `已刷` | 51.7% | 234 | Primary |
| 1504 | [统计全 1 子矩形](../problems/algorithms/1500-1999/1504_count-submatrices-with-all-ones.md) | Medium | `已刷` | 69.8% | 281 | Secondary |
| 1510 | [石子游戏 IV](../problems/algorithms/1500-1999/1510_stone-game-iv.md) | Hard | `已刷` | 67.2% | 94 | Secondary |
| 1524 | [和为奇数的子数组数目](../problems/algorithms/1500-1999/1524_number-of-sub-arrays-with-odd-sum.md) | Medium | `已刷` | 56.7% | 140 | Secondary |
| 1525 | [字符串的好分割数目](../problems/algorithms/1500-1999/1525_number-of-good-ways-to-split-a-string.md) | Medium | `已刷` | 68.2% | 64 | Primary |
| 1526 | [形成目标数组的子数组最少增加次数](../problems/algorithms/1500-1999/1526_minimum-number-of-increments-on-subarrays-to-form-a-target-array.md) | Hard | `已刷` | 73.8% | 132 | Secondary |
| 1531 | [压缩字符串 II](../problems/algorithms/1500-1999/1531_string-compression-ii.md) | Hard | `已刷` | 43.3% | 128 | Primary |
| 1537 | [最大得分](../problems/algorithms/1500-1999/1537_get-the-maximum-score.md) | Hard | `已刷` | 44.2% | 113 | Primary |
| 1547 | [切棍子的最小成本](../problems/algorithms/1500-1999/1547_minimum-cost-to-cut-a-stick.md) | Hard | `已刷` | 66.5% | 198 | Primary |
| 1553 | [吃掉 N 个橘子的最少天数](../problems/algorithms/1500-1999/1553_minimum-number-of-days-to-eat-n-oranges.md) | Hard | `已刷` | 40.7% | 208 | Primary |
| 1563 | [石子游戏 V](../problems/algorithms/1500-1999/1563_stone-game-v.md) | Hard | `已刷` | 47.6% | 83 | Secondary |
| 1567 | [乘积为正数的最长子数组长度](../problems/algorithms/1500-1999/1567_maximum-length-of-subarray-with-positive-product.md) | Medium | `已刷` | 45.3% | 270 | Secondary |
| 1569 | [将子数组重新排列得到同一个二叉搜索树的方案数](../problems/algorithms/1500-1999/1569_number-of-ways-to-reorder-array-to-get-same-bst.md) | Hard | `已刷` | 61.3% | 93 | Secondary |
| 1573 | [分割字符串的方案数](../problems/algorithms/1500-1999/1573_number-of-ways-to-split-a-string.md) | Medium | `已刷` | 34.4% | 26 | Secondary |
| 1575 | [统计所有可行路径](../problems/algorithms/1500-1999/1575_count-all-possible-routes.md) | Hard | `已刷` | 57.3% | 132 | Primary |
| 1578 | [使绳子变成彩色的最短时间](../problems/algorithms/1500-1999/1578_minimum-time-to-make-rope-colorful.md) | Medium | `已刷` | 65.1% | 141 | Primary |
| 1594 | [矩阵的最大非负积](../problems/algorithms/1500-1999/1594_maximum-non-negative-product-in-a-matrix.md) | Medium | `已刷` | 45.6% | 119 | Secondary |
| 1595 | [连通两组点的最小成本](../problems/algorithms/1500-1999/1595_minimum-cost-to-connect-two-groups-of-points.md) | Hard | `已刷` | 65.5% | 161 | Primary |
| 1611 | [使整数变为 0 的最少操作次数](../problems/algorithms/1500-1999/1611_minimum-one-bit-operations-to-make-integers-zero.md) | Hard | `已刷` | 72.1% | 101 | Secondary |
| 1617 | [统计子树中城市之间最大距离](../problems/algorithms/1500-1999/1617_count-subtrees-with-max-distance-between-cities.md) | Hard | `已刷` | 77.6% | 187 | Secondary |
| 1638 | [统计只差一个字符的子串数目](../problems/algorithms/1500-1999/1638_count-substrings-that-differ-by-one-character.md) | Medium | `已刷` | 77.8% | 169 | Primary |
| 1639 | [通过给定词典构造目标字符串的方案数](../problems/algorithms/1500-1999/1639_number-of-ways-to-form-a-target-string-given-a-dictionary.md) | Hard | `已刷` | 53.3% | 67 | Primary |
| 1641 | [统计字典序元音字符串的数目](../problems/algorithms/1500-1999/1641_count-sorted-vowel-strings.md) | Medium | `已刷` | 82.7% | 188 | Secondary |
| 1643 | [第 K 条最小指令](../problems/algorithms/1500-1999/1643_kth-smallest-instructions.md) | Hard | `已刷` | 52.0% | 65 | Secondary |
| 1653 | [使字符串平衡的最少删除次数](../problems/algorithms/1500-1999/1653_minimum-deletions-to-make-string-balanced.md) | Medium | `已刷` | 62.7% | 236 | Primary |
| 1655 | [分配重复整数](../problems/algorithms/1500-1999/1655_distribute-repeating-integers.md) | Hard | `已刷` | 44.3% | 72 | Primary |
| 1659 | [最大化网格幸福感](../problems/algorithms/1500-1999/1659_maximize-grid-happiness.md) | Hard | `已刷` | 63.9% | 116 | Primary |
| 1671 | [得到山形数组的最少删除次数](../problems/algorithms/1500-1999/1671_minimum-number-of-removals-to-make-mountain-array.md) | Hard | `已刷` | 50.4% | 162 | Primary |
| 1681 | [最小不兼容性](../problems/algorithms/1500-1999/1681_minimum-incompatibility.md) | Hard | `已刷` | 58.5% | 146 | Primary |
| 1687 | [从仓库到码头运输箱子](../problems/algorithms/1500-1999/1687_delivering-boxes-from-storage-to-ports.md) | Hard | `已刷` | 57.1% | 165 | Secondary |
| 1690 | [石子游戏 VII](../problems/algorithms/1500-1999/1690_stone-game-vii.md) | Medium | `已刷` | 65.7% | 153 | Secondary |
| 1691 | [堆叠长方体的最大高度](../problems/algorithms/1500-1999/1691_maximum-height-by-stacking-cuboids.md) | Hard | `已刷` | 65.8% | 170 | Primary |
| 1696 | [跳跃游戏 VI](../problems/algorithms/1500-1999/1696_jump-game-vi.md) | Medium | `已刷` | 44.8% | 262 | Secondary |
| 1712 | [将数组分成三个子数组的方案数](../problems/algorithms/1500-1999/1712_ways-to-split-array-into-three-subarrays.md) | Medium | `已刷` | 31.4% | 147 | Secondary |
| 1723 | [完成所有工作的最短时间](../problems/algorithms/1500-1999/1723_find-minimum-time-to-finish-all-jobs.md) | Hard | `已刷` | 51.6% | 357 | Primary |
| 1735 | [生成乘积数组的方案数](../problems/algorithms/1500-1999/1735_count-ways-to-make-array-with-product.md) | Hard | `已刷` | 57.2% | 57 | Secondary |
| 1745 | [分割回文串 IV](../problems/algorithms/1500-1999/1745_palindrome-partitioning-iv.md) | Hard | `已刷` | 59.8% | 92 | Primary |
| 1749 | [任意子数组和的绝对值的最大值](../problems/algorithms/1500-1999/1749_maximum-absolute-sum-of-any-subarray.md) | Medium | `已刷` | 63.5% | 230 | Primary |
| 1751 | [最多可以参加的会议数目 II](../problems/algorithms/1500-1999/1751_maximum-number-of-events-that-can-be-attended-ii.md) | Hard | `已刷` | 62.7% | 142 | Secondary |
| 1755 | [最接近目标值的子序列和](../problems/algorithms/1500-1999/1755_closest-subsequence-sum.md) | Hard | `已刷` | 49.5% | 119 | Secondary |
| 1770 | [执行乘法运算的最大分数](../problems/algorithms/1500-1999/1770_maximum-score-from-performing-multiplication-operations.md) | Hard | `已刷` | 46.3% | 131 | Primary |
| 1771 | [由子序列构造的最长回文串的长度](../problems/algorithms/1500-1999/1771_maximize-palindrome-length-from-subsequences.md) | Hard | `已刷` | 44.8% | 84 | Primary |
| 1774 | [最接近目标价格的甜点成本](../problems/algorithms/1500-1999/1774_closest-dessert-cost.md) | Medium | `已刷` | 56.4% | 205 | Primary |
| 1786 | [从第一个节点出发到最后一个节点的受限路径数](../problems/algorithms/1500-1999/1786_number-of-restricted-paths-from-first-to-last-node.md) | Medium | `已刷` | 39.6% | 123 | Secondary |
| 1787 | [使所有区间的异或结果为零](../problems/algorithms/1500-1999/1787_make-the-xor-of-all-segments-equal-to-zero.md) | Hard | `已刷` | 63.6% | 147 | Secondary |
| 1799 | [N 次操作后的最大分数和](../problems/algorithms/1500-1999/1799_maximize-score-after-n-operations.md) | Hard | `已刷` | 66.5% | 125 | Secondary |
| 1815 | [得到新鲜甜甜圈的最多组数](../problems/algorithms/1500-1999/1815_maximum-number-of-groups-getting-fresh-donuts.md) | Hard | `已刷` | 52.7% | 119 | Primary |
| 1824 | [最少侧跳次数](../problems/algorithms/1500-1999/1824_minimum-sideway-jumps.md) | Medium | `已刷` | 68.0% | 150 | Primary |
| 1857 | [有向图中最大颜色值](../problems/algorithms/1500-1999/1857_largest-color-value-in-a-directed-graph.md) | Hard | `已刷` | 59.1% | 112 | Secondary |
| 1866 | [恰有 K 根木棍可以看到的排列数目](../problems/algorithms/1500-1999/1866_number-of-ways-to-rearrange-sticks-with-k-sticks-visible.md) | Hard | `已刷` | 65.3% | 87 | Secondary |
| 1869 | [哪种连续子字符串更长](../problems/algorithms/1500-1999/1869_longer-contiguous-segments-of-ones-than-zeros.md) | Easy | `已刷` | 68.5% | 46 | Secondary |
| 1871 | [跳跃游戏 VII](../problems/algorithms/1500-1999/1871_jump-game-vii.md) | Medium | `已刷` | 35.0% | 144 | Secondary |
| 1879 | [两个数组最小的异或值之和](../problems/algorithms/1500-1999/1879_minimum-xor-sum-of-two-arrays.md) | Hard | `已刷` | 58.9% | 63 | Primary |
| 1883 | [准时抵达会议现场的最小跳过休息次数](../problems/algorithms/1500-1999/1883_minimum-skips-to-arrive-at-meeting-on-time.md) | Hard | `已刷` | 57.3% | 86 | Secondary |
| 1884 | [鸡蛋掉落-两枚鸡蛋](../problems/algorithms/1500-1999/1884_egg-drop-with-2-eggs-and-n-floors.md) | Medium | `未刷` | 78.1% | 153 | Primary |
| 1888 | [使二进制字符串字符交替的最少反转次数](../problems/algorithms/1500-1999/1888_minimum-number-of-flips-to-make-the-binary-string-alternating.md) | Medium | `已刷` | 49.8% | 179 | Secondary |
| 1896 | [反转表达式值的最少操作次数](../problems/algorithms/1500-1999/1896_minimum-cost-to-change-the-final-value-of-expression.md) | Hard | `已刷` | 51.6% | 35 | Primary |
| 1900 | [最佳运动员的比拼回合](../problems/algorithms/1500-1999/1900_the-earliest-and-latest-rounds-where-players-compete.md) | Hard | `已刷` | 61.1% | 55 | Primary |
| 1911 | [最大交替子序列和](../problems/algorithms/1500-1999/1911_maximum-alternating-subsequence-sum.md) | Medium | `已刷` | 68.7% | 220 | Primary |
| 1916 | [统计为蚁群构筑房间的不同顺序](../problems/algorithms/1500-1999/1916_count-ways-to-build-rooms-in-an-ant-colony.md) | Hard | `已刷` | 60.8% | 52 | Secondary |
| 1928 | [规定时间内到达终点的最小花费](../problems/algorithms/1500-1999/1928_minimum-cost-to-reach-destination-in-time.md) | Hard | `已刷` | 54.8% | 100 | Secondary |
| 1931 | [用三种不同颜色为网格涂色](../problems/algorithms/1500-1999/1931_painting-a-grid-with-three-different-colors.md) | Hard | `已刷` | 74.6% | 86 | Primary |
| 1937 | [扣分后的最大得分](../problems/algorithms/1500-1999/1937_maximum-number-of-points-with-cost.md) | Medium | `已刷` | 35.2% | 171 | Secondary |
| 1947 | [最大兼容性评分和](../problems/algorithms/1500-1999/1947_maximum-compatibility-score-sum.md) | Medium | `已刷` | 64.3% | 60 | Primary |
| 1955 | [统计特殊子序列的数目](../problems/algorithms/1500-1999/1955_count-number-of-special-subsequences.md) | Hard | `已刷` | 53.9% | 48 | Primary |
| 1959 | [K 次调整数组大小浪费的最小总空间](../problems/algorithms/1500-1999/1959_minimum-total-space-wasted-with-k-resizing-operations.md) | Medium | `已刷` | 52.5% | 53 | Secondary |
| 1976 | [到达目的地的方案数](../problems/algorithms/1500-1999/1976_number-of-ways-to-arrive-at-destination.md) | Medium | `已刷` | 45.6% | 166 | Secondary |
| 1977 | [划分数字的方案数](../problems/algorithms/1500-1999/1977_number-of-ways-to-separate-numbers.md) | Hard | `已刷` | 25.0% | 51 | Primary |
| 1981 | [最小化目标值与所选元素的差](../problems/algorithms/1500-1999/1981_minimize-the-difference-between-target-and-chosen-elements.md) | Medium | `已刷` | 39.3% | 97 | Primary |
| 1986 | [完成任务的最少工作时间段](../problems/algorithms/1500-1999/1986_minimum-number-of-work-sessions-to-finish-the-tasks.md) | Medium | `已刷` | 38.4% | 112 | Primary |
| 1987 | [不同的好子序列数目](../problems/algorithms/1500-1999/1987_number-of-unique-good-subsequences.md) | Hard | `已刷` | 53.9% | 67 | Primary |
| 1994 | [好子集的数目](../problems/algorithms/1500-1999/1994_the-number-of-good-subsets.md) | Hard | `已刷` | 55.1% | 161 | Primary |
| 1997 | [访问完所有房间的第一天](../problems/algorithms/1500-1999/1997_first-day-where-you-have-been-in-all-the-rooms.md) | Medium | `已刷` | 44.5% | 152 | Primary |
| 2002 | [两个回文子序列长度的最大乘积](../problems/algorithms/2000-2499/2002_maximum-product-of-the-length-of-two-palindromic-subsequences.md) | Medium | `已刷` | 64.1% | 73 | Secondary |
| 2003 | [每棵子树内缺失的最小基因值](../problems/algorithms/2000-2499/2003_smallest-missing-genetic-value-in-each-subtree.md) | Hard | `已刷` | 59.3% | 175 | Secondary |
| 2008 | [出租车的最大盈利](../problems/algorithms/2000-2499/2008_maximum-earnings-from-taxi.md) | Medium | `已刷` | 56.7% | 187 | Secondary |
| 2019 | [解出数学表达式的学生分数](../problems/algorithms/2000-2499/2019_the-score-of-students-solving-math-expression.md) | Hard | `已刷` | 40.4% | 21 | Primary |
| 2035 | [将数组分成两个数组并最小化数组和的差](../problems/algorithms/2000-2499/2035_partition-array-into-two-arrays-to-minimize-sum-difference.md) | Hard | `已刷` | 39.9% | 92 | Primary |
| 2050 | [并行课程 III](../problems/algorithms/2000-2499/2050_parallel-courses-iii.md) | Hard | `已刷` | 65.4% | 140 | Secondary |
| 2054 | [两个最好的不重叠活动](../problems/algorithms/2000-2499/2054_two-best-non-overlapping-events.md) | Medium | `已刷` | 52.6% | 98 | Secondary |
| 2060 | [同源字符串检测](../problems/algorithms/2000-2499/2060_check-if-an-original-string-exists-given-two-encoded-strings.md) | Hard | `已刷` | 42.5% | 42 | Primary |
| 2063 | [所有子字符串中的元音](../problems/algorithms/2000-2499/2063_vowels-of-all-substrings.md) | Medium | `已刷` | 55.3% | 42 | Secondary |
| 2086 | [喂食仓鼠的最小食物桶数](../problems/algorithms/2000-2499/2086_minimum-number-of-food-buckets-to-feed-the-hamsters.md) | Medium | `已刷` | 55.0% | 63 | Primary |
| 2088 | [统计农场中肥沃金字塔的数目](../problems/algorithms/2000-2499/2088_count-fertile-pyramids-in-a-land.md) | Hard | `已刷` | 66.6% | 45 | Secondary |
| 2100 | [适合野炊的日子](../problems/algorithms/2000-2499/2100_find-good-days-to-rob-the-bank.md) | Medium | `已刷` | 49.1% | 168 | Secondary |
| 2110 | [股票平滑下跌阶段的数目](../problems/algorithms/2000-2499/2110_number-of-smooth-descent-periods-of-a-stock.md) | Medium | `已刷` | 61.5% | 64 | Secondary |
| 2127 | [参加会议的最多员工数](../problems/algorithms/2000-2499/2127_maximum-employees-to-be-invited-to-a-meeting.md) | Hard | `已刷` | 54.2% | 259 | Secondary |
| 2140 | [解决智力问题](../problems/algorithms/2000-2499/2140_solving-questions-with-brainpower.md) | Medium | `已刷` | 52.4% | 240 | Primary |
| 2147 | [分隔长廊的方案数](../problems/algorithms/2000-2499/2147_number-of-ways-to-divide-a-long-corridor.md) | Hard | `已刷` | 52.1% | 53 | Primary |
| 2163 | [删除元素后和的最小差值](../problems/algorithms/2000-2499/2163_minimum-difference-in-sums-after-removal-of-elements.md) | Hard | `已刷` | 60.6% | 81 | Primary |
| 2167 | [移除所有载有违禁货物车厢所需的最少时间](../problems/algorithms/2000-2499/2167_minimum-time-to-remove-all-cars-containing-illegal-goods.md) | Hard | `已刷` | 51.5% | 67 | Primary |
| 2172 | [数组的最大与和](../problems/algorithms/2000-2499/2172_maximum-and-sum-of-array.md) | Hard | `已刷` | 55.2% | 74 | Secondary |
| 2188 | [完成比赛的最少时间](../problems/algorithms/2000-2499/2188_minimum-time-to-finish-the-race.md) | Hard | `已刷` | 45.7% | 87 | Primary |
| 2209 | [用地毯覆盖后的最少白色砖块](../problems/algorithms/2000-2499/2209_minimum-white-tiles-after-covering-with-carpets.md) | Hard | `已刷` | 55.7% | 93 | Secondary |
| 2218 | [从栈中取出 K 个硬币的最大面值和](../problems/algorithms/2000-2499/2218_maximum-value-of-k-coins-from-piles.md) | Hard | `已刷` | 67.0% | 163 | Primary |
| 2222 | [选择建筑的方案数](../problems/algorithms/2000-2499/2222_number-of-ways-to-select-buildings.md) | Medium | `已刷` | 53.4% | 75 | Secondary |
| 2262 | [字符串的总引力](../problems/algorithms/2000-2499/2262_total-appeal-of-a-string.md) | Hard | `已刷` | 62.1% | 100 | Primary |
| 2266 | [统计打字方案数](../problems/algorithms/2000-2499/2266_count-number-of-texts.md) | Medium | `已刷` | 52.5% | 167 | Primary |
| 2270 | [分割数组的方案数](../problems/algorithms/2000-2499/2270_number-of-ways-to-split-array.md) | Medium | `已刷` | 53.0% | 39 | Secondary |
| 2272 | [最大波动的子字符串](../problems/algorithms/2000-2499/2272_substring-with-largest-variance.md) | Hard | `已刷` | 50.9% | 121 | Primary |
| 2289 | [使数组按非递减顺序排列](../problems/algorithms/2000-2499/2289_steps-to-make-array-non-decreasing.md) | Medium | `已刷` | 27.0% | 172 | Secondary |
| 2304 | [网格中的最小路径代价](../problems/algorithms/2000-2499/2304_minimum-path-cost-in-a-grid.md) | Medium | `已刷` | 73.9% | 114 | Secondary |
| 2305 | [公平分发饼干](../problems/algorithms/2000-2499/2305_fair-distribution-of-cookies.md) | Medium | `已刷` | 74.3% | 121 | Primary |
| 2310 | [个位数字为 K 的整数之和](../problems/algorithms/2000-2499/2310_sum-of-numbers-with-units-digit-k.md) | Medium | `已刷` | 29.8% | 41 | Primary |
| 2311 | [小于等于 K 的最长二进制子序列](../problems/algorithms/2000-2499/2311_longest-binary-subsequence-less-than-or-equal-to-k.md) | Medium | `已刷` | 47.1% | 67 | Primary |
| 2312 | [卖木头块](../problems/algorithms/2000-2499/2312_selling-pieces-of-wood.md) | Hard | `已刷` | 65.4% | 130 | Primary |
| 2318 | [不同骰子序列的数目](../problems/algorithms/2000-2499/2318_number-of-distinct-roll-sequences.md) | Hard | `已刷` | 59.0% | 28 | Primary |
| 2320 | [统计放置房子的方式数](../problems/algorithms/2000-2499/2320_count-number-of-ways-to-place-houses.md) | Medium | `已刷` | 48.0% | 100 | Primary |
| 2321 | [拼接数组的最大分数](../problems/algorithms/2000-2499/2321_maximum-score-of-spliced-array.md) | Hard | `已刷` | 63.5% | 98 | Primary |
| 2327 | [知道秘密的人数](../problems/algorithms/2000-2499/2327_number-of-people-aware-of-a-secret.md) | Medium | `已刷` | 50.6% | 150 | Primary |
| 2328 | [网格图中递增路径的数目](../problems/algorithms/2000-2499/2328_number-of-increasing-paths-in-a-grid.md) | Hard | `已刷` | 54.6% | 71 | Secondary |
| 2338 | [统计理想数组的数目](../problems/algorithms/2000-2499/2338_count-the-number-of-ideal-arrays.md) | Hard | `已刷` | 46.5% | 106 | Secondary |
| 2369 | [检查数组是否存在有效划分](../problems/algorithms/2000-2499/2369_check-if-there-is-a-valid-partition-for-the-array.md) | Medium | `已刷` | 49.9% | 125 | Primary |
| 2370 | [最长理想子序列](../problems/algorithms/2000-2499/2370_longest-ideal-subsequence.md) | Medium | `已刷` | 45.5% | 63 | Primary |
| 2376 | [统计特殊整数](../problems/algorithms/2000-2499/2376_count-special-integers.md) | Hard | `已刷` | 60.1% | 161 | Primary |
| 2380 | [二进制字符串重新安排顺序需要的时间](../problems/algorithms/2000-2499/2380_time-needed-to-rearrange-a-binary-string.md) | Medium | `已刷` | 57.3% | 31 | Secondary |
| 2400 | [恰好移动 k 步到达某一位置的方法数目](../problems/algorithms/2000-2499/2400_number-of-ways-to-reach-a-position-after-exactly-k-steps.md) | Medium | `已刷` | 36.2% | 75 | Secondary |
| 2420 | [找到所有好下标](../problems/algorithms/2000-2499/2420_find-all-good-indices.md) | Medium | `已刷` | 34.9% | 53 | Secondary |
| 2435 | [矩阵中和能被 K 整除的路径](../problems/algorithms/2000-2499/2435_paths-in-matrix-whose-sum-is-divisible-by-k.md) | Hard | `已刷` | 60.4% | 104 | Secondary |
| 2439 | [最小化数组中的最大值](../problems/algorithms/2000-2499/2439_minimize-maximum-of-array.md) | Medium | `已刷` | 47.1% | 124 | Secondary |
| 2463 | [最小移动总距离](../problems/algorithms/2000-2499/2463_minimum-total-distance-traveled.md) | Hard | `已刷` | 59.5% | 96 | Primary |
| 2466 | [统计构造好字符串的方案数](../problems/algorithms/2000-2499/2466_count-ways-to-build-good-strings.md) | Medium | `已刷` | 49.5% | 176 | Primary |
| 2472 | [不重叠回文子字符串的最大数目](../problems/algorithms/2000-2499/2472_maximum-number-of-non-overlapping-palindrome-substrings.md) | Hard | `已刷` | 54.7% | 68 | Primary |
| 2478 | [完美分割的方案数](../problems/algorithms/2000-2499/2478_number-of-beautiful-partitions.md) | Hard | `已刷` | 41.7% | 41 | Primary |
| 2481 | [分割圆的最少切割次数](../problems/algorithms/2000-2499/2481_minimum-cuts-to-divide-a-circle.md) | Easy | `已刷` | 59.4% | 61 | Secondary |
| 2484 | [统计回文子序列数目](../problems/algorithms/2000-2499/2484_count-palindromic-subsequences.md) | Hard | `已刷` | 49.4% | 50 | Primary |
| 2501 | [数组中最长的方波](../problems/algorithms/2500-2999/2501_longest-square-streak-in-an-array.md) | Medium | `已刷` | 44.9% | 28 | Primary |
| 2518 | [好分区的数目](../problems/algorithms/2500-2999/2518_number-of-great-partitions.md) | Hard | `已刷` | 42.4% | 51 | Primary |
| 2522 | [将字符串分割成值不超过 K 的子字符串](../problems/algorithms/2500-2999/2522_partition-string-into-substrings-with-values-at-most-k.md) | Medium | `已刷` | 51.6% | 19 | Primary |
| 2538 | [最大价值和与最小价值和的差值](../problems/algorithms/2500-2999/2538_difference-between-maximum-and-minimum-price-sum.md) | Hard | `已刷` | 49.1% | 60 | Secondary |
| 2547 | [拆分数组的最小代价](../problems/algorithms/2500-2999/2547_minimum-cost-to-split-an-array.md) | Hard | `已刷` | 63.1% | 51 | Primary |
| 2552 | [统计上升四元组](../problems/algorithms/2500-2999/2552_count-increasing-quadruplets.md) | Hard | `已刷` | 50.4% | 91 | Secondary |
| 2556 | [二进制矩阵中翻转最多一次使路径不连通](../problems/algorithms/2500-2999/2556_disconnect-path-in-a-binary-matrix-by-at-most-one-flip.md) | Medium | `已刷` | 32.9% | 41 | Secondary |
| 2560 | [打家劫舍 IV](../problems/algorithms/2500-2999/2560_house-robber-iv.md) | Medium | `已刷` | 62.2% | 264 | Primary |
| 2571 | [将整数减少到零需要的最少操作数](../problems/algorithms/2500-2999/2571_minimum-operations-to-reduce-an-integer-to-0.md) | Medium | `已刷` | 59.5% | 62 | Secondary |
| 2572 | [无平方子集计数](../problems/algorithms/2500-2999/2572_count-the-number-of-square-free-subsets.md) | Medium | `已刷` | 33.6% | 49 | Primary |
| 2573 | [找出对应 LCP 矩阵的字符串](../problems/algorithms/2500-2999/2573_find-the-string-with-lcp.md) | Hard | `已刷` | 49.1% | 46 | Secondary |
| 2581 | [统计可能的树根数目](../problems/algorithms/2500-2999/2581_count-number-of-possible-root-nodes.md) | Hard | `未刷` | 63.7% | 96 | Secondary |
| 2585 | [获得分数的方法数](../problems/algorithms/2500-2999/2585_number-of-ways-to-earn-points.md) | Hard | `未刷` | 68.9% | 69 | Primary |
| 2597 | [美丽子集的数目](../problems/algorithms/2500-2999/2597_the-number-of-beautiful-subsets.md) | Medium | `未刷` | 50.5% | 97 | Secondary |
| 2606 | [找到最大开销的子字符串](../problems/algorithms/2500-2999/2606_find-the-substring-with-maximum-cost.md) | Medium | `已刷` | 64.5% | 58 | Primary |
| 2616 | [最小化数对的最大差值](../problems/algorithms/2500-2999/2616_minimize-the-maximum-difference-of-pairs.md) | Medium | `已刷` | 52.5% | 98 | Secondary |
| 2645 | [构造有效字符串的最少插入数](../problems/algorithms/2500-2999/2645_minimum-additions-to-make-valid-string.md) | Medium | `已刷` | 67.2% | 91 | Primary |
| 2646 | [最小化旅行的价格总和](../problems/algorithms/2500-2999/2646_minimize-the-total-price-of-the-trips.md) | Hard | `已刷` | 69.8% | 134 | Secondary |
| 2673 | [使二叉树所有路径值相等的最小代价](../problems/algorithms/2500-2999/2673_make-costs-of-paths-equal-in-a-binary-tree.md) | Medium | `已刷` | 71.1% | 96 | Secondary |
| 2681 | [英雄的力量](../problems/algorithms/2500-2999/2681_power-of-heroes.md) | Hard | `已刷` | 42.1% | 162 | Secondary |
| 2684 | [矩阵中移动的最大次数](../problems/algorithms/2500-2999/2684_maximum-number-of-moves-in-a-grid.md) | Medium | `已刷` | 50.4% | 97 | Secondary |
| 2707 | [字符串中的额外字符](../problems/algorithms/2500-2999/2707_extra-characters-in-a-string.md) | Medium | `已刷` | 65.6% | 130 | Primary |
| 2708 | [一个小组的最大实力值](../problems/algorithms/2500-2999/2708_maximum-strength-of-a-group.md) | Medium | `已刷` | 33.6% | 82 | Secondary |
| 2712 | [使所有字符相等的最小成本](../problems/algorithms/2500-2999/2712_minimum-cost-to-make-all-characters-equal.md) | Medium | `已刷` | 68.7% | 106 | Primary |
| 2713 | [矩阵中严格递增的单元格数](../problems/algorithms/2500-2999/2713_maximum-strictly-increasing-cells-in-a-matrix.md) | Hard | `已刷` | 52.1% | 88 | Secondary |
| 2719 | [统计整数数目](../problems/algorithms/2500-2999/2719_count-of-integers.md) | Hard | `已刷` | 54.5% | 124 | Primary |
| 2741 | [特别的排列](../problems/algorithms/2500-2999/2741_special-permutations.md) | Medium | `已刷` | 52.4% | 102 | Primary |
| 2742 | [给墙壁刷油漆](../problems/algorithms/2500-2999/2742_painting-the-walls.md) | Hard | `已刷` | 51.6% | 108 | Primary |
| 2745 | [构造最长的新字符串](../problems/algorithms/2500-2999/2745_construct-the-longest-new-string.md) | Medium | `已刷` | 60.8% | 39 | Primary |
| 2746 | [字符串连接删减字母](../problems/algorithms/2500-2999/2746_decremental-string-concatenation.md) | Medium | `已刷` | 42.4% | 20 | Primary |
| 2750 | [将数组划分成若干好子数组的方式](../problems/algorithms/2500-2999/2750_ways-to-split-array-into-good-subarrays.md) | Medium | `已刷` | 42.4% | 18 | Primary |
| 2767 | [将字符串分割为最少的美丽子字符串](../problems/algorithms/2500-2999/2767_partition-string-into-minimum-beautiful-substrings.md) | Medium | `已刷` | 63.0% | 26 | Primary |
| 2770 | [达到末尾下标所需的最大跳跃次数](../problems/algorithms/2500-2999/2770_maximum-number-of-jumps-to-reach-the-last-index.md) | Medium | `新题2023+` | 47.6% | 39 | Primary |
| 2786 | [访问数组中的位置使分数最大](../problems/algorithms/2500-2999/2786_visit-array-positions-to-maximize-score.md) | Medium | `新题2023+` | 51.0% | 81 | Primary |
| 2787 | [将一个数字表示成幂的和的方案数](../problems/algorithms/2500-2999/2787_ways-to-express-an-integer-as-sum-of-powers.md) | Medium | `新题2023+` | 54.4% | 83 | Primary |
| 2801 | [统计范围内的步进数字数目](../problems/algorithms/2500-2999/2801_count-stepping-numbers-in-range.md) | Hard | `新题2023+` | 46.2% | 29 | Primary |
| 2809 | [使数组和小于等于 x 的最少时间](../problems/algorithms/2500-2999/2809_minimum-time-to-make-array-sum-at-most-x.md) | Hard | `新题2023+` | 60.7% | 122 | Primary |
| 2811 | [判断是否能拆分数组](../problems/algorithms/2500-2999/2811_check-if-it-is-possible-to-split-array.md) | Medium | `已刷` | 34.5% | 41 | Primary |
| 2826 | [将三个组排序](../problems/algorithms/2500-2999/2826_sorting-three-groups.md) | Medium | `新题2023+` | 68.0% | 54 | Primary |
| 2827 | [范围中美丽整数的数目](../problems/algorithms/2500-2999/2827_number-of-beautiful-integers-in-the-range.md) | Hard | `新题2023+` | 38.4% | 33 | Primary |
| 2830 | [销售利润最大化](../problems/algorithms/2500-2999/2830_maximize-the-profit-as-the-salesman.md) | Medium | `新题2023+` | 46.2% | 61 | Primary |
| 2836 | [在传球游戏中最大化函数值](../problems/algorithms/2500-2999/2836_maximize-value-of-function-in-a-ball-passing-game.md) | Hard | `新题2023+` | 43.0% | 39 | Secondary |
| 2846 | [边权重均等查询](../problems/algorithms/2500-2999/2846_minimum-edge-weight-equilibrium-queries-in-a-tree.md) | Hard | `新题2023+` | 61.2% | 70 | Secondary |
| 2850 | [将石头分散到网格图的最少移动次数](../problems/algorithms/2500-2999/2850_minimum-moves-to-spread-stones-over-grid.md) | Medium | `新题2023+` | 60.0% | 85 | Primary |
| 2858 | [可以到达每一个节点的最少边反转次数](../problems/algorithms/2500-2999/2858_minimum-edge-reversals-so-every-node-is-reachable.md) | Hard | `新题2023+` | 68.1% | 23 | Secondary |
| 2867 | [统计树中的合法路径数目](../problems/algorithms/2500-2999/2867_count-valid-paths-in-a-tree.md) | Hard | `新题2023+` | 50.0% | 84 | Secondary |
| 2876 | [有向图访问计数](../problems/algorithms/2500-2999/2876_count-visited-nodes-in-a-directed-graph.md) | Hard | `新题2023+` | 47.9% | 30 | Secondary |
| 2896 | [执行操作使两个字符串相等](../problems/algorithms/2500-2999/2896_apply-operations-to-make-two-strings-equal.md) | Medium | `新题2023+` | 35.4% | 59 | Primary |
| 2900 | [最长相邻不相等子序列 I](../problems/algorithms/2500-2999/2900_longest-unequal-adjacent-groups-subsequence-i.md) | Easy | `新题2023+` | 69.8% | 34 | Primary |
| 2901 | [最长相邻不相等子序列 II](../problems/algorithms/2500-2999/2901_longest-unequal-adjacent-groups-subsequence-ii.md) | Medium | `新题2023+` | 55.6% | 53 | Primary |
| 2902 | [和带限制的子多重集合的数目](../problems/algorithms/2500-2999/2902_count-of-sub-multisets-with-bounded-sum.md) | Hard | `新题2023+` | 35.0% | 33 | Primary |
| 2911 | [得到 K 个半回文串的最少修改次数](../problems/algorithms/2500-2999/2911_minimum-changes-to-make-k-semi-palindromes.md) | Hard | `新题2023+` | 62.4% | 40 | Primary |
| 2915 | [和为目标值的最长子序列的长度](../problems/algorithms/2500-2999/2915_length-of-the-longest-subsequence-that-sums-to-target.md) | Medium | `新题2023+` | 54.1% | 91 | Primary |
| 2919 | [使数组变美的最小增量运算数](../problems/algorithms/2500-2999/2919_minimum-increment-operations-to-make-array-beautiful.md) | Medium | `新题2023+` | 44.8% | 58 | Primary |
| 2920 | [收集所有金币可获得的最大积分](../problems/algorithms/2500-2999/2920_maximum-points-after-collecting-coins-from-all-nodes.md) | Hard | `新题2023+` | 54.0% | 46 | Secondary |
| 2925 | [在树上执行操作以后得到的最大分数](../problems/algorithms/2500-2999/2925_maximum-score-after-applying-operations-on-a-tree.md) | Medium | `新题2023+` | 49.9% | 32 | Secondary |
| 2926 | [平衡子序列的最大和](../problems/algorithms/2500-2999/2926_maximum-balanced-subsequence-sum.md) | Hard | `新题2023+` | 41.8% | 24 | Secondary |
| 2930 | [重新排列后包含指定子字符串的字符串数目](../problems/algorithms/2500-2999/2930_number-of-strings-which-can-be-rearranged-to-contain-substring.md) | Medium | `新题2023+` | 64.3% | 22 | Secondary |
| 2944 | [购买水果需要的最少金币数](../problems/algorithms/2500-2999/2944_minimum-number-of-coins-for-fruits.md) | Medium | `新题2023+` | 70.8% | 80 | Secondary |
| 2945 | [找到最大非递减数组的长度](../problems/algorithms/2500-2999/2945_find-maximum-non-decreasing-array-length.md) | Hard | `新题2023+` | 27.6% | 25 | Secondary |
| 2957 | [消除相邻近似相等字符](../problems/algorithms/2500-2999/2957_remove-adjacent-almost-equal-characters.md) | Medium | `新题2023+` | 62.1% | 20 | Primary |
| 2963 | [统计好分割方案的数目](../problems/algorithms/2500-2999/2963_count-the-number-of-good-partitions.md) | Hard | `新题2023+` | 54.6% | 21 | Secondary |
| 2973 | [树中每个节点放置的金币数目](../problems/algorithms/2500-2999/2973_find-number-of-coins-to-place-in-tree-nodes.md) | Hard | `新题2023+` | 47.3% | 9 | Secondary |
| 2998 | [使 X 和 Y 相等的最少操作次数](../problems/algorithms/2500-2999/2998_minimum-number-of-operations-to-make-x-and-y-equal.md) | Medium | `新题2023+` | 51.4% | 16 | Primary |
| 2999 | [统计强大整数的数目](../problems/algorithms/2500-2999/2999_count-the-number-of-powerful-integers.md) | Hard | `新题2023+` | 45.3% | 79 | Primary |
| 3003 | [执行操作后的最大分割数量](../problems/algorithms/3000-3499/3003_maximize-the-number-of-partitions-after-operations.md) | Hard | `新题2023+` | 46.8% | 39 | Secondary |
| 3007 | [价值和小于等于 K 的最大数字](../problems/algorithms/3000-3499/3007_maximum-number-that-sum-of-the-prices-is-less-than-or-equal-to-k.md) | Medium | `新题2023+` | 50.6% | 65 | Secondary |
| 3040 | [相同分数的最大操作数目 II](../problems/algorithms/3000-3499/3040_maximum-number-of-operations-with-the-same-score-ii.md) | Medium | `新题2023+` | 45.5% | 64 | Primary |
| 3041 | [修改数组后最大化数组中的连续元素数目](../problems/algorithms/3000-3499/3041_maximize-consecutive-elements-in-an-array-after-modification.md) | Hard | `新题2023+` | 52.8% | 27 | Primary |
| 3068 | [最大节点价值之和](../problems/algorithms/3000-3499/3068_find-the-maximum-sum-of-node-values.md) | Hard | `新题2023+` | 65.9% | 62 | Secondary |
| 3077 | [K 个不相交子数组的最大能量值](../problems/algorithms/3000-3499/3077_maximum-strength-of-k-disjoint-subarrays.md) | Hard | `新题2023+` | 39.6% | 28 | Secondary |
| 3082 | [求出所有子序列的能量和](../problems/algorithms/3000-3499/3082_find-the-sum-of-the-power-of-all-subsequences.md) | Hard | `新题2023+` | 49.9% | 42 | Primary |
| 3098 | [求出所有子序列的能量和](../problems/algorithms/3000-3499/3098_find-the-sum-of-subsequence-powers.md) | Hard | `新题2023+` | 54.1% | 40 | Primary |
| 3122 | [使矩阵满足条件的最少操作次数](../problems/algorithms/3000-3499/3122_minimum-number-of-operations-to-satisfy-conditions.md) | Medium | `新题2023+` | 49.0% | 22 | Secondary |
| 3129 | [找出所有稳定的二进制数组 I](../problems/algorithms/3000-3499/3129_find-all-possible-stable-binary-arrays-i.md) | Medium | `新题2023+` | 53.2% | 83 | Secondary |
| 3130 | [找出所有稳定的二进制数组 II](../problems/algorithms/3000-3499/3130_find-all-possible-stable-binary-arrays-ii.md) | Hard | `新题2023+` | 65.8% | 48 | Secondary |
| 3144 | [分割字符频率相等的最少子字符串](../problems/algorithms/3000-3499/3144_minimum-substring-partition-of-equal-character-frequency.md) | Medium | `新题2023+` | 65.4% | 48 | Primary |
| 3147 | [从魔法师身上吸取的最大能量](../problems/algorithms/3000-3499/3147_taking-maximum-energy-from-the-mystic-dungeon.md) | Medium | `新题2023+` | 60.2% | 32 | Secondary |
| 3148 | [矩阵中的最大得分](../problems/algorithms/3000-3499/3148_maximum-difference-score-in-a-grid.md) | Medium | `新题2023+` | 62.5% | 68 | Secondary |
| 3149 | [找出分数最低的排列](../problems/algorithms/3000-3499/3149_find-the-minimum-cost-array-permutation.md) | Hard | `新题2023+` | 40.7% | 18 | Primary |
| 3154 | [到达第 K 级台阶的方案数](../problems/algorithms/3000-3499/3154_find-number-of-ways-to-reach-the-k-th-stair.md) | Hard | `新题2023+` | 51.2% | 46 | Secondary |
| 3165 | [不包含相邻元素的子序列的最大和](../problems/algorithms/3000-3499/3165_maximum-sum-of-subsequence-with-non-adjacent-elements.md) | Hard | `新题2023+` | 37.2% | 53 | Secondary |
| 3176 | [求出最长好子序列 I](../problems/algorithms/3000-3499/3176_find-the-maximum-length-of-a-good-subsequence-i.md) | Medium | `新题2023+` | 46.4% | 55 | Secondary |
| 3177 | [求出最长好子序列 II](../problems/algorithms/3000-3499/3177_find-the-maximum-length-of-a-good-subsequence-ii.md) | Hard | `新题2023+` | 52.5% | 41 | Secondary |
| 3180 | [执行操作可获得的最大总奖励 I](../problems/algorithms/3000-3499/3180_maximum-total-reward-using-operations-i.md) | Medium | `新题2023+` | 50.6% | 84 | Secondary |
| 3181 | [执行操作可获得的最大总奖励 II](../problems/algorithms/3000-3499/3181_maximum-total-reward-using-operations-ii.md) | Hard | `新题2023+` | 43.1% | 45 | Secondary |
| 3186 | [施咒的最大总伤害](../problems/algorithms/3000-3499/3186_maximum-total-damage-with-spell-casting.md) | Medium | `新题2023+` | 42.7% | 109 | Primary |
| 3192 | [使二进制数组全部等于 1 的最少操作次数 II](../problems/algorithms/3000-3499/3192_minimum-operations-to-make-binary-array-elements-equal-to-one-ii.md) | Medium | `新题2023+` | 76.2% | 31 | Primary |
| 3193 | [统计逆序对的数目](../problems/algorithms/3000-3499/3193_count-the-number-of-inversions.md) | Hard | `新题2023+` | 55.1% | 65 | Primary |
| 3196 | [最大化子数组的总成本](../problems/algorithms/3000-3499/3196_maximize-total-cost-of-alternating-subarrays.md) | Medium | `新题2023+` | 40.4% | 29 | Secondary |
| 3201 | [找出有效子序列的最大长度 I](../problems/algorithms/3000-3499/3201_find-the-maximum-length-of-valid-subsequence-i.md) | Medium | `新题2023+` | 54.1% | 37 | Primary |
| 3202 | [找出有效子序列的最大长度 II](../problems/algorithms/3000-3499/3202_find-the-maximum-length-of-valid-subsequence-ii.md) | Medium | `新题2023+` | 59.4% | 50 | Primary |
| 3218 | [切蛋糕的最小总开销 I](../problems/algorithms/3000-3499/3218_minimum-cost-for-cutting-cake-i.md) | Medium | `新题2023+` | 66.7% | 48 | Primary |
| 3225 | [网格图操作后的最大分数](../problems/algorithms/3000-3499/3225_maximum-score-from-grid-operations.md) | Hard | `新题2023+` | 44.9% | 43 | Secondary |
| 3229 | [使数组等于目标数组所需的最少操作次数](../problems/algorithms/3000-3499/3229_minimum-operations-to-make-array-equal-to-target.md) | Hard | `新题2023+` | 36.1% | 22 | Secondary |
| 3241 | [标记所有节点需要的时间](../problems/algorithms/3000-3499/3241_time-taken-to-mark-all-nodes.md) | Hard | `新题2023+` | 37.7% | 11 | Secondary |
| 3250 | [单调数组对的数目 I](../problems/algorithms/3000-3499/3250_find-the-count-of-monotonic-pairs-i.md) | Hard | `新题2023+` | 66.0% | 40 | Secondary |
| 3251 | [单调数组对的数目 II](../problems/algorithms/3000-3499/3251_find-the-count-of-monotonic-pairs-ii.md) | Hard | `新题2023+` | 60.0% | 33 | Secondary |
| 3256 | [放三个车的价值之和最大 I](../problems/algorithms/3000-3499/3256_maximum-value-sum-by-placing-three-rooks-i.md) | Hard | `新题2023+` | 27.2% | 3 | Secondary |
| 3257 | [放三个车的价值之和最大 II](../problems/algorithms/3000-3499/3257_maximum-value-sum-by-placing-three-rooks-ii.md) | Hard | `新题2023+` | 34.5% | 19 | Secondary |
| 3259 | [超级饮料的最大强化能量](../problems/algorithms/3000-3499/3259_maximum-energy-boost-from-two-drinks.md) | Medium | `新题2023+` | 64.3% | 55 | Primary |
| 3260 | [找出最大的 N 位 K 回文数](../problems/algorithms/3000-3499/3260_find-the-largest-palindrome-divisible-by-k.md) | Hard | `新题2023+` | 30.4% | 12 | Secondary |
| 3276 | [选择矩阵中单元格的最大得分](../problems/algorithms/3000-3499/3276_select-cells-in-grid-with-maximum-score.md) | Hard | `新题2023+` | 28.5% | 21 | Primary |
| 3277 | [查询子数组最大异或分数](../problems/algorithms/3000-3499/3277_maximum-xor-score-subarray-queries.md) | Hard | `新题2023+` | 49.1% | 17 | Primary |
| 3287 | [求出数组中最大序列值](../problems/algorithms/3000-3499/3287_find-the-maximum-sequence-value-of-array.md) | Hard | `新题2023+` | 66.6% | 52 | Secondary |
| 3290 | [最高乘法得分](../problems/algorithms/3000-3499/3290_maximum-multiplication-score.md) | Medium | `新题2023+` | 45.6% | 35 | Primary |
| 3302 | [字典序最小的合法序列](../problems/algorithms/3000-3499/3302_find-the-lexicographically-smallest-valid-sequence.md) | Medium | `新题2023+` | 48.5% | 30 | Primary |
| 3316 | [从原字符串里进行删除操作的最多次数](../problems/algorithms/3000-3499/3316_find-maximum-removals-from-source-string.md) | Medium | `新题2023+` | 61.2% | 25 | Primary |
| 3317 | [安排活动的方案数](../problems/algorithms/3000-3499/3317_find-the-number-of-possible-ways-for-an-event.md) | Hard | `新题2023+` | 54.6% | 13 | Secondary |
| 3320 | [统计能获胜的出招序列数](../problems/algorithms/3000-3499/3320_count-the-number-of-winning-sequences.md) | Hard | `新题2023+` | 47.3% | 9 | Primary |
| 3332 | [旅客可以得到的最多点数](../problems/algorithms/3000-3499/3332_maximum-points-tourist-can-earn.md) | Medium | `新题2023+` | 56.9% | 9 | Secondary |
| 3333 | [找到初始输入字符串 II](../problems/algorithms/3000-3499/3333_find-the-original-typed-string-ii.md) | Hard | `新题2023+` | 43.6% | 40 | Secondary |
| 3335 | [字符串转换后的长度 I](../problems/algorithms/3000-3499/3335_total-characters-in-string-after-transformations-i.md) | Medium | `新题2023+` | 47.5% | 53 | Primary |
| 3336 | [最大公约数相等的子序列数量](../problems/algorithms/3000-3499/3336_find-the-number-of-subsequences-with-equal-gcd.md) | Hard | `新题2023+` | 72.6% | 30 | Secondary |
| 3337 | [字符串转换后的长度 II](../problems/algorithms/3000-3499/3337_total-characters-in-string-after-transformations-ii.md) | Hard | `新题2023+` | 54.4% | 28 | Primary |
| 3343 | [统计平衡排列的数目](../problems/algorithms/3000-3499/3343_count-number-of-balanced-permutations.md) | Hard | `新题2023+` | 52.3% | 33 | Secondary |
| 3351 | [好子序列的元素之和](../problems/algorithms/3000-3499/3351_sum-of-good-subsequences.md) | Hard | `新题2023+` | 36.7% | 19 | Primary |
| 3352 | [统计小于 N 的 K 可约简整数](../problems/algorithms/3000-3499/3352_count-k-reducible-numbers-less-than-n.md) | Hard | `新题2023+` | 52.2% | 7 | Secondary |
| 3363 | [最多可收集的水果数目](../problems/algorithms/3000-3499/3363_find-the-maximum-number-of-fruits-collected.md) | Hard | `新题2023+` | 61.5% | 38 | Secondary |
| 3366 | [最小数组和](../problems/algorithms/3000-3499/3366_minimum-array-sum.md) | Medium | `新题2023+` | 35.0% | 19 | Primary |
| 3367 | [移除边之后的权重最大和](../problems/algorithms/3000-3499/3367_maximize-sum-of-weights-after-edge-removals.md) | Hard | `新题2023+` | 31.4% | 5 | Secondary |
| 3376 | [破解锁的最少时间 I](../problems/algorithms/3000-3499/3376_minimum-time-to-break-locks-i.md) | Medium | `新题2023+` | 53.2% | 22 | Primary |
| 3388 | [统计数组中的美丽分割](../problems/algorithms/3000-3499/3388_count-beautiful-splits-in-an-array.md) | Medium | `新题2023+` | 30.1% | 13 | Primary |
| 3389 | [使字符频率相等的最少操作次数](../problems/algorithms/3000-3499/3389_minimum-operations-to-make-character-frequencies-equal.md) | Hard | `新题2023+` | 37.4% | 14 | Primary |
| 3393 | [统计异或值为给定值的路径数目](../problems/algorithms/3000-3499/3393_count-paths-with-the-given-xor-value.md) | Medium | `新题2023+` | 58.0% | 34 | Secondary |
| 3409 | [最长相邻绝对差递减子序列](../problems/algorithms/3000-3499/3409_longest-subsequence-with-decreasing-adjacent-difference.md) | Medium | `新题2023+` | 39.1% | 14 | Primary |
| 3410 | [删除所有值为某个元素后的最大子数组和](../problems/algorithms/3000-3499/3410_maximize-subarray-sum-after-removing-all-occurrences-of-one-element.md) | Hard | `新题2023+` | 41.5% | 9 | Secondary |
| 3414 | [不重叠区间的最大得分](../problems/algorithms/3000-3499/3414_maximum-score-of-non-overlapping-intervals.md) | Hard | `新题2023+` | 59.4% | 17 | Secondary |
| 3418 | [机器人可以获得的最大金币数](../problems/algorithms/3000-3499/3418_maximum-amount-of-money-robot-can-earn.md) | Medium | `新题2023+` | 50.4% | 45 | Secondary |
| 3428 | [最多 K 个元素的子序列的最值之和](../problems/algorithms/3000-3499/3428_maximum-and-minimum-sums-of-at-most-size-k-subsequences.md) | Medium | `新题2023+` | 31.9% | 13 | Secondary |
| 3429 | [粉刷房子 IV](../problems/algorithms/3000-3499/3429_paint-house-iv.md) | Medium | `新题2023+` | 57.8% | 3 | Primary |
| 3434 | [子数组操作后的最大频率](../problems/algorithms/3000-3499/3434_maximum-frequency-after-subarray-operation.md) | Medium | `新题2023+` | 43.6% | 15 | Secondary |
| 3441 | [变成好标题的最少代价](../problems/algorithms/3000-3499/3441_minimum-cost-good-caption.md) | Hard | `新题2023+` | 40.0% | 9 | Primary |
| 3444 | [使数组包含目标值倍数的最少增量](../problems/algorithms/3000-3499/3444_minimum-increments-for-target-multiples-in-an-array.md) | Hard | `新题2023+` | 46.1% | 8 | Primary |
| 3448 | [统计可以被最后一个数位整除的子字符串数目](../problems/algorithms/3000-3499/3448_count-substrings-divisible-by-last-digit.md) | Hard | `新题2023+` | 42.2% | 7 | Primary |
| 3458 | [选择 K 个互不重叠的特殊子字符串](../problems/algorithms/3000-3499/3458_select-k-disjoint-special-substrings.md) | Medium | `新题2023+` | 23.5% | 17 | Primary |
| 3459 | [最长 V 形对角线段的长度](../problems/algorithms/3000-3499/3459_length-of-longest-v-shaped-diagonal-segment.md) | Hard | `新题2023+` | 53.7% | 25 | Secondary |
| 3469 | [移除所有数组元素的最小代价](../problems/algorithms/3000-3499/3469_find-minimum-cost-to-remove-array-elements.md) | Medium | `新题2023+` | 35.8% | 17 | Primary |
| 3472 | [至多 K 次操作后的最长回文子序列](../problems/algorithms/3000-3499/3472_longest-palindromic-subsequence-after-at-most-k-operations.md) | Medium | `新题2023+` | 48.3% | 20 | Secondary |
| 3473 | [长度至少为 M 的 K 个子数组之和](../problems/algorithms/3000-3499/3473_sum-of-k-subarrays-with-length-at-least-m.md) | Medium | `新题2023+` | 38.4% | 14 | Secondary |
| 3489 | [零数组变换 IV](../problems/algorithms/3000-3499/3489_zero-array-transformation-iv.md) | Medium | `新题2023+` | 51.4% | 28 | Primary |
| 3490 | [统计美丽整数的数目](../problems/algorithms/3000-3499/3490_count-beautiful-numbers.md) | Hard | `新题2023+` | 42.0% | 14 | Primary |
| 3500 | [将数组分割为子数组的最小代价](../problems/algorithms/3500-3999/3500_minimum-cost-to-divide-array-into-subarrays.md) | Hard | `新题2023+` | 45.6% | 10 | Primary |
| 3503 | [子字符串连接后的最长回文串 I](../problems/algorithms/3500-3999/3503_longest-palindrome-after-substring-concatenation-i.md) | Medium | `新题2023+` | 40.0% | 6 | Secondary |
| 3504 | [子字符串连接后的最长回文串 II](../problems/algorithms/3500-3999/3504_longest-palindrome-after-substring-concatenation-ii.md) | Hard | `新题2023+` | 31.3% | 10 | Secondary |
| 3505 | [使 K 个子数组内元素相等的最少操作数](../problems/algorithms/3500-3999/3505_minimum-operations-to-make-elements-within-k-subarrays-equal.md) | Hard | `新题2023+` | 58.3% | 18 | Secondary |
| 3509 | [最大化交错和为 K 的子序列乘积](../problems/algorithms/3500-3999/3509_maximum-product-of-subsequences-with-an-alternating-sum-equal-to-k.md) | Hard | `新题2023+` | 26.0% | 8 | Primary |
| 3519 | [统计逐位非递减的整数](../problems/algorithms/3500-3999/3519_count-numbers-with-non-decreasing-digits.md) | Hard | `新题2023+` | 56.9% | 7 | Primary |
| 3524 | [求出数组的 X 值 I](../problems/algorithms/3500-3999/3524_find-x-value-of-array-i.md) | Medium | `新题2023+` | 60.5% | 35 | Primary |
| 3530 | [有向无环图中合法拓扑排序的最大利润](../problems/algorithms/3500-3999/3530_maximum-profit-from-valid-topological-order-in-dag.md) | Hard | `新题2023+` | 43.7% | 7 | Secondary |
| 3533 | [判断连接可整除性](../problems/algorithms/3500-3999/3533_concatenated-divisibility.md) | Hard | `新题2023+` | 44.5% | 9 | Primary |
| 3534 | [针对图的路径存在性查询 II](../problems/algorithms/3500-3999/3534_path-existence-queries-in-a-graph-ii.md) | Hard | `新题2023+` | 59.3% | 29 | Secondary |
| 3538 | [合并得到最小旅行时间](../problems/algorithms/3500-3999/3538_merge-operations-for-minimum-travel-time.md) | Hard | `新题2023+` | 51.8% | 5 | Secondary |
| 3539 | [魔法序列的数组乘积之和](../problems/algorithms/3500-3999/3539_find-sum-of-array-product-of-magical-sequences.md) | Hard | `新题2023+` | 70.0% | 25 | Secondary |
| 3543 | [K 条边路径的最大边权和](../problems/algorithms/3500-3999/3543_maximum-weighted-k-edge-path.md) | Medium | `新题2023+` | 30.8% | 11 | Secondary |
| 3544 | [子树反转和](../problems/algorithms/3500-3999/3544_subtree-inversion-sum.md) | Hard | `新题2023+` | 49.0% | 6 | Secondary |
| 3553 | [包含要求路径的最小带权子图 II](../problems/algorithms/3500-3999/3553_minimum-weighted-subgraph-with-the-required-paths-ii.md) | Hard | `新题2023+` | 58.5% | 11 | Secondary |
| 3557 | [不相交子字符串的最大数量](../problems/algorithms/3500-3999/3557_find-maximum-number-of-non-intersecting-substrings.md) | Medium | `新题2023+` | 48.6% | 5 | Primary |
| 3559 | [给边赋权值的方案数 II](../problems/algorithms/3500-3999/3559_number-of-ways-to-assign-edge-weights-ii.md) | Hard | `新题2023+` | 69.5% | 22 | Secondary |
| 3562 | [折扣价交易股票的最大利润](../problems/algorithms/3500-3999/3562_maximum-profit-from-trading-stocks-with-discounts.md) | Hard | `新题2023+` | 59.2% | 41 | Secondary |
| 3563 | [移除相邻字符后字典序最小的字符串](../problems/algorithms/3500-3999/3563_lexicographically-smallest-string-after-adjacent-removals.md) | Hard | `新题2023+` | 35.4% | 6 | Primary |
| 3575 | [最大好子树分数](../problems/algorithms/3500-3999/3575_maximum-good-subtree-score.md) | Hard | `新题2023+` | 54.5% | 4 | Secondary |
| 3578 | [统计极差最大为 K 的分割方式数](../problems/algorithms/3500-3999/3578_count-partitions-with-max-min-difference-at-most-k.md) | Medium | `新题2023+` | 57.4% | 61 | Secondary |
| 3579 | [字符串转换需要的最小操作数](../problems/algorithms/3500-3999/3579_minimum-steps-to-convert-string-with-operations.md) | Hard | `新题2023+` | 68.6% | 6 | Primary |
| 3585 | [树中找到带权中位节点](../problems/algorithms/3500-3999/3585_find-weighted-median-node-in-tree.md) | Hard | `新题2023+` | 44.5% | 5 | Secondary |
| 3592 | [硬币面值还原](../problems/algorithms/3500-3999/3592_inverse-coin-change.md) | Medium | `新题2023+` | 67.3% | 27 | Primary |
| 3593 | [使叶子路径成本相等的最小增量](../problems/algorithms/3500-3999/3593_minimum-increments-to-equalize-leaf-paths.md) | Medium | `新题2023+` | 47.5% | 11 | Secondary |
| 3599 | [划分数组得到最小 XOR](../problems/algorithms/3500-3999/3599_partition-array-to-minimize-xor.md) | Medium | `新题2023+` | 57.2% | 14 | Secondary |
| 3603 | [交替方向的最小路径代价 II](../problems/algorithms/3500-3999/3603_minimum-cost-path-with-alternating-directions-ii.md) | Medium | `新题2023+` | 64.5% | 16 | Secondary |
| 3615 | [图中的最长回文路径](../problems/algorithms/3500-3999/3615_longest-palindromic-path-in-graph.md) | Hard | `新题2023+` | 40.9% | 7 | Primary |
| 3620 | [恢复网络路径](../problems/algorithms/3500-3999/3620_network-recovery-pathways.md) | Hard | `新题2023+` | 51.2% | 24 | Secondary |
| 3621 | [位计数深度为 K 的整数数目 I](../problems/algorithms/3500-3999/3621_number-of-integers-with-popcount-depth-equal-to-k-i.md) | Hard | `新题2023+` | 45.8% | 3 | Secondary |
| 3628 | [插入一个字母的最大子序列数](../problems/algorithms/3500-3999/3628_maximum-number-of-subsequences-after-one-inserting.md) | Medium | `新题2023+` | 40.4% | 17 | Secondary |
| 3638 | [平衡装运的最大数量](../problems/algorithms/3500-3999/3638_maximum-balanced-shipments.md) | Medium | `新题2023+` | 62.0% | 3 | Primary |
| 3640 | [三段式数组 II](../problems/algorithms/3500-3999/3640_trionic-array-ii.md) | Hard | `新题2023+` | 54.2% | 26 | Primary |
| 3651 | [带传送的最小路径成本](../problems/algorithms/3500-3999/3651_minimum-cost-path-with-teleportations.md) | Hard | `新题2023+` | 53.4% | 29 | Secondary |
| 3654 | [删除可整除和后的最小数组和](../problems/algorithms/3500-3999/3654_minimum-sum-after-divisible-sum-deletions.md) | Medium | `新题2023+` | 40.2% | 15 | Secondary |
| 3660 | [跳跃游戏 IX](../problems/algorithms/3500-3999/3660_jump-game-ix.md) | Medium | `新题2023+` | 42.7% | 54 | Primary |
| 3661 | [可以被机器人摧毁的最大墙壁数目](../problems/algorithms/3500-3999/3661_maximum-walls-destroyed-by-robots.md) | Hard | `新题2023+` | 60.2% | 24 | Primary |
| 3665 | [统计镜子反射路径数目](../problems/algorithms/3500-3999/3665_twisted-mirror-path-count.md) | Medium | `新题2023+` | 67.5% | 17 | Secondary |
| 3670 | [没有公共位的整数最大乘积](../problems/algorithms/3500-3999/3670_maximum-product-of-two-integers-with-no-common-bits.md) | Medium | `新题2023+` | 29.0% | 11 | Secondary |
| 3685 | [含上限元素的子序列和](../problems/algorithms/3500-3999/3685_subsequence-sum-after-capping-elements.md) | Medium | `新题2023+` | 33.6% | 25 | Primary |
| 3686 | [稳定子序列的数量](../problems/algorithms/3500-3999/3686_number-of-stable-subsequences.md) | Hard | `新题2023+` | 59.1% | 6 | Primary |
| 3704 | [统计和为 N 的无零数对](../problems/algorithms/3500-3999/3704_count-no-zero-pairs-that-sum-to-n.md) | Hard | `新题2023+` | 34.8% | 5 | Primary |
| 3725 | [统计每一行选择互质整数的方案数](../problems/algorithms/3500-3999/3725_count-ways-to-choose-coprime-integers-from-rows.md) | Hard | `新题2023+` | 58.0% | 5 | Secondary |
| 3738 | [替换至多一个元素后最长非递减子数组](../problems/algorithms/3500-3999/3738_longest-non-decreasing-subarray-after-replacing-at-most-one-element.md) | Medium | `新题2023+` | 34.4% | 8 | Secondary |
| 3742 | [网格中得分最大的路径](../problems/algorithms/3500-3999/3742_maximum-path-score-in-a-grid.md) | Medium | `新题2023+` | 54.7% | 31 | Secondary |
| 3743 | [循环划分的最大得分](../problems/algorithms/3500-3999/3743_maximize-cyclic-partition-score.md) | Hard | `新题2023+` | 31.4% | 12 | Secondary |
| 3747 | [统计移除零后不同整数的数目](../problems/algorithms/3500-3999/3747_count-distinct-integers-after-removing-zeros.md) | Medium | `新题2023+` | 35.0% | 15 | Primary |
| 3751 | [范围内总波动值 I](../problems/algorithms/3500-3999/3751_total-waviness-of-numbers-in-range-i.md) | Medium | `新题2023+` | 84.1% | 10 | Primary |
| 3753 | [范围内总波动值 II](../problems/algorithms/3500-3999/3753_total-waviness-of-numbers-in-range-ii.md) | Hard | `新题2023+` | 61.9% | 27 | Primary |
| 3757 | [有效子序列的数量](../problems/algorithms/3500-3999/3757_number-of-effective-subsequences.md) | Hard | `新题2023+` | 57.8% | 5 | Secondary |
| 3772 | [树中子图的最大得分](../problems/algorithms/3500-3999/3772_maximum-subgraph-score-in-a-tree.md) | Hard | `新题2023+` | 74.7% | 5 | Secondary |
| 3791 | [给定范围内平衡整数的数目](../problems/algorithms/3500-3999/3791_number-of-balanced-integers-in-a-range.md) | Hard | `新题2023+` | 50.0% | 5 | Primary |
| 3797 | [统计在矩形格子里移动的路径数目](../problems/algorithms/3500-3999/3797_count-routes-to-climb-a-rectangular-grid.md) | Hard | `新题2023+` | 57.3% | 2 | Secondary |
| 3801 | [合并有序列表的最小成本](../problems/algorithms/3500-3999/3801_minimum-cost-to-merge-sorted-lists.md) | Hard | `新题2023+` | 58.7% | 7 | Secondary |
| 3811 | [交替按位异或分割的数目](../problems/algorithms/3500-3999/3811_number-of-alternating-xor-partitions.md) | Medium | `新题2023+` | 42.2% | 11 | Secondary |
| 3826 | [最小分割分数](../problems/algorithms/3500-3999/3826_minimum-partition-score.md) | Hard | `新题2023+` | 47.0% | 5 | Primary |
| 3830 | [移除至多一个元素后的最长交替子数组](../problems/algorithms/3500-3999/3830_longest-alternating-subarray-after-removing-at-most-one-element.md) | Hard | `新题2023+` | 55.1% | 5 | Secondary |
| 3836 | [恰好 K 个下标对的最大得分](../problems/algorithms/3500-3999/3836_maximum-score-using-exactly-k-pairs.md) | Hard | `新题2023+` | 60.7% | 11 | Primary |
| 3840 | [打家劫舍 V](../problems/algorithms/3500-3999/3840_house-robber-v.md) | Medium | `新题2023+` | 62.2% | 8 | Primary |
| 3844 | [最长的准回文子字符串](../problems/algorithms/3500-3999/3844_longest-almost-palindromic-substring.md) | Medium | `新题2023+` | 38.2% | 9 | Secondary |
| 3850 | [统计结果等于 K 的序列数目](../problems/algorithms/3500-3999/3850_count-sequences-to-k.md) | Hard | `新题2023+` | 53.1% | 6 | Secondary |
| 3857 | [拆分到 1 的最小总代价](../problems/algorithms/3500-3999/3857_minimum-cost-to-split-into-ones.md) | Medium | `新题2023+` | 79.9% | 3 | Primary |
| 3864 | [划分二进制字符串的最小费用](../problems/algorithms/3500-3999/3864_minimum-cost-to-partition-a-binary-string.md) | Hard | `新题2023+` | 56.3% | 4 | Secondary |
| 3869 | [统计区间内奇妙数的数目](../problems/algorithms/3500-3999/3869_count-fancy-numbers-in-a-range.md) | Hard | `新题2023+` | 45.8% | 2 | Secondary |
| 3877 | [达到目标异或值的最少删除次数](../problems/algorithms/3500-3999/3877_minimum-removals-to-achieve-target-xor.md) | Medium | `新题2023+` | 45.0% | 15 | Secondary |
| 3882 | [网格图中最小异或路径](../problems/algorithms/3500-3999/3882_minimum-xor-path-in-a-grid.md) | Medium | `新题2023+` | 61.6% | 19 | Secondary |
| 3883 | [统计满足数位和数组的非递减数组数目](../problems/algorithms/3500-3999/3883_count-non-decreasing-arrays-with-given-digit-sums.md) | Hard | `新题2023+` | 54.0% | 3 | Secondary |
| 3891 | [最大化特殊下标数目的最少增加次数](../problems/algorithms/3500-3999/3891_minimum-increase-to-maximize-special-indices.md) | Medium | `新题2023+` | 31.9% | 6 | Secondary |
| 3892 | [产生至少 K 个峰值的最少操作次数](../problems/algorithms/3500-3999/3892_minimum-operations-to-achieve-at-least-k-peaks.md) | Hard | `新题2023+` | 39.9% | 6 | Primary |
| 3906 | [统计网格路径中好整数的数目](../problems/algorithms/3500-3999/3906_count-good-integers-on-a-grid-path.md) | Hard | `新题2023+` | 58.1% | 2 | Primary |
| 3915 | [距离至少为 K 的交替子序列的最大和](../problems/algorithms/3500-3999/3915_maximum-sum-of-alternating-subsequence-with-distance-at-least-k.md) | Hard | `新题2023+` | 52.2% | 0 | Secondary |
| 3938 | [矩阵中最大共享路径和](../problems/algorithms/3500-3999/3938_maximum-path-intersection-sum-in-a-grid.md) | Medium | `新题2023+` | 37.5% | 5 | Secondary |
| 3939 | [统计有根树中不相邻子集的数目](../problems/algorithms/3500-3999/3939_count-non-adjacent-subsets-in-a-rooted-tree.md) | Hard | `新题2023+` | 63.3% | 1 | Secondary |
| 3946 | [购买最多物品数目 I](../problems/algorithms/3500-3999/3946_maximum-number-of-items-from-sale-i.md) | Medium | `新题2023+` | 57.6% | 14 | Primary |
| 3952 | [下标覆盖处的最大总和](../problems/algorithms/3500-3999/3952_maximum-total-value-of-covered-indices.md) | Medium | `新题2023+` | 48.4% | 1 | Primary |
| 3954 | [区间内的兼容数字之和 I](../problems/algorithms/3500-3999/3954_sum-of-compatible-numbers-in-range-i.md) | Easy | `新题2023+` | 63.1% | 4 | Secondary |
| 3956 | [M 个非重叠子数组最大和 I](../problems/algorithms/3500-3999/3956_maximum-sum-of-m-non-overlapping-subarrays-i.md) | Hard | `新题2023+` | 41.1% | 5 | Secondary |
| 3957 | [M 个非重叠子数组最大和 II](../problems/algorithms/3500-3999/3957_maximum-sum-of-m-non-overlapping-subarrays-ii.md) | Hard | `新题2023+` | 38.8% | 0 | Secondary |
| 3965 | [任务完成时间 I](../problems/algorithms/3500-3999/3965_finish-time-of-tasks-i.md) | Medium | `新题2023+` | 64.8% | 5 | Secondary |
| 3966 | [统计范围内的好整数](../problems/algorithms/3500-3999/3966_count-good-integers-in-a-range.md) | Hard | `新题2023+` | 63.3% | 0 | Primary |
| 3976 | [乘以系数后最大子数组和](../problems/algorithms/3500-3999/3976_maximum-subarray-sum-after-multiplier.md) | Medium | `新题2023+` | 35.2% | 7 | Secondary |
| 3977 | [有限电量到达目标节点的最少时间](../problems/algorithms/3500-3999/3977_minimum-time-to-reach-target-with-limited-power.md) | Hard | `新题2023+` | 53.7% | 3 | Secondary |
| 3980 | [变换二进制字符串的最少操作次数](../problems/algorithms/3500-3999/3980_minimum-operations-to-transform-binary-string.md) | Medium | `新题2023+` | 48.0% | 5 | Primary |
| 3981 | [统计从两个字符串形成目标字符串的不同方案数](../problems/algorithms/3500-3999/3981_count-distinct-ways-to-form-target-from-two-strings.md) | Hard | `新题2023+` | 66.3% | 2 | Secondary |
| 3984 | [可整除游戏](../problems/algorithms/3500-3999/3984_divisible-game.md) | Medium | `新题2023+` | 49.6% | 7 | Secondary |
| 3989 | [网格中保持一致的最大列数](../problems/algorithms/3500-3999/3989_maximum-consistent-columns-in-a-grid.md) | Hard | `新题2023+` | 78.1% | 2 | Secondary |
| 3995 | [转换字符串的最小成本 III](../problems/algorithms/3500-3999/3995_minimum-cost-to-convert-string-iii.md) | Hard | `新题2023+` | 71.9% | 0 | Primary |
| 4009 | [最小化最大可能等待时间](../problems/algorithms/4000-4499/4009_minimum-possible-maximum-waiting-time.md) | Hard | `新题2023+` | 45.1% | 0 | Secondary |
| 4016 | [两个不重叠子正方形的最大面积](../problems/algorithms/4000-4499/4016_maximum-area-of-two-non-overlapping-square-submatrices.md) | Medium | `新题2023+` | 40.6% | 1 | Secondary |
| 4023 | [电梯请求 II](../problems/algorithms/4000-4499/4023_elevator-requests-ii.md) | Hard | `新题2023+` | 49.3% | 1 | Primary |
| 4027 | [电梯请求 III](../problems/algorithms/4000-4499/4027_elevator-requests-iii.md) | Hard | `新题2023+` | 66.7% | 3 | Primary |
| 4035 | [最多有效分割位置 I](../problems/algorithms/4000-4499/4035_maximum-valid-split-positions-i.md) | Medium | `新题2023+` | 65.3% | 1 | Secondary |
| 4037 | [最多有效分割位置 II](../problems/algorithms/4000-4499/4037_maximum-valid-split-positions-ii.md) | Hard | `新题2023+` | 48.0% | 0 | Secondary |
| 4040 | [构造子集和的最少操作次数 I](../problems/algorithms/4000-4499/4040_minimum-operations-to-form-subset-sum-i.md) | Medium | `新题2023+` | 64.5% | 3 | Secondary |
| 4041 | [构造子集和的最少操作次数 II](../problems/algorithms/4000-4499/4041_minimum-operations-to-form-subset-sum-ii.md) | Hard | `新题2023+` | 65.9% | 1 | Secondary |
| 4050 | [得到恰好 N 分的最少天数](../problems/algorithms/4000-4499/4050_minimum-days-to-score-exactly-n-points.md) | Medium | `新题2023+` | 53.4% | 6 | Primary |
| 4058 | [一个子数组循环移动后的最大脉冲值](../problems/algorithms/4000-4499/4058_maximum-pulse-value-after-one-subarray-rotation.md) | Medium | `新题2023+` | 50.3% | 3 | Secondary |
| 4068 | [考虑空闲时间的会议最大收益](../problems/algorithms/4000-4499/4068_maximize-meeting-earnings-with-idle-gaps.md) | Hard | `新题2023+` | 54.4% | 3 | Secondary |
| 4100 | [平衡异或路径的最小开销](../problems/algorithms/4000-4499/4100_minimum-cost-path-with-even-xor-parity.md) | Hard | `新题2023+` | 64.8% | 1 | Secondary |
| 4108 | [使红色节点连通的最小代价](../problems/algorithms/4000-4499/4108_minimum-cost-to-make-red-nodes-connected.md) | Medium | `新题2023+` | 59.5% | 3 | Secondary |
| LCP 04 | [覆盖](../problems/cn_special/LCP/LCP_04_broken-board-dominoes.md) | Hard | `未刷` | 43.9% | 84 | Primary |
| LCP 07 | [传递信息](../problems/cn_special/LCP/LCP_07_chuan-di-xin-xi.md) | Easy | `未刷` | 75.2% | 304 | Secondary |
| LCP 09 | [最小跳跃次数](../problems/cn_special/LCP/LCP_09_zui-xiao-tiao-yue-ci-shu.md) | Hard | `未刷` | 32.9% | 104 | Secondary |
| LCP 10 | [二叉树任务调度](../problems/cn_special/LCP/LCP_10_er-cha-shu-ren-wu-diao-du.md) | Hard | `未刷` | 63.3% | 85 | Secondary |
| LCP 13 | [寻宝](../problems/cn_special/LCP/LCP_13_xun-bao.md) | Hard | `未刷` | 58.0% | 190 | Secondary |
| LCP 14 | [切分数组](../problems/cn_special/LCP/LCP_14_qie-fen-shu-zu.md) | Hard | `未刷` | 26.7% | 66 | Secondary |
| LCP 19 | [秋叶收藏集](../problems/cn_special/LCP/LCP_19_UlBDOe.md) | Medium | `未刷` | 52.1% | 244 | Primary |
| LCP 20 | [快速公交](../problems/cn_special/LCP/LCP_20_meChtZ.md) | Hard | `未刷` | 37.4% | 47 | Primary |
| LCP 25 | [古董键盘](../problems/cn_special/LCP/LCP_25_Uh984O.md) | Hard | `未刷` | 40.2% | 38 | Secondary |
| LCP 26 | [导航装置](../problems/cn_special/LCP/LCP_26_hSRGyL.md) | Hard | `未刷` | 38.4% | 22 | Secondary |
| LCP 31 | [变换的迷宫](../problems/cn_special/LCP/LCP_31_Db3wC1.md) | Hard | `未刷` | 31.1% | 40 | Secondary |
| LCP 34 | [二叉树染色](../problems/cn_special/LCP/LCP_34_er-cha-shu-ran-se-UGC.md) | Medium | `未刷` | 58.1% | 121 | Secondary |
| LCP 36 | [最多牌组数](../problems/cn_special/LCP/LCP_36_Up5XYM.md) | Hard | `未刷` | 34.4% | 35 | Primary |
| LCP 38 | [守卫城堡](../problems/cn_special/LCP/LCP_38_7rLGCR.md) | Hard | `未刷` | 58.1% | 14 | Secondary |
| LCP 43 | [十字路口的交通](../problems/cn_special/LCP/LCP_43_Y1VbOX.md) | Hard | `未刷` | 51.8% | 18 | Primary |
| LCP 45 | [自行车炫技赛场](../problems/cn_special/LCP/LCP_45_kplEvH.md) | Medium | `未刷` | 33.5% | 16 | Secondary |
| LCP 47 | [入场安检](../problems/cn_special/LCP/LCP_47_oPs9Bm.md) | Hard | `未刷` | 50.6% | 26 | Primary |
| LCP 53 | [守护太空城](../problems/cn_special/LCP/LCP_53_EJvmW4.md) | Hard | `未刷` | 48.6% | 14 | Primary |
| LCP 57 | [打地鼠](../problems/cn_special/LCP/LCP_57_ZbAuEH.md) | Hard | `未刷` | 29.9% | 14 | Secondary |
| LCP 59 | [搭桥过河](../problems/cn_special/LCP/LCP_59_NfY1m5.md) | Hard | `未刷` | 27.2% | 14 | Primary |
| LCP 60 | [力扣泡泡龙](../problems/cn_special/LCP/LCP_60_WInSav.md) | Hard | `未刷` | 21.6% | 16 | Secondary |
| LCP 63 | [弹珠游戏](../problems/cn_special/LCP/LCP_63_EXvqDp.md) | Medium | `未刷` | 33.0% | 22 | Secondary |
| LCP 64 | [二叉树灯饰](../problems/cn_special/LCP/LCP_64_U7WvvU.md) | Medium | `未刷` | 39.5% | 29 | Secondary |
| LCP 65 | [舒适的湿度](../problems/cn_special/LCP/LCP_65_3aqs1c.md) | Hard | `未刷` | 50.7% | 15 | Primary |
| LCP 69 | [Hello LeetCode!](../problems/cn_special/LCP/LCP_69_rMeRt2.md) | Hard | `未刷` | 40.8% | 19 | Primary |
| LCR 003 | [比特位计数](../problems/cn_special/LCR/LCR_003_w3tCBm.md) | Easy | `未刷` | 78.3% | 165 | Secondary |
| LCR 020 | [回文子串](../problems/cn_special/LCR/LCR_020_a7VOhD.md) | Medium | `未刷` | 70.5% | 122 | Primary |
| LCR 040 | [最大矩形](../problems/cn_special/LCR/LCR_040_PLYXKQ.md) | Hard | `未刷` | 59.2% | 104 | Secondary |
| LCR 051 | [二叉树中的最大路径和](../problems/cn_special/LCR/LCR_051_jC7MId.md) | Hard | `未刷` | 48.7% | 116 | Secondary |
| LCR 085 | [括号生成](../problems/cn_special/LCR/LCR_085_IDBivT.md) | Medium | `未刷` | 83.9% | 101 | Primary |
| LCR 086 | [分割回文串](../problems/cn_special/LCR/LCR_086_M99OJA.md) | Medium | `未刷` | 75.0% | 86 | Secondary |
| LCR 088 | [使用最小花费爬楼梯](../problems/cn_special/LCR/LCR_088_GzCJIP.md) | Easy | `未刷` | 70.5% | 117 | Primary |
| LCR 089 | [打家劫舍](../problems/cn_special/LCR/LCR_089_Gu0c2T.md) | Medium | `未刷` | 58.4% | 77 | Primary |
| LCR 090 | [打家劫舍 II](../problems/cn_special/LCR/LCR_090_PzWKhm.md) | Medium | `未刷` | 47.3% | 76 | Primary |
| LCR 091 | [粉刷房子](../problems/cn_special/LCR/LCR_091_JEj789.md) | Medium | `未刷` | 76.8% | 195 | Primary |
| LCR 092 | [将字符串翻转到单调递增](../problems/cn_special/LCR/LCR_092_cyJERH.md) | Medium | `未刷` | 68.3% | 93 | Primary |
| LCR 093 | [最长的斐波那契子序列的长度](../problems/cn_special/LCR/LCR_093_Q91FMA.md) | Medium | `未刷` | 56.6% | 95 | Secondary |
| LCR 094 | [分割回文串 II](../problems/cn_special/LCR/LCR_094_omKAoA.md) | Hard | `未刷` | 56.5% | 86 | Primary |
| LCR 096 | [交错字符串](../problems/cn_special/LCR/LCR_096_IY6buf.md) | Medium | `未刷` | 48.0% | 76 | Primary |
| LCR 097 | [不同的子序列](../problems/cn_special/LCR/LCR_097_21dk04.md) | Hard | `未刷` | 54.5% | 76 | Primary |
| LCR 098 | [不同路径](../problems/cn_special/LCR/LCR_098_2AoeFn.md) | Medium | `未刷` | 75.2% | 66 | Secondary |
| LCR 099 | [最小路径和](../problems/cn_special/LCR/LCR_099_0i0mDW.md) | Medium | `未刷` | 72.3% | 84 | Secondary |
| LCR 100 | [三角形最小路径和](../problems/cn_special/LCR/LCR_100_IlPe0q.md) | Medium | `未刷` | 73.1% | 53 | Primary |
| LCR 102 | [目标和](../problems/cn_special/LCR/LCR_102_YaVDxD.md) | Medium | `未刷` | 56.4% | 91 | Primary |
| LCR 103 | [零钱兑换](../problems/cn_special/LCR/LCR_103_gaM7Ch.md) | Medium | `未刷` | 53.8% | 114 | Secondary |
| LCR 104 | [组合总和 Ⅳ](../problems/cn_special/LCR/LCR_104_D0F0SV.md) | Medium | `未刷` | 56.0% | 80 | Primary |
| LCR 107 | [01 矩阵](../problems/cn_special/LCR/LCR_107_2bCMpM.md) | Medium | `未刷` | 50.1% | 70 | Secondary |
| LCR 112 | [矩阵中的最长递增路径](../problems/cn_special/LCR/LCR_112_fpTFWP.md) | Hard | `未刷` | 57.8% | 60 | Secondary |
| LCR 126 | [斐波那契数](../problems/cn_special/LCR/LCR_126_fei-bo-na-qi-shu-lie-lcof.md) | Easy | `未刷` | 35.5% | 560 | Secondary |
| LCR 127 | [跳跃训练](../problems/cn_special/LCR/LCR_127_qing-wa-tiao-tai-jie-wen-ti-lcof.md) | Easy | `未刷` | 45.0% | 428 | Primary |
| LCR 130 | [衣橱整理](../problems/cn_special/LCR/LCR_130_ji-qi-ren-de-yun-dong-fan-wei-lcof.md) | Medium | `未刷` | 53.6% | 692 | Secondary |
| LCR 131 | [砍竹子 I](../problems/cn_special/LCR/LCR_131_jian-sheng-zi-lcof.md) | Medium | `未刷` | 57.4% | 633 | Primary |
| LCR 132 | [砍竹子 II](../problems/cn_special/LCR/LCR_132_jian-sheng-zi-ii-lcof.md) | Medium | `未刷` | 31.2% | 274 | Primary |
| LCR 137 | [模糊搜索验证](../problems/cn_special/LCR/LCR_137_zheng-ze-biao-da-shi-pi-pei-lcof.md) | Hard | `未刷` | 38.1% | 575 | Primary |
| LCR 161 | [连续天数的最高销售额](../problems/cn_special/LCR/LCR_161_lian-xu-zi-shu-zu-de-zui-da-he-lcof.md) | Easy | `未刷` | 60.0% | 757 | Primary |
| LCR 162 | [数字 1 的个数](../problems/cn_special/LCR/LCR_162_1nzheng-shu-zhong-1chu-xian-de-ci-shu-lcof.md) | Hard | `未刷` | 50.4% | 479 | Primary |
| LCR 165 | [解密数字](../problems/cn_special/LCR/LCR_165_ba-shu-zi-fan-yi-cheng-zi-fu-chuan-lcof.md) | Medium | `未刷` | 51.1% | 631 | Primary |
| LCR 166 | [珠宝的最高价值](../problems/cn_special/LCR/LCR_166_li-wu-de-zui-da-jie-zhi-lcof.md) | Medium | `未刷` | 69.4% | 567 | Secondary |
| LCR 168 | [丑数](../problems/cn_special/LCR/LCR_168_chou-shu-lcof.md) | Medium | `未刷` | 63.9% | 525 | Primary |
| LCR 185 | [统计结果概率](../problems/cn_special/LCR/LCR_185_nge-tou-zi-de-dian-shu-lcof.md) | Medium | `未刷` | 58.1% | 608 | Secondary |
| LCR 188 | [买卖芯片的最佳时机](../problems/cn_special/LCR/LCR_188_gu-piao-de-zui-da-li-run-lcof.md) | Medium | `未刷` | 62.5% | 387 | Primary |
| LCS 01 | [下载插件](../problems/cn_special/LCS/LCS_01_Ju9Xwi.md) | Easy | `未刷` | 53.6% | 53 | Primary |
| 面试题 05.03 | [翻转数位](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_05_03_reverse-bits-lcci.md) | Easy | `未刷` | 38.3% | 125 | Secondary |
| 面试题 08.01 | [三步问题](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_08_01_three-steps-problem-lcci.md) | Easy | `未刷` | 36.5% | 133 | Primary |
| 面试题 08.02 | [迷路的机器人](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_08_02_robot-in-a-grid-lcci.md) | Medium | `未刷` | 35.7% | 134 | Secondary |
| 面试题 08.09 | [括号](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_08_09_bracket-lcci.md) | Medium | `未刷` | 82.4% | 147 | Primary |
| 面试题 08.11 | [硬币](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_08_11_coin-lcci.md) | Medium | `未刷` | 49.8% | 299 | Primary |
| 面试题 08.13 | [堆箱子](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_08_13_pile-box-lcci.md) | Hard | `未刷` | 51.3% | 104 | Primary |
| 面试题 08.14 | [布尔运算](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_08_14_boolean-evaluation-lcci.md) | Medium | `未刷` | 51.0% | 106 | Primary |
| 面试题 16.17 | [连续数列](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_16_17_contiguous-sequence-lcci.md) | Easy | `未刷` | 58.2% | 153 | Primary |
| 面试题 17.06 | [2出现的次数](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_17_06_number-of-2s-in-range-lcci.md) | Hard | `未刷` | 50.8% | 89 | Primary |
| 面试题 17.08 | [马戏团人塔](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_17_08_circus-tower-lcci.md) | Medium | `未刷` | 28.6% | 120 | Primary |
| 面试题 17.09 | [第 k 个数](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_17_09_get-kth-magic-number-lcci.md) | Medium | `未刷` | 55.3% | 261 | Primary |
| 面试题 17.16 | [按摩师](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_17_16_the-masseuse-lcci.md) | Easy | `未刷` | 52.2% | 335 | Primary |
| 面试题 17.21 | [直方图的水量](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_17_21_volume-of-histogram-lcci.md) | Hard | `未刷` | 63.6% | 295 | Secondary |
| 面试题 17.23 | [最大黑方阵](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_17_23_max-black-square-lcci.md) | Medium | `未刷` | 39.1% | 60 | Secondary |
| 面试题 17.24 | [最大子矩阵](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_17_24_max-submatrix-lcci.md) | Hard | `未刷` | 54.1% | 230 | Secondary |

### trie_kmp_automaton_and_pattern_matching

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 10 | [正则表达式匹配](../problems/algorithms/0001-0499/0010_regular-expression-matching.md) | Hard | `已刷` | 31.4% | 4250 | Primary |
| 14 | [最长公共前缀](../problems/algorithms/0001-0499/0014_longest-common-prefix.md) | Easy | `已刷` | 45.3% | 3566 | Primary |
| 20 | [有效的括号](../problems/algorithms/0001-0499/0020_valid-parentheses.md) | Easy | `已刷` | 46.0% | 5078 | Primary |
| 22 | [括号生成](../problems/algorithms/0001-0499/0022_generate-parentheses.md) | Medium | `已刷` | 79.1% | 4184 | Primary |
| 28 | [找出字符串中第一个匹配项的下标](../problems/algorithms/0001-0499/0028_find-the-index-of-the-first-occurrence-in-a-string.md) | Easy | `已刷` | 45.6% | 2633 | Primary |
| 32 | [最长有效括号](../problems/algorithms/0001-0499/0032_longest-valid-parentheses.md) | Hard | `已刷` | 43.2% | 2961 | Primary |
| 44 | [通配符匹配](../problems/algorithms/0001-0499/0044_wildcard-matching.md) | Hard | `已刷` | 35.0% | 1278 | Primary |
| 208 | [实现 Trie (前缀树)](../problems/algorithms/0001-0499/0208_implement-trie-prefix-tree.md) | Medium | `已刷` | 72.4% | 2013 | Primary |
| 211 | [添加与搜索单词 - 数据结构设计](../problems/algorithms/0001-0499/0211_design-add-and-search-words-data-structure.md) | Medium | `已刷` | 52.0% | 652 | Primary |
| 212 | [单词搜索 II](../problems/algorithms/0001-0499/0212_word-search-ii.md) | Hard | `已刷` | 43.8% | 1008 | Secondary |
| 214 | [最短回文串](../problems/algorithms/0001-0499/0214_shortest-palindrome.md) | Hard | `已刷` | 41.4% | 651 | Primary |
| 241 | [为运算表达式设计优先级](../problems/algorithms/0001-0499/0241_different-ways-to-add-parentheses.md) | Medium | `未刷` | 75.3% | 953 | Primary |
| 289 | [生命游戏](../problems/algorithms/0001-0499/0289_game-of-life.md) | Medium | `未刷` | 77.2% | 728 | Secondary |
| 336 | [回文对](../problems/algorithms/0001-0499/0336_palindrome-pairs.md) | Hard | `已刷` | 38.3% | 435 | Primary |
| 386 | [字典序排数](../problems/algorithms/0001-0499/0386_lexicographical-numbers.md) | Medium | `未刷` | 75.2% | 555 | Primary |
| 421 | [数组中两个数的最大异或值](../problems/algorithms/0001-0499/0421_maximum-xor-of-two-numbers-in-an-array.md) | Medium | `未刷` | 58.9% | 752 | Primary |
| 440 | [字典序的第K小数字](../problems/algorithms/0001-0499/0440_k-th-smallest-in-lexicographical-order.md) | Hard | `未刷` | 43.2% | 661 | Primary |
| 459 | [重复的子字符串](../problems/algorithms/0001-0499/0459_repeated-substring-pattern.md) | Easy | `已刷` | 52.6% | 1419 | Secondary |
| 572 | [另一棵树的子树](../problems/algorithms/0500-0999/0572_subtree-of-another-tree.md) | Easy | `未刷` | 49.5% | 1203 | Secondary |
| 648 | [单词替换](../problems/algorithms/0500-0999/0648_replace-words.md) | Medium | `未刷` | 64.0% | 358 | Primary |
| 676 | [实现一个魔法字典](../problems/algorithms/0500-0999/0676_implement-magic-dictionary.md) | Medium | `未刷` | 67.1% | 269 | Primary |
| 677 | [键值映射](../problems/algorithms/0500-0999/0677_map-sum-pairs.md) | Medium | `未刷` | 65.2% | 268 | Primary |
| 678 | [有效的括号字符串](../problems/algorithms/0500-0999/0678_valid-parenthesis-string.md) | Medium | `未刷` | 41.4% | 716 | Primary |
| 686 | [重复叠加字符串匹配](../problems/algorithms/0500-0999/0686_repeated-string-match.md) | Medium | `未刷` | 39.8% | 365 | Primary |
| 692 | [前K个高频单词](../problems/algorithms/0500-0999/0692_top-k-frequent-words.md) | Medium | `未刷` | 56.6% | 682 | Primary |
| 720 | [词典中最长的单词](../problems/algorithms/0500-0999/0720_longest-word-in-dictionary.md) | Medium | `未刷` | 52.9% | 370 | Primary |
| 745 | [前缀和后缀搜索](../problems/algorithms/0500-0999/0745_prefix-and-suffix-search.md) | Hard | `未刷` | 43.9% | 223 | Primary |
| 792 | [匹配子序列的单词数](../problems/algorithms/0500-0999/0792_number-of-matching-subsequences.md) | Medium | `未刷` | 51.1% | 446 | Primary |
| 796 | [旋转字符串](../problems/algorithms/0500-0999/0796_rotate-string.md) | Easy | `未刷` | 64.5% | 368 | Primary |
| 820 | [单词的压缩编码](../problems/algorithms/0500-0999/0820_short-encoding-of-words.md) | Medium | `未刷` | 53.0% | 344 | Primary |
| 856 | [括号的分数](../problems/algorithms/0500-0999/0856_score-of-parentheses.md) | Medium | `未刷` | 70.0% | 580 | Primary |
| 921 | [使括号有效的最少添加](../problems/algorithms/0500-0999/0921_minimum-add-to-make-parentheses-valid.md) | Medium | `未刷` | 73.6% | 297 | Primary |
| 1021 | [删除最外层的括号](../problems/algorithms/1000-1499/1021_remove-outermost-parentheses.md) | Easy | `未刷` | 82.1% | 344 | Primary |
| 1023 | [驼峰式匹配](../problems/algorithms/1000-1499/1023_camelcase-matching.md) | Medium | `未刷` | 65.9% | 140 | Primary |
| 1032 | [字符流](../problems/algorithms/1000-1499/1032_stream-of-characters.md) | Hard | `已刷` | 57.3% | 193 | Secondary |
| 1044 | [最长重复子串](../problems/algorithms/1000-1499/1044_longest-duplicate-substring.md) | Hard | `已刷` | 35.4% | 442 | Secondary |
| 1111 | [有效括号的嵌套深度](../problems/algorithms/1000-1499/1111_maximum-nesting-depth-of-two-valid-parentheses-strings.md) | Medium | `已刷` | 78.2% | 202 | Primary |
| 1178 | [猜字谜](../problems/algorithms/1000-1499/1178_number-of-valid-words-for-each-puzzle.md) | Hard | `已刷` | 47.5% | 267 | Primary |
| 1190 | [反转每对括号间的子串](../problems/algorithms/1000-1499/1190_reverse-substrings-between-each-pair-of-parentheses.md) | Medium | `已刷` | 67.0% | 338 | Primary |
| 1233 | [删除子文件夹](../problems/algorithms/1000-1499/1233_remove-sub-folders-from-the-filesystem.md) | Medium | `已刷` | 65.0% | 198 | Primary |
| 1268 | [搜索推荐系统](../problems/algorithms/1000-1499/1268_search-suggestions-system.md) | Medium | `已刷` | 62.8% | 229 | Primary |
| 1316 | [不同的循环子字符串](../problems/algorithms/1000-1499/1316_distinct-echo-substrings.md) | Hard | `已刷` | 55.1% | 66 | Secondary |
| 1392 | [最长快乐前缀](../problems/algorithms/1000-1499/1392_longest-happy-prefix.md) | Hard | `已刷` | 48.4% | 140 | Primary |
| 1397 | [找到所有好字符串](../problems/algorithms/1000-1499/1397_find-all-good-strings.md) | Hard | `已刷` | 48.8% | 125 | Primary |
| 1408 | [数组中的字符串匹配](../problems/algorithms/1000-1499/1408_string-matching-in-an-array.md) | Easy | `已刷` | 64.5% | 119 | Primary |
| 1455 | [检查单词是否为句中其他单词的前缀](../problems/algorithms/1000-1499/1455_check-if-a-word-occurs-as-a-prefix-of-any-word-in-a-sentence.md) | Easy | `已刷` | 64.2% | 100 | Primary |
| 1541 | [平衡括号字符串的最少插入次数](../problems/algorithms/1500-1999/1541_minimum-insertions-to-balance-a-parentheses-string.md) | Medium | `已刷` | 51.5% | 116 | Primary |
| 1614 | [括号的最大嵌套深度](../problems/algorithms/1500-1999/1614_maximum-nesting-depth-of-the-parentheses.md) | Easy | `已刷` | 81.9% | 176 | Primary |
| 1668 | [最大重复子字符串](../problems/algorithms/1500-1999/1668_maximum-repeating-substring.md) | Easy | `已刷` | 46.4% | 181 | Primary |
| 1707 | [与数组中元素的最大异或值](../problems/algorithms/1500-1999/1707_maximum-xor-with-an-element-from-array.md) | Hard | `已刷` | 51.7% | 161 | Secondary |
| 1764 | [通过连接另一个数组的子数组得到一个数组](../problems/algorithms/1500-1999/1764_form-array-by-concatenating-subarrays-of-another-array.md) | Medium | `已刷` | 56.2% | 63 | Secondary |
| 1803 | [统计异或值在范围内的数对有多少](../problems/algorithms/1500-1999/1803_count-pairs-with-xor-in-a-range.md) | Hard | `已刷` | 56.5% | 197 | Secondary |
| 1923 | [最长公共子路径](../problems/algorithms/1500-1999/1923_longest-common-subpath.md) | Hard | `已刷` | 29.5% | 54 | Secondary |
| 1938 | [查询最大基因差](../problems/algorithms/1500-1999/1938_maximum-genetic-difference-query.md) | Hard | `已刷` | 46.1% | 55 | Primary |
| 1948 | [删除系统中的重复文件夹](../problems/algorithms/1500-1999/1948_delete-duplicate-folders-in-system.md) | Hard | `已刷` | 71.6% | 51 | Primary |
| 1963 | [使字符串平衡的最小交换次数](../problems/algorithms/1500-1999/1963_minimum-number-of-swaps-to-make-the-string-balanced.md) | Medium | `已刷` | 75.2% | 113 | Primary |
| 2116 | [判断一个括号字符串是否有效](../problems/algorithms/2000-2499/2116_check-if-a-parentheses-string-can-be-valid.md) | Medium | `已刷` | 45.6% | 104 | Primary |
| 2185 | [统计包含给定前缀的字符串](../problems/algorithms/2000-2499/2185_counting-words-with-a-given-prefix.md) | Easy | `已刷` | 81.5% | 58 | Primary |
| 2223 | [构造字符串的总得分和](../problems/algorithms/2000-2499/2223_sum-of-scores-of-built-strings.md) | Hard | `已刷` | 47.4% | 57 | Primary |
| 2227 | [加密解密字符串](../problems/algorithms/2000-2499/2227_encrypt-and-decrypt-strings.md) | Hard | `已刷` | 41.7% | 42 | Primary |
| 2261 | [含最多 K 个可整除元素的子数组](../problems/algorithms/2000-2499/2261_k-divisible-elements-subarrays.md) | Medium | `已刷` | 55.6% | 46 | Primary |
| 2267 | [检查是否有合法括号字符串路径](../problems/algorithms/2000-2499/2267_check-if-there-is-a-valid-parentheses-string-path.md) | Hard | `已刷` | 47.6% | 77 | Primary |
| 2301 | [替换字符后匹配](../problems/algorithms/2000-2499/2301_match-substring-after-replacement.md) | Hard | `已刷` | 47.2% | 22 | Primary |
| 2416 | [字符串的前缀分数和](../problems/algorithms/2000-2499/2416_sum-of-prefix-scores-of-strings.md) | Hard | `已刷` | 44.8% | 67 | Primary |
| 2430 | [对字母串可执行的最大删除数](../problems/algorithms/2000-2499/2430_maximum-deletions-on-a-string.md) | Hard | `已刷` | 50.8% | 62 | Primary |
| 2452 | [距离字典两次编辑以内的单词](../problems/algorithms/2000-2499/2452_words-within-two-edits-of-dictionary.md) | Medium | `已刷` | 71.8% | 26 | Primary |
| 2851 | [字符串转换](../problems/algorithms/2500-2999/2851_string-transformation.md) | Hard | `新题2023+` | 45.7% | 33 | Primary |
| 2932 | [找出强数对的最大异或值 I](../problems/algorithms/2500-2999/2932_maximum-strong-pair-xor-i.md) | Easy | `新题2023+` | 76.5% | 11 | Secondary |
| 2935 | [找出强数对的最大异或值 II](../problems/algorithms/2500-2999/2935_maximum-strong-pair-xor-ii.md) | Hard | `新题2023+` | 43.3% | 20 | Secondary |
| 2977 | [转换字符串的最小成本 II](../problems/algorithms/2500-2999/2977_minimum-cost-to-convert-string-ii.md) | Hard | `新题2023+` | 49.1% | 43 | Primary |
| 3006 | [找出数组中的美丽下标 I](../problems/algorithms/3000-3499/3006_find-beautiful-indices-in-the-given-array-i.md) | Medium | `新题2023+` | 45.5% | 7 | Primary |
| 3008 | [找出数组中的美丽下标 II](../problems/algorithms/3000-3499/3008_find-beautiful-indices-in-the-given-array-ii.md) | Hard | `新题2023+` | 32.0% | 13 | Primary |
| 3029 | [将单词恢复初始状态所需的最短时间 I](../problems/algorithms/3000-3499/3029_minimum-time-to-revert-word-to-initial-state-i.md) | Medium | `新题2023+` | 44.4% | 7 | Primary |
| 3031 | [将单词恢复初始状态所需的最短时间 II](../problems/algorithms/3000-3499/3031_minimum-time-to-revert-word-to-initial-state-ii.md) | Hard | `新题2023+` | 42.0% | 19 | Primary |
| 3034 | [匹配模式数组的子数组数目 I](../problems/algorithms/3000-3499/3034_number-of-subarrays-that-match-a-pattern-i.md) | Medium | `新题2023+` | 72.2% | 4 | Primary |
| 3036 | [匹配模式数组的子数组数目 II](../problems/algorithms/3000-3499/3036_number-of-subarrays-that-match-a-pattern-ii.md) | Hard | `新题2023+` | 48.8% | 22 | Primary |
| 3042 | [统计前后缀下标对 I](../problems/algorithms/3000-3499/3042_count-prefix-and-suffix-pairs-i.md) | Easy | `新题2023+` | 70.9% | 11 | Primary |
| 3043 | [最长公共前缀的长度](../problems/algorithms/3000-3499/3043_find-the-length-of-the-longest-common-prefix.md) | Medium | `新题2023+` | 56.0% | 38 | Primary |
| 3045 | [统计前后缀下标对 II](../problems/algorithms/3000-3499/3045_count-prefix-and-suffix-pairs-ii.md) | Hard | `新题2023+` | 35.0% | 27 | Primary |
| 3076 | [数组中的最短非公共子字符串](../problems/algorithms/3000-3499/3076_shortest-uncommon-substring-in-an-array.md) | Medium | `新题2023+` | 51.3% | 9 | Primary |
| 3093 | [最长公共后缀查询](../problems/algorithms/3000-3499/3093_longest-common-suffix-queries.md) | Hard | `新题2023+` | 45.9% | 31 | Primary |
| 3213 | [最小代价构造字符串](../problems/algorithms/3000-3499/3213_construct-string-with-minimum-cost.md) | Hard | `新题2023+` | 25.4% | 22 | Primary |
| 3291 | [形成目标字符串需要的最少字符串数 I](../problems/algorithms/3000-3499/3291_minimum-number-of-valid-strings-to-form-target-i.md) | Medium | `新题2023+` | 39.4% | 48 | Primary |
| 3292 | [形成目标字符串需要的最少字符串数 II](../problems/algorithms/3000-3499/3292_minimum-number-of-valid-strings-to-form-target-ii.md) | Hard | `新题2023+` | 56.8% | 38 | Primary |
| 3303 | [第一个几乎相等子字符串的下标](../problems/algorithms/3000-3499/3303_find-the-occurrence-of-first-almost-equal-substring.md) | Hard | `新题2023+` | 34.2% | 12 | Primary |
| 3407 | [子字符串匹配模式](../problems/algorithms/3000-3499/3407_substring-matching-pattern.md) | Easy | `新题2023+` | 34.0% | 3 | Primary |
| 3455 | [最短匹配子字符串](../problems/algorithms/3000-3499/3455_shortest-matching-substring.md) | Hard | `新题2023+` | 37.8% | 12 | Secondary |
| 3474 | [字典序最小的生成字符串](../problems/algorithms/3000-3499/3474_lexicographically-smallest-generated-string.md) | Hard | `新题2023+` | 48.9% | 25 | Primary |
| 3485 | [删除元素后 K 个字符串的最长公共前缀](../problems/algorithms/3000-3499/3485_longest-common-prefix-of-k-strings-after-removal.md) | Hard | `新题2023+` | 42.1% | 9 | Primary |
| 3529 | [统计水平子串和垂直子串重叠格子的数目](../problems/algorithms/3500-3999/3529_count-cells-in-overlapping-horizontal-and-vertical-substrings.md) | Medium | `新题2023+` | 43.0% | 6 | Primary |
| 3597 | [分割字符串](../problems/algorithms/3500-3999/3597_partition-string.md) | Medium | `新题2023+` | 70.3% | 8 | Primary |
| 3845 | [最大子数组异或值](../problems/algorithms/3500-3999/3845_maximum-subarray-xor-with-bounded-range.md) | Hard | `新题2023+` | 52.6% | 8 | Secondary |
| 3934 | [最短唯一子数组](../problems/algorithms/3500-3999/3934_smallest-unique-subarray.md) | Hard | `新题2023+` | 64.9% | 21 | Primary |
| 4077 | [前缀树中的最小逆序对数目](../problems/algorithms/4000-4499/4077_minimize-inversions-in-a-prefix-tree.md) | Hard | `新题2023+` | 51.3% | 1 | Primary |
| 4105 | [重复字符串匹配 II](../problems/algorithms/4000-4499/4105_repeated-string-match-ii.md) | Hard | `新题2023+` | 47.6% | 0 | Primary |
| 4109 | [统计有效后缀排序的数量 II](../problems/algorithms/4000-4499/4109_count-valid-suffix-sorts-ii.md) | Hard | `新题2023+` | 52.5% | 0 | Secondary |
| LCR 062 | [实现 Trie (前缀树)](../problems/cn_special/LCR/LCR_062_QC3q1f.md) | Medium | `未刷` | 75.0% | 69 | Primary |
| LCR 063 | [单词替换](../problems/cn_special/LCR/LCR_063_UhWRSj.md) | Medium | `未刷` | 71.8% | 53 | Primary |
| LCR 064 | [实现一个魔法字典](../problems/cn_special/LCR/LCR_064_US1pGT.md) | Medium | `未刷` | 61.4% | 55 | Primary |
| LCR 065 | [单词的压缩编码](../problems/cn_special/LCR/LCR_065_iSwD2y.md) | Medium | `未刷` | 63.1% | 52 | Primary |
| LCR 066 | [ 键值映射](../problems/cn_special/LCR/LCR_066_z1R5dt.md) | Medium | `未刷` | 64.8% | 33 | Primary |
| LCR 067 | [数组中两个数的最大异或值](../problems/cn_special/LCR/LCR_067_ms70jA.md) | Medium | `未刷` | 65.2% | 89 | Primary |
| 面试题 01.09 | [字符串轮转](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_01_09_string-rotation-lcci.md) | Easy | `未刷` | 53.6% | 266 | Primary |
| 面试题 04.10 | [检查子树](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_04_10_check-subtree-lcci.md) | Medium | `未刷` | 64.1% | 94 | Secondary |
| 面试题 16.02 | [单词频率](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_16_02_words-frequency-lcci.md) | Medium | `未刷` | 77.6% | 47 | Primary |
| 面试题 17.13 | [恢复空格](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_17_13_re-space-lcci.md) | Medium | `未刷` | 55.8% | 224 | Primary |
| 面试题 17.15 | [最长单词](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_17_15_longest-word-lcci.md) | Medium | `未刷` | 41.0% | 66 | Primary |
| 面试题 17.17 | [多次搜索](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_17_17_multi-search-lcci.md) | Medium | `未刷` | 45.0% | 57 | Secondary |
| 面试题 17.25 | [单词矩阵](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_17_25_word-rectangle-lcci.md) | Hard | `未刷` | 50.7% | 51 | Primary |
