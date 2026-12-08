# D09 — 滚动哈希、周期检测、矩阵递推与数值/概率原语

[Taxonomy index](README.md)

## Domain Engineering Rationale & Project Mapping

用哈希、数论不变量与递推结构减少重复计算，识别周期与重复信号。

- `PPG Periodicity Detection`
- [`Tools/manachers.py`](../../Tools/manachers.py)
- [`Tools/z-Algorithm.py`](../../Tools/z-Algorithm.py)
- `Streaming Clip Deduplication`
- `IMU Orientation Fusion (VQF)`

## Subpattern Summary

| Subpattern | Primary | Secondary | Solved | New & unsolved |
| --- | --- | --- | --- | --- |
| `rolling_hash_periodicity_and_dedup` | 9 | 34 | 19 | 15 |
| `linear_recurrence_and_matrix_exponentiation` | 10 | 0 | 3 | 2 |
| `number_theory_gcd_and_modular_arithmetic` | 90 | 24 | 47 | 55 |
| `combinatorics_and_invariants` | 269 | 299 | 224 | 176 |

## Top 25 Post-2023 Unsolved Gems

248 in this domain (front-end numeric ID > 2750).

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 3336 | [最大公约数相等的子序列数量](../problems/algorithms/3000-3499/3336_find-the-number-of-subsequences-with-equal-gcd.md) | Hard | `新题2023+` | 72.6% | 30 | Primary |
| 3411 | [最长乘积等价子数组](../problems/algorithms/3000-3499/3411_maximum-subarray-with-equal-products.md) | Easy | `新题2023+` | 63.8% | 28 | Secondary |
| 2807 | [在链表中插入最大公约数](../problems/algorithms/2500-2999/2807_insert-greatest-common-divisors-in-linked-list.md) | Medium | `新题2023+` | 89.2% | 76 | Primary |
| 3334 | [数组的最大因子得分](../problems/algorithms/3000-3499/3334_find-the-maximum-factor-score-of-array.md) | Medium | `新题2023+` | 46.9% | 16 | Primary |
| 3115 | [质数的最大距离](../problems/algorithms/3000-3499/3115_maximum-prime-difference.md) | Medium | `新题2023+` | 64.6% | 45 | Primary |
| 3629 | [通过质数传送到达终点的最少跳跃次数](../problems/algorithms/3500-3999/3629_minimum-jumps-to-reach-end-via-prime-teleportation.md) | Medium | `新题2023+` | 38.4% | 28 | Primary |
| 3312 | [查询排序后的最大公约数](../problems/algorithms/3000-3499/3312_sorted-gcd-pair-queries.md) | Hard | `新题2023+` | 57.5% | 26 | Primary |
| 3044 | [出现频率最高的质数](../problems/algorithms/3000-3499/3044_most-frequent-prime.md) | Medium | `新题2023+` | 57.0% | 17 | Primary |
| 3658 | [奇数和与偶数和的最大公约数](../problems/algorithms/3500-3999/3658_gcd-of-odd-and-even-sums.md) | Easy | `新题2023+` | 87.3% | 13 | Primary |
| 3378 | [统计最小公倍数图中的连通块数目](../problems/algorithms/3000-3499/3378_count-connected-components-in-lcm-graph.md) | Hard | `新题2023+` | 42.0% | 10 | Primary |
| 3770 | [可表示为连续质数和的最大质数](../problems/algorithms/3500-3999/3770_largest-prime-from-consecutive-prime-sum.md) | Medium | `新题2023+` | 42.0% | 9 | Primary |
| 3589 | [计数质数间隔平衡子数组](../problems/algorithms/3500-3999/3589_count-prime-gap-balanced-subarrays.md) | Medium | `新题2023+` | 48.6% | 8 | Secondary |
| 3867 | [数对的最大公约数之和](../problems/algorithms/3500-3999/3867_sum-of-gcd-of-formed-pairs.md) | Medium | `新题2023+` | 78.2% | 8 | Primary |
| 3556 | [最大质数子字符串之和](../problems/algorithms/3500-3999/3556_sum-of-largest-prime-substrings.md) | Medium | `新题2023+` | 46.5% | 6 | Primary |
| 3618 | [根据质数下标分割数组](../problems/algorithms/3500-3999/3618_split-array-by-prime-indices.md) | Medium | `新题2023+` | 59.2% | 6 | Primary |
| 3569 | [分割数组后不同质数的最大数目](../problems/algorithms/3500-3999/3569_maximize-count-of-distinct-primes-after-split.md) | Hard | `新题2023+` | 46.6% | 5 | Primary |
| 3591 | [检查元素频次是否为质数](../problems/algorithms/3500-3999/3591_check-if-any-element-has-prime-frequency.md) | Easy | `新题2023+` | 62.1% | 5 | Primary |
| 4035 | [最多有效分割位置 I](../problems/algorithms/4000-4499/4035_maximum-valid-split-positions-i.md) | Medium | `新题2023+` | 65.3% | 1 | Primary |
| 3765 | [完全质数](../problems/algorithms/3500-3999/3765_complete-prime-number.md) | Medium | `新题2023+` | 45.1% | 4 | Primary |
| 3918 | [数与其逆序数之间的质数和](../problems/algorithms/3500-3999/3918_sum-of-primes-between-number-and-its-reverse.md) | Medium | `新题2023+` | 81.3% | 4 | Primary |
| 3896 | [将数组转换为交替质数数组的最少操作次数](../problems/algorithms/3500-3999/3896_minimum-operations-to-transform-array-into-alternating-prime.md) | Medium | `新题2023+` | 53.3% | 3 | Primary |
| 3574 | [最大子数组 GCD 分数](../problems/algorithms/3500-3999/3574_maximize-subarray-gcd-score.md) | Hard | `新题2023+` | 46.6% | 2 | Secondary |
| 4010 | [数对的最大强度](../problems/algorithms/4000-4499/4010_maximize-pair-strength-using-gcd.md) | Easy | `新题2023+` | 56.6% | 2 | Primary |
| 4037 | [最多有效分割位置 II](../problems/algorithms/4000-4499/4037_maximum-valid-split-positions-ii.md) | Hard | `新题2023+` | 48.0% | 0 | Primary |
| 4098 | [最小化 GCD 连通数组的最大值](../problems/algorithms/4000-4499/4098_minimize-the-maximum-value-of-gcd-connected-array.md) | Medium | `新题2023+` | 24.8% | 1 | Primary |

## Canonical Classics

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 204 | [计数质数](../problems/algorithms/0001-0499/0204_count-primes.md) | Medium | `已刷` | 36.8% | 1262 | Primary |
| 1071 | [字符串的最大公因子](../problems/algorithms/1000-1499/1071_greatest-common-divisor-of-strings.md) | Easy | `已刷` | 59.8% | 496 | Primary |
| 1979 | [找出数组的最大公约数](../problems/algorithms/1500-1999/1979_find-greatest-common-divisor-of-array.md) | Easy | `已刷` | 79.5% | 74 | Primary |
| 2197 | [替换数组中的非互质数](../problems/algorithms/2000-2499/2197_replace-non-coprime-numbers-in-array.md) | Hard | `已刷` | 47.7% | 58 | Primary |
| 2447 | [最大公因数等于 K 的子数组数目](../problems/algorithms/2000-2499/2447_number-of-subarrays-with-gcd-equal-to-k.md) | Medium | `已刷` | 46.9% | 52 | Primary |
| 2413 | [最小偶倍数](../problems/algorithms/2000-2499/2413_smallest-even-multiple.md) | Easy | `已刷` | 81.9% | 180 | Primary |
| 1819 | [序列中不同最大公约数的数目](../problems/algorithms/1500-1999/1819_number-of-different-subsequences-gcds.md) | Hard | `已刷` | 63.0% | 176 | Primary |
| 2521 | [数组乘积中的不同质因数数目](../problems/algorithms/2500-2999/2521_distinct-prime-factors-of-product-of-array.md) | Medium | `已刷` | 66.3% | 35 | Primary |
| 2470 | [最小公倍数等于 K 的子数组数目](../problems/algorithms/2000-2499/2470_number-of-subarrays-with-lcm-equal-to-k.md) | Medium | `已刷` | 43.0% | 46 | Primary |
| 2709 | [最大公约数遍历](../problems/algorithms/2500-2999/2709_greatest-common-divisor-traversal.md) | Hard | `已刷` | 29.8% | 43 | Primary |
| 3336 | [最大公约数相等的子序列数量](../problems/algorithms/3000-3499/3336_find-the-number-of-subsequences-with-equal-gcd.md) | Hard | `新题2023+` | 72.6% | 30 | Primary |
| 2761 | [和等于目标值的质数对](../problems/algorithms/2500-2999/2761_prime-pairs-with-target-sum.md) | Medium | `已刷` | 39.4% | 22 | Primary |
| 187 | [重复的DNA序列](../problems/algorithms/0001-0499/0187_repeated-dna-sequences.md) | Medium | `已刷` | 55.7% | 638 | Primary |
| 1044 | [最长重复子串](../problems/algorithms/1000-1499/1044_longest-duplicate-substring.md) | Hard | `已刷` | 35.4% | 442 | Primary |
| 762 | [二进制表示中质数个计算置位](../problems/algorithms/0500-0999/0762_prime-number-of-set-bits-in-binary-representation.md) | Easy | `未刷` | 76.8% | 174 | Primary |
| 1175 | [质数排列](../problems/algorithms/1000-1499/1175_prime-arrangements.md) | Easy | `已刷` | 57.7% | 133 | Primary |
| 2584 | [分割数组使乘积互质](../problems/algorithms/2500-2999/2584_split-the-array-to-make-coprime-products.md) | Hard | `未刷` | 29.2% | 46 | Primary |
| 509 | [斐波那契数](../problems/algorithms/0500-0999/0509_fibonacci-number.md) | Easy | `已刷` | 65.3% | 919 | Primary |
| 866 | [回文质数](../problems/algorithms/0500-0999/0866_prime-palindrome.md) | Medium | `未刷` | 26.4% | 122 | Primary |
| 3411 | [最长乘积等价子数组](../problems/algorithms/3000-3499/3411_maximum-subarray-with-equal-products.md) | Easy | `新题2023+` | 63.8% | 28 | Secondary |
| 2807 | [在链表中插入最大公约数](../problems/algorithms/2500-2999/2807_insert-greatest-common-divisors-in-linked-list.md) | Medium | `新题2023+` | 89.2% | 76 | Primary |
| 1998 | [数组的最大公因数排序](../problems/algorithms/1500-1999/1998_gcd-sort-of-an-array.md) | Hard | `已刷` | 49.6% | 58 | Primary |
| 2614 | [对角线上的质数](../problems/algorithms/2500-2999/2614_prime-in-diagonal.md) | Easy | `已刷` | 45.0% | 50 | Primary |
| 3334 | [数组的最大因子得分](../problems/algorithms/3000-3499/3334_find-the-maximum-factor-score-of-array.md) | Medium | `新题2023+` | 46.9% | 16 | Primary |
| 3115 | [质数的最大距离](../problems/algorithms/3000-3499/3115_maximum-prime-difference.md) | Medium | `新题2023+` | 64.6% | 45 | Primary |

## Complete Problem Index

### rolling_hash_periodicity_and_dedup

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 5 | [最长回文子串](../problems/algorithms/0001-0499/0005_longest-palindromic-substring.md) | Medium | `已刷` | 41.4% | 8220 | Secondary |
| 28 | [找出字符串中第一个匹配项的下标](../problems/algorithms/0001-0499/0028_find-the-index-of-the-first-occurrence-in-a-string.md) | Easy | `已刷` | 45.6% | 2633 | Secondary |
| 187 | [重复的DNA序列](../problems/algorithms/0001-0499/0187_repeated-dna-sequences.md) | Medium | `已刷` | 55.7% | 638 | Primary |
| 214 | [最短回文串](../problems/algorithms/0001-0499/0214_shortest-palindrome.md) | Hard | `已刷` | 41.4% | 651 | Secondary |
| 336 | [回文对](../problems/algorithms/0001-0499/0336_palindrome-pairs.md) | Hard | `已刷` | 38.3% | 435 | Secondary |
| 459 | [重复的子字符串](../problems/algorithms/0001-0499/0459_repeated-substring-pattern.md) | Easy | `已刷` | 52.6% | 1419 | Primary |
| 535 | [TinyURL 的加密与解密](../problems/algorithms/0500-0999/0535_encode-and-decode-tinyurl.md) | Medium | `未刷` | 86.7% | 272 | Secondary |
| 572 | [另一棵树的子树](../problems/algorithms/0500-0999/0572_subtree-of-another-tree.md) | Easy | `未刷` | 49.5% | 1203 | Secondary |
| 686 | [重复叠加字符串匹配](../problems/algorithms/0500-0999/0686_repeated-string-match.md) | Medium | `未刷` | 39.8% | 365 | Secondary |
| 705 | [设计哈希集合](../problems/algorithms/0500-0999/0705_design-hashset.md) | Easy | `未刷` | 65.1% | 378 | Primary |
| 706 | [设计哈希映射](../problems/algorithms/0500-0999/0706_design-hashmap.md) | Easy | `未刷` | 65.1% | 469 | Secondary |
| 718 | [最长重复子数组](../problems/algorithms/0500-0999/0718_maximum-length-of-repeated-subarray.md) | Medium | `未刷` | 57.0% | 1265 | Secondary |
| 828 | [统计子串中的唯一字符](../problems/algorithms/0500-0999/0828_count-unique-characters-of-all-substrings-of-a-given-string.md) | Hard | `未刷` | 68.5% | 399 | Secondary |
| 1044 | [最长重复子串](../problems/algorithms/1000-1499/1044_longest-duplicate-substring.md) | Hard | `已刷` | 35.4% | 442 | Primary |
| 1147 | [段式回文](../problems/algorithms/1000-1499/1147_longest-chunked-palindrome-decomposition.md) | Hard | `已刷` | 58.5% | 165 | Primary |
| 1316 | [不同的循环子字符串](../problems/algorithms/1000-1499/1316_distinct-echo-substrings.md) | Hard | `已刷` | 55.1% | 66 | Primary |
| 1392 | [最长快乐前缀](../problems/algorithms/1000-1499/1392_longest-happy-prefix.md) | Hard | `已刷` | 48.4% | 140 | Secondary |
| 1461 | [检查一个字符串是否包含所有长度为 K 的二进制子串](../problems/algorithms/1000-1499/1461_check-if-a-string-contains-all-binary-codes-of-size-k.md) | Medium | `已刷` | 62.7% | 131 | Secondary |
| 1923 | [最长公共子路径](../problems/algorithms/1500-1999/1923_longest-common-subpath.md) | Hard | `已刷` | 29.5% | 54 | Primary |
| 1948 | [删除系统中的重复文件夹](../problems/algorithms/1500-1999/1948_delete-duplicate-folders-in-system.md) | Hard | `已刷` | 71.6% | 51 | Secondary |
| 1960 | [两个回文子字符串长度的最大乘积](../problems/algorithms/1500-1999/1960_maximum-product-of-the-length-of-two-palindromic-substrings.md) | Hard | `已刷` | 34.9% | 28 | Primary |
| 2156 | [查找给定哈希值的子串](../problems/algorithms/2000-2499/2156_find-substring-with-given-hash-value.md) | Hard | `已刷` | 31.9% | 93 | Primary |
| 2223 | [构造字符串的总得分和](../problems/algorithms/2000-2499/2223_sum-of-scores-of-built-strings.md) | Hard | `已刷` | 47.4% | 57 | Secondary |
| 2261 | [含最多 K 个可整除元素的子数组](../problems/algorithms/2000-2499/2261_k-divisible-elements-subarrays.md) | Medium | `已刷` | 55.6% | 46 | Secondary |
| 2301 | [替换字符后匹配](../problems/algorithms/2000-2499/2301_match-substring-after-replacement.md) | Hard | `已刷` | 47.2% | 22 | Secondary |
| 2430 | [对字母串可执行的最大删除数](../problems/algorithms/2000-2499/2430_maximum-deletions-on-a-string.md) | Hard | `已刷` | 50.8% | 62 | Secondary |
| 3006 | [找出数组中的美丽下标 I](../problems/algorithms/3000-3499/3006_find-beautiful-indices-in-the-given-array-i.md) | Medium | `新题2023+` | 45.5% | 7 | Secondary |
| 3008 | [找出数组中的美丽下标 II](../problems/algorithms/3000-3499/3008_find-beautiful-indices-in-the-given-array-ii.md) | Hard | `新题2023+` | 32.0% | 13 | Secondary |
| 3029 | [将单词恢复初始状态所需的最短时间 I](../problems/algorithms/3000-3499/3029_minimum-time-to-revert-word-to-initial-state-i.md) | Medium | `新题2023+` | 44.4% | 7 | Secondary |
| 3031 | [将单词恢复初始状态所需的最短时间 II](../problems/algorithms/3000-3499/3031_minimum-time-to-revert-word-to-initial-state-ii.md) | Hard | `新题2023+` | 42.0% | 19 | Secondary |
| 3034 | [匹配模式数组的子数组数目 I](../problems/algorithms/3000-3499/3034_number-of-subarrays-that-match-a-pattern-i.md) | Medium | `新题2023+` | 72.2% | 4 | Secondary |
| 3036 | [匹配模式数组的子数组数目 II](../problems/algorithms/3000-3499/3036_number-of-subarrays-that-match-a-pattern-ii.md) | Hard | `新题2023+` | 48.8% | 22 | Secondary |
| 3042 | [统计前后缀下标对 I](../problems/algorithms/3000-3499/3042_count-prefix-and-suffix-pairs-i.md) | Easy | `新题2023+` | 70.9% | 11 | Secondary |
| 3045 | [统计前后缀下标对 II](../problems/algorithms/3000-3499/3045_count-prefix-and-suffix-pairs-ii.md) | Hard | `新题2023+` | 35.0% | 27 | Secondary |
| 3291 | [形成目标字符串需要的最少字符串数 I](../problems/algorithms/3000-3499/3291_minimum-number-of-valid-strings-to-form-target-i.md) | Medium | `新题2023+` | 39.4% | 48 | Secondary |
| 3292 | [形成目标字符串需要的最少字符串数 II](../problems/algorithms/3000-3499/3292_minimum-number-of-valid-strings-to-form-target-ii.md) | Hard | `新题2023+` | 56.8% | 38 | Secondary |
| 3327 | [判断 DFS 字符串是否是回文串](../problems/algorithms/3000-3499/3327_check-if-dfs-strings-are-palindromes.md) | Hard | `新题2023+` | 30.5% | 20 | Secondary |
| 3529 | [统计水平子串和垂直子串重叠格子的数目](../problems/algorithms/3500-3999/3529_count-cells-in-overlapping-horizontal-and-vertical-substrings.md) | Medium | `新题2023+` | 43.0% | 6 | Secondary |
| 3934 | [最短唯一子数组](../problems/algorithms/3500-3999/3934_smallest-unique-subarray.md) | Hard | `新题2023+` | 64.9% | 21 | Secondary |
| 3985 | [回文子数组求和](../problems/algorithms/3500-3999/3985_palindromic-subarray-sum.md) | Hard | `新题2023+` | 59.2% | 3 | Secondary |
| 4109 | [统计有效后缀排序的数量 II](../problems/algorithms/4000-4499/4109_count-valid-suffix-sorts-ii.md) | Hard | `新题2023+` | 52.5% | 0 | Secondary |
| 面试题 04.10 | [检查子树](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_04_10_check-subtree-lcci.md) | Medium | `未刷` | 64.1% | 94 | Secondary |
| 面试题 17.13 | [恢复空格](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_17_13_re-space-lcci.md) | Medium | `未刷` | 55.8% | 224 | Secondary |

### linear_recurrence_and_matrix_exponentiation

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 509 | [斐波那契数](../problems/algorithms/0500-0999/0509_fibonacci-number.md) | Easy | `已刷` | 65.3% | 919 | Primary |
| 640 | [求解方程](../problems/algorithms/0500-0999/0640_solve-the-equation.md) | Medium | `未刷` | 44.5% | 228 | Primary |
| 842 | [将数组拆分成斐波那契序列](../problems/algorithms/0500-0999/0842_split-array-into-fibonacci-sequence.md) | Medium | `未刷` | 48.4% | 312 | Primary |
| 873 | [最长的斐波那契子序列的长度](../problems/algorithms/0500-0999/0873_length-of-longest-fibonacci-subsequence.md) | Medium | `未刷` | 56.2% | 434 | Primary |
| 1137 | [第 N 个泰波那契数](../problems/algorithms/1000-1499/1137_n-th-tribonacci-number.md) | Easy | `已刷` | 60.7% | 367 | Primary |
| 1414 | [和为 K 的最少斐波那契数字数目](../problems/algorithms/1000-1499/1414_find-the-minimum-number-of-fibonacci-numbers-whose-sum-is-k.md) | Medium | `已刷` | 70.6% | 161 | Primary |
| 3708 | [最长斐波那契子数组](../problems/algorithms/3500-3999/3708_longest-fibonacci-subarray.md) | Medium | `新题2023+` | 73.6% | 4 | Primary |
| 4078 | [连续三项斐波那契数之和](../problems/algorithms/4000-4499/4078_three-fibonacci-sum.md) | Easy | `新题2023+` | 69.0% | 2 | Primary |
| LCR 093 | [最长的斐波那契子序列的长度](../problems/cn_special/LCR/LCR_093_Q91FMA.md) | Medium | `未刷` | 56.6% | 95 | Primary |
| LCR 126 | [斐波那契数](../problems/cn_special/LCR/LCR_126_fei-bo-na-qi-shu-lie-lcof.md) | Easy | `未刷` | 35.5% | 560 | Primary |

### number_theory_gcd_and_modular_arithmetic

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 149 | [直线上最多的点数](../problems/algorithms/0001-0499/0149_max-points-on-a-line.md) | Hard | `已刷` | 43.6% | 643 | Secondary |
| 204 | [计数质数](../problems/algorithms/0001-0499/0204_count-primes.md) | Medium | `已刷` | 36.8% | 1262 | Primary |
| 258 | [各位相加](../problems/algorithms/0001-0499/0258_add-digits.md) | Easy | `已刷` | 68.7% | 798 | Primary |
| 365 | [水壶问题](../problems/algorithms/0001-0499/0365_water-and-jug-problem.md) | Medium | `未刷` | 45.7% | 582 | Primary |
| 592 | [分数加减运算](../problems/algorithms/0500-0999/0592_fraction-addition-and-subtraction.md) | Medium | `未刷` | 60.0% | 153 | Primary |
| 762 | [二进制表示中质数个计算置位](../problems/algorithms/0500-0999/0762_prime-number-of-set-bits-in-binary-representation.md) | Easy | `未刷` | 76.8% | 174 | Primary |
| 780 | [到达终点](../problems/algorithms/0500-0999/0780_reaching-points.md) | Hard | `未刷` | 38.2% | 315 | Primary |
| 786 | [第 K 个最小的质数分数](../problems/algorithms/0500-0999/0786_k-th-smallest-prime-fraction.md) | Medium | `未刷` | 67.9% | 317 | Primary |
| 858 | [镜面反射](../problems/algorithms/0500-0999/0858_mirror-reflection.md) | Medium | `未刷` | 59.6% | 108 | Secondary |
| 866 | [回文质数](../problems/algorithms/0500-0999/0866_prime-palindrome.md) | Medium | `未刷` | 26.4% | 122 | Primary |
| 914 | [卡牌分组](../problems/algorithms/0500-0999/0914_x-of-a-kind-in-a-deck-of-cards.md) | Easy | `未刷` | 37.3% | 324 | Primary |
| 952 | [按公因数计算最大组件大小](../problems/algorithms/0500-0999/0952_largest-component-size-by-common-factor.md) | Hard | `未刷` | 52.3% | 225 | Primary |
| 1071 | [字符串的最大公因子](../problems/algorithms/1000-1499/1071_greatest-common-divisor-of-strings.md) | Easy | `已刷` | 59.8% | 496 | Primary |
| 1175 | [质数排列](../problems/algorithms/1000-1499/1175_prime-arrangements.md) | Easy | `已刷` | 57.7% | 133 | Primary |
| 1250 | [检查「好数组」](../problems/algorithms/1000-1499/1250_check-if-it-is-a-good-array.md) | Hard | `已刷` | 70.8% | 146 | Primary |
| 1362 | [最接近的因数](../problems/algorithms/1000-1499/1362_closest-divisors.md) | Medium | `已刷` | 58.3% | 37 | Primary |
| 1390 | [四因数](../problems/algorithms/1000-1499/1390_four-divisors.md) | Medium | `已刷` | 50.8% | 69 | Primary |
| 1447 | [最简分数](../problems/algorithms/1000-1499/1447_simplified-fractions.md) | Medium | `已刷` | 68.0% | 103 | Primary |
| 1492 | [n 的第 k 个因子](../problems/algorithms/1000-1499/1492_the-kth-factor-of-n.md) | Medium | `已刷` | 65.3% | 68 | Primary |
| 1620 | [网络信号最好的坐标](../problems/algorithms/1500-1999/1620_coordinate-with-maximum-network-quality.md) | Medium | `已刷` | 46.0% | 101 | Primary |
| 1622 | [奇妙序列](../problems/algorithms/1500-1999/1622_fancy-sequence.md) | Hard | `已刷` | 29.7% | 117 | Secondary |
| 1627 | [带阈值的图连通性](../problems/algorithms/1500-1999/1627_graph-connectivity-with-threshold.md) | Hard | `已刷` | 47.2% | 50 | Primary |
| 1735 | [生成乘积数组的方案数](../problems/algorithms/1500-1999/1735_count-ways-to-make-array-with-product.md) | Hard | `已刷` | 57.2% | 57 | Primary |
| 1766 | [互质树](../problems/algorithms/1500-1999/1766_tree-of-coprimes.md) | Hard | `已刷` | 51.1% | 76 | Primary |
| 1799 | [N 次操作后的最大分数和](../problems/algorithms/1500-1999/1799_maximize-score-after-n-operations.md) | Hard | `已刷` | 66.5% | 125 | Primary |
| 1808 | [好因子的最大数目](../problems/algorithms/1500-1999/1808_maximize-number-of-nice-divisors.md) | Hard | `已刷` | 31.2% | 49 | Primary |
| 1819 | [序列中不同最大公约数的数目](../problems/algorithms/1500-1999/1819_number-of-different-subsequences-gcds.md) | Hard | `已刷` | 63.0% | 176 | Primary |
| 1952 | [三除数](../problems/algorithms/1500-1999/1952_three-divisors.md) | Easy | `已刷` | 56.8% | 38 | Primary |
| 1979 | [找出数组的最大公约数](../problems/algorithms/1500-1999/1979_find-greatest-common-divisor-of-array.md) | Easy | `已刷` | 79.5% | 74 | Primary |
| 1994 | [好子集的数目](../problems/algorithms/1500-1999/1994_the-number-of-good-subsets.md) | Hard | `已刷` | 55.1% | 161 | Secondary |
| 1998 | [数组的最大公因数排序](../problems/algorithms/1500-1999/1998_gcd-sort-of-an-array.md) | Hard | `已刷` | 49.6% | 58 | Primary |
| 2001 | [可互换矩形的组数](../problems/algorithms/2000-2499/2001_number-of-pairs-of-interchangeable-rectangles.md) | Medium | `已刷` | 53.3% | 53 | Primary |
| 2117 | [一个区间内所有数乘积的缩写](../problems/algorithms/2000-2499/2117_abbreviating-the-product-of-a-range.md) | Hard | `已刷` | 30.0% | 12 | Secondary |
| 2183 | [统计可以被 K 整除的下标对数目](../problems/algorithms/2000-2499/2183_count-array-pairs-divisible-by-k.md) | Hard | `已刷` | 32.0% | 72 | Primary |
| 2197 | [替换数组中的非互质数](../problems/algorithms/2000-2499/2197_replace-non-coprime-numbers-in-array.md) | Hard | `已刷` | 47.7% | 58 | Primary |
| 2280 | [表示一个折线图的最少线段数](../problems/algorithms/2000-2499/2280_minimum-lines-to-represent-a-line-chart.md) | Medium | `已刷` | 25.1% | 32 | Secondary |
| 2318 | [不同骰子序列的数目](../problems/algorithms/2000-2499/2318_number-of-distinct-roll-sequences.md) | Hard | `已刷` | 59.0% | 28 | Secondary |
| 2344 | [使数组可以被整除的最少删除次数](../problems/algorithms/2000-2499/2344_minimum-deletions-to-make-array-divisible.md) | Hard | `已刷` | 55.5% | 28 | Primary |
| 2354 | [优质数对的数目](../problems/algorithms/2000-2499/2354_number-of-excellent-pairs.md) | Hard | `已刷` | 48.2% | 50 | Secondary |
| 2413 | [最小偶倍数](../problems/algorithms/2000-2499/2413_smallest-even-multiple.md) | Easy | `已刷` | 81.9% | 180 | Primary |
| 2427 | [公因子的数目](../problems/algorithms/2000-2499/2427_number-of-common-factors.md) | Easy | `已刷` | 78.8% | 76 | Primary |
| 2447 | [最大公因数等于 K 的子数组数目](../problems/algorithms/2000-2499/2447_number-of-subarrays-with-gcd-equal-to-k.md) | Medium | `已刷` | 46.9% | 52 | Primary |
| 2470 | [最小公倍数等于 K 的子数组数目](../problems/algorithms/2000-2499/2470_number-of-subarrays-with-lcm-equal-to-k.md) | Medium | `已刷` | 43.0% | 46 | Primary |
| 2478 | [完美分割的方案数](../problems/algorithms/2000-2499/2478_number-of-beautiful-partitions.md) | Hard | `已刷` | 41.7% | 41 | Secondary |
| 2507 | [使用质因数之和替换后可以取到的最小值](../problems/algorithms/2500-2999/2507_smallest-value-after-replacing-with-sum-of-prime-factors.md) | Medium | `已刷` | 53.0% | 29 | Primary |
| 2521 | [数组乘积中的不同质因数数目](../problems/algorithms/2500-2999/2521_distinct-prime-factors-of-product-of-array.md) | Medium | `已刷` | 66.3% | 35 | Primary |
| 2523 | [范围内最接近的两个质数](../problems/algorithms/2500-2999/2523_closest-prime-numbers-in-range.md) | Medium | `已刷` | 45.1% | 33 | Primary |
| 2543 | [判断一个点是否可以到达](../problems/algorithms/2500-2999/2543_check-if-point-is-reachable.md) | Hard | `已刷` | 50.4% | 34 | Primary |
| 2572 | [无平方子集计数](../problems/algorithms/2500-2999/2572_count-the-number-of-square-free-subsets.md) | Medium | `已刷` | 33.6% | 49 | Secondary |
| 2584 | [分割数组使乘积互质](../problems/algorithms/2500-2999/2584_split-the-array-to-make-coprime-products.md) | Hard | `未刷` | 29.2% | 46 | Primary |
| 2601 | [质数减法运算](../problems/algorithms/2500-2999/2601_prime-subtraction-operation.md) | Medium | `已刷` | 42.7% | 35 | Primary |
| 2607 | [使子数组元素和相等](../problems/algorithms/2500-2999/2607_make-k-subarray-sums-equal.md) | Medium | `已刷` | 43.4% | 43 | Primary |
| 2614 | [对角线上的质数](../problems/algorithms/2500-2999/2614_prime-in-diagonal.md) | Easy | `已刷` | 45.0% | 50 | Primary |
| 2654 | [使数组所有元素变成 1 的最少操作次数](../problems/algorithms/2500-2999/2654_minimum-number-of-operations-to-make-all-array-elements-equal-to-1.md) | Medium | `已刷` | 52.2% | 65 | Primary |
| 2709 | [最大公约数遍历](../problems/algorithms/2500-2999/2709_greatest-common-divisor-traversal.md) | Hard | `已刷` | 29.8% | 43 | Primary |
| 2748 | [美丽下标对的数目](../problems/algorithms/2500-2999/2748_number-of-beautiful-pairs.md) | Easy | `已刷` | 66.2% | 65 | Primary |
| 2761 | [和等于目标值的质数对](../problems/algorithms/2500-2999/2761_prime-pairs-with-target-sum.md) | Medium | `已刷` | 39.4% | 22 | Primary |
| 2807 | [在链表中插入最大公约数](../problems/algorithms/2500-2999/2807_insert-greatest-common-divisors-in-linked-list.md) | Medium | `新题2023+` | 89.2% | 76 | Primary |
| 2818 | [操作使得分最大](../problems/algorithms/2500-2999/2818_apply-operations-to-maximize-score.md) | Hard | `新题2023+` | 46.3% | 51 | Primary |
| 2862 | [完全子集的最大元素和](../problems/algorithms/2500-2999/2862_maximum-element-sum-of-a-complete-subset-of-indices.md) | Hard | `新题2023+` | 53.1% | 24 | Primary |
| 2867 | [统计树中的合法路径数目](../problems/algorithms/2500-2999/2867_count-valid-paths-in-a-tree.md) | Hard | `新题2023+` | 50.0% | 84 | Secondary |
| 2947 | [统计美丽子字符串 I](../problems/algorithms/2500-2999/2947_count-beautiful-substrings-i.md) | Medium | `新题2023+` | 60.6% | 10 | Secondary |
| 2949 | [统计美丽子字符串 II](../problems/algorithms/2500-2999/2949_count-beautiful-substrings-ii.md) | Hard | `新题2023+` | 37.0% | 26 | Secondary |
| 3012 | [通过操作使数组长度最小](../problems/algorithms/3000-3499/3012_minimize-length-of-array-using-operations.md) | Medium | `新题2023+` | 33.7% | 20 | Primary |
| 3044 | [出现频率最高的质数](../problems/algorithms/3000-3499/3044_most-frequent-prime.md) | Medium | `新题2023+` | 57.0% | 17 | Primary |
| 3115 | [质数的最大距离](../problems/algorithms/3000-3499/3115_maximum-prime-difference.md) | Medium | `新题2023+` | 64.6% | 45 | Primary |
| 3162 | [优质数对的总数 I](../problems/algorithms/3000-3499/3162_find-the-number-of-good-pairs-i.md) | Easy | `新题2023+` | 86.4% | 26 | Primary |
| 3164 | [优质数对的总数 II](../problems/algorithms/3000-3499/3164_find-the-number-of-good-pairs-ii.md) | Medium | `新题2023+` | 39.0% | 56 | Primary |
| 3233 | [统计不是特殊数字的数字数量](../problems/algorithms/3000-3499/3233_find-the-count-of-numbers-which-are-not-special.md) | Medium | `新题2023+` | 41.6% | 53 | Primary |
| 3260 | [找出最大的 N 位 K 回文数](../problems/algorithms/3000-3499/3260_find-the-largest-palindrome-divisible-by-k.md) | Hard | `新题2023+` | 30.4% | 12 | Primary |
| 3312 | [查询排序后的最大公约数](../problems/algorithms/3000-3499/3312_sorted-gcd-pair-queries.md) | Hard | `新题2023+` | 57.5% | 26 | Primary |
| 3314 | [构造最小位运算数组 I](../problems/algorithms/3000-3499/3314_construct-the-minimum-bitwise-array-i.md) | Easy | `新题2023+` | 86.9% | 21 | Secondary |
| 3315 | [构造最小位运算数组 II](../problems/algorithms/3000-3499/3315_construct-the-minimum-bitwise-array-ii.md) | Medium | `新题2023+` | 77.3% | 26 | Secondary |
| 3326 | [使数组非递减的最少除法操作次数](../problems/algorithms/3000-3499/3326_minimum-division-operations-to-make-array-non-decreasing.md) | Medium | `新题2023+` | 32.7% | 18 | Primary |
| 3334 | [数组的最大因子得分](../problems/algorithms/3000-3499/3334_find-the-maximum-factor-score-of-array.md) | Medium | `新题2023+` | 46.9% | 16 | Primary |
| 3336 | [最大公约数相等的子序列数量](../problems/algorithms/3000-3499/3336_find-the-number-of-subsequences-with-equal-gcd.md) | Hard | `新题2023+` | 72.6% | 30 | Primary |
| 3348 | [最小可整除数位乘积 II](../problems/algorithms/3000-3499/3348_smallest-divisible-digit-product-ii.md) | Hard | `新题2023+` | 45.7% | 20 | Primary |
| 3377 | [使两个整数相等的数位操作](../problems/algorithms/3000-3499/3377_digit-operations-to-make-two-integers-equal.md) | Medium | `新题2023+` | 40.0% | 12 | Primary |
| 3378 | [统计最小公倍数图中的连通块数目](../problems/algorithms/3000-3499/3378_count-connected-components-in-lcm-graph.md) | Hard | `新题2023+` | 42.0% | 10 | Primary |
| 3411 | [最长乘积等价子数组](../problems/algorithms/3000-3499/3411_maximum-subarray-with-equal-products.md) | Easy | `新题2023+` | 63.8% | 28 | Secondary |
| 3444 | [使数组包含目标值倍数的最少增量](../problems/algorithms/3000-3499/3444_minimum-increments-for-target-multiples-in-an-array.md) | Hard | `新题2023+` | 46.1% | 8 | Secondary |
| 3556 | [最大质数子字符串之和](../problems/algorithms/3500-3999/3556_sum-of-largest-prime-substrings.md) | Medium | `新题2023+` | 46.5% | 6 | Primary |
| 3569 | [分割数组后不同质数的最大数目](../problems/algorithms/3500-3999/3569_maximize-count-of-distinct-primes-after-split.md) | Hard | `新题2023+` | 46.6% | 5 | Primary |
| 3574 | [最大子数组 GCD 分数](../problems/algorithms/3500-3999/3574_maximize-subarray-gcd-score.md) | Hard | `新题2023+` | 46.6% | 2 | Secondary |
| 3589 | [计数质数间隔平衡子数组](../problems/algorithms/3500-3999/3589_count-prime-gap-balanced-subarrays.md) | Medium | `新题2023+` | 48.6% | 8 | Secondary |
| 3591 | [检查元素频次是否为质数](../problems/algorithms/3500-3999/3591_check-if-any-element-has-prime-frequency.md) | Easy | `新题2023+` | 62.1% | 5 | Primary |
| 3605 | [数组的最小稳定性因子](../problems/algorithms/3500-3999/3605_minimum-stability-factor-of-array.md) | Hard | `新题2023+` | 45.0% | 2 | Secondary |
| 3618 | [根据质数下标分割数组](../problems/algorithms/3500-3999/3618_split-array-by-prime-indices.md) | Medium | `新题2023+` | 59.2% | 6 | Primary |
| 3629 | [通过质数传送到达终点的最少跳跃次数](../problems/algorithms/3500-3999/3629_minimum-jumps-to-reach-end-via-prime-teleportation.md) | Medium | `新题2023+` | 38.4% | 28 | Primary |
| 3658 | [奇数和与偶数和的最大公约数](../problems/algorithms/3500-3999/3658_gcd-of-odd-and-even-sums.md) | Easy | `新题2023+` | 87.3% | 13 | Primary |
| 3669 | [K 因数分解](../problems/algorithms/3500-3999/3669_balanced-k-factor-decomposition.md) | Medium | `新题2023+` | 42.5% | 10 | Primary |
| 3671 | [子序列美丽值求和](../problems/algorithms/3500-3999/3671_sum-of-beautiful-subsequences.md) | Hard | `新题2023+` | 43.3% | 6 | Primary |
| 3715 | [完全平方数的祖先个数总和](../problems/algorithms/3500-3999/3715_sum-of-perfect-square-ancestors.md) | Hard | `新题2023+` | 54.1% | 15 | Secondary |
| 3725 | [统计每一行选择互质整数的方案数](../problems/algorithms/3500-3999/3725_count-ways-to-choose-coprime-integers-from-rows.md) | Hard | `新题2023+` | 58.0% | 5 | Primary |
| 3765 | [完全质数](../problems/algorithms/3500-3999/3765_complete-prime-number.md) | Medium | `新题2023+` | 45.1% | 4 | Primary |
| 3770 | [可表示为连续质数和的最大质数](../problems/algorithms/3500-3999/3770_largest-prime-from-consecutive-prime-sum.md) | Medium | `新题2023+` | 42.0% | 9 | Primary |
| 3850 | [统计结果等于 K 的序列数目](../problems/algorithms/3500-3999/3850_count-sequences-to-k.md) | Hard | `新题2023+` | 53.1% | 6 | Primary |
| 3867 | [数对的最大公约数之和](../problems/algorithms/3500-3999/3867_sum-of-gcd-of-formed-pairs.md) | Medium | `新题2023+` | 78.2% | 8 | Primary |
| 3896 | [将数组转换为交替质数数组的最少操作次数](../problems/algorithms/3500-3999/3896_minimum-operations-to-transform-array-into-alternating-prime.md) | Medium | `新题2023+` | 53.3% | 3 | Primary |
| 3901 | [好子序列查询](../problems/algorithms/3500-3999/3901_good-subsequence-queries.md) | Hard | `新题2023+` | 41.1% | 5 | Primary |
| 3918 | [数与其逆序数之间的质数和](../problems/algorithms/3500-3999/3918_sum-of-primes-between-number-and-its-reverse.md) | Medium | `新题2023+` | 81.3% | 4 | Primary |
| 3927 | [可整除替换后的数组最小元素和](../problems/algorithms/3500-3999/3927_minimize-array-sum-using-divisible-replacements.md) | Medium | `新题2023+` | 42.1% | 4 | Primary |
| 3953 | [互质元素的最大得分](../problems/algorithms/3500-3999/3953_maximum-score-with-co-prime-element.md) | Hard | `新题2023+` | 37.9% | 2 | Primary |
| 3984 | [可整除游戏](../problems/algorithms/3500-3999/3984_divisible-game.md) | Medium | `新题2023+` | 49.6% | 7 | Primary |
| 4010 | [数对的最大强度](../problems/algorithms/4000-4499/4010_maximize-pair-strength-using-gcd.md) | Easy | `新题2023+` | 56.6% | 2 | Primary |
| 4032 | [至多 K 个不同质因数集合的最长子数组](../problems/algorithms/4000-4499/4032_longest-subarray-with-at-most-k-distinct-prime-factors.md) | Medium | `新题2023+` | 57.2% | 8 | Secondary |
| 4035 | [最多有效分割位置 I](../problems/algorithms/4000-4499/4035_maximum-valid-split-positions-i.md) | Medium | `新题2023+` | 65.3% | 1 | Primary |
| 4037 | [最多有效分割位置 II](../problems/algorithms/4000-4499/4037_maximum-valid-split-positions-ii.md) | Hard | `新题2023+` | 48.0% | 0 | Primary |
| 4079 | [选择质数子集 I](../problems/algorithms/4000-4499/4079_prime-subset-selection-i.md) | Medium | `新题2023+` | 49.4% | 0 | Primary |
| 4081 | [选择质数子集 II](../problems/algorithms/4000-4499/4081_prime-subset-selection-ii.md) | Hard | `新题2023+` | 54.1% | 2 | Primary |
| 4098 | [最小化 GCD 连通数组的最大值](../problems/algorithms/4000-4499/4098_minimize-the-maximum-value-of-gcd-connected-array.md) | Medium | `新题2023+` | 24.8% | 1 | Primary |
| 4105 | [重复字符串匹配 II](../problems/algorithms/4000-4499/4105_repeated-string-match-ii.md) | Hard | `新题2023+` | 47.6% | 0 | Secondary |
| LCP 02 | [分式化简](../problems/cn_special/LCP/LCP_02_deep-dark-fraction.md) | Easy | `未刷` | 70.5% | 137 | Primary |
| LCP 14 | [切分数组](../problems/cn_special/LCP/LCP_14_qie-fen-shu-zu.md) | Hard | `未刷` | 26.7% | 66 | Secondary |

### combinatorics_and_invariants

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 2 | [两数相加](../problems/algorithms/0001-0499/0002_add-two-numbers.md) | Medium | `已刷` | 47.4% | 12189 | Primary |
| 7 | [整数反转](../problems/algorithms/0001-0499/0007_reverse-integer.md) | Medium | `已刷` | 35.7% | 4202 | Primary |
| 9 | [回文数](../problems/algorithms/0001-0499/0009_palindrome-number.md) | Easy | `已刷` | 56.2% | 3228 | Primary |
| 12 | [整数转罗马数字](../problems/algorithms/0001-0499/0012_integer-to-roman.md) | Medium | `已刷` | 69.5% | 1498 | Primary |
| 13 | [罗马数字转整数](../problems/algorithms/0001-0499/0013_roman-to-integer.md) | Easy | `已刷` | 64.3% | 3181 | Primary |
| 29 | [两数相除](../problems/algorithms/0001-0499/0029_divide-two-integers.md) | Medium | `已刷` | 22.6% | 1360 | Secondary |
| 43 | [字符串相乘](../problems/algorithms/0001-0499/0043_multiply-strings.md) | Medium | `已刷` | 45.1% | 1513 | Primary |
| 48 | [旋转图像](../problems/algorithms/0001-0499/0048_rotate-image.md) | Medium | `已刷` | 79.6% | 2323 | Secondary |
| 50 | [Pow(x, n)](../problems/algorithms/0001-0499/0050_powx-n.md) | Medium | `已刷` | 39.2% | 1566 | Primary |
| 60 | [排列序列](../problems/algorithms/0001-0499/0060_permutation-sequence.md) | Hard | `已刷` | 54.9% | 908 | Primary |
| 62 | [不同路径](../problems/algorithms/0001-0499/0062_unique-paths.md) | Medium | `已刷` | 70.6% | 2405 | Primary |
| 66 | [加一](../problems/algorithms/0001-0499/0066_plus-one.md) | Easy | `已刷` | 47.7% | 1630 | Primary |
| 67 | [二进制求和](../problems/algorithms/0001-0499/0067_add-binary.md) | Medium | `已刷` | 54.6% | 1412 | Secondary |
| 69 | [x 的平方根 ](../problems/algorithms/0001-0499/0069_sqrtx.md) | Easy | `已刷` | 39.0% | 1800 | Secondary |
| 70 | [爬楼梯](../problems/algorithms/0001-0499/0070_climbing-stairs.md) | Easy | `已刷` | 55.9% | 4160 | Primary |
| 89 | [格雷编码](../problems/algorithms/0001-0499/0089_gray-code.md) | Medium | `已刷` | 75.3% | 731 | Secondary |
| 96 | [不同的二叉搜索树](../problems/algorithms/0001-0499/0096_unique-binary-search-trees.md) | Medium | `已刷` | 71.4% | 2755 | Secondary |
| 150 | [逆波兰表达式求值](../problems/algorithms/0001-0499/0150_evaluate-reverse-polish-notation.md) | Medium | `已刷` | 57.4% | 1125 | Secondary |
| 166 | [分数到小数](../problems/algorithms/0001-0499/0166_fraction-to-recurring-decimal.md) | Medium | `已刷` | 34.7% | 562 | Primary |
| 168 | [Excel 表列名称](../problems/algorithms/0001-0499/0168_excel-sheet-column-title.md) | Easy | `已刷` | 46.3% | 758 | Primary |
| 171 | [Excel 表列序号](../problems/algorithms/0001-0499/0171_excel-sheet-column-number.md) | Easy | `已刷` | 72.0% | 446 | Primary |
| 172 | [阶乘后的零](../problems/algorithms/0001-0499/0172_factorial-trailing-zeroes.md) | Medium | `已刷` | 51.4% | 928 | Primary |
| 189 | [轮转数组](../problems/algorithms/0001-0499/0189_rotate-array.md) | Medium | `已刷` | 48.9% | 2644 | Primary |
| 202 | [快乐数](../problems/algorithms/0001-0499/0202_happy-number.md) | Easy | `已刷` | 66.1% | 1837 | Primary |
| 223 | [矩形面积](../problems/algorithms/0001-0499/0223_rectangle-area.md) | Medium | `已刷` | 54.8% | 279 | Secondary |
| 224 | [基本计算器](../problems/algorithms/0001-0499/0224_basic-calculator.md) | Hard | `已刷` | 43.9% | 1223 | Primary |
| 227 | [基本计算器 II](../problems/algorithms/0001-0499/0227_basic-calculator-ii.md) | Medium | `已刷` | 46.5% | 902 | Secondary |
| 231 | [2 的幂](../problems/algorithms/0001-0499/0231_power-of-two.md) | Easy | `已刷` | 49.8% | 829 | Secondary |
| 233 | [数字 1 的个数](../problems/algorithms/0001-0499/0233_number-of-digit-one.md) | Hard | `已刷` | 50.0% | 641 | Secondary |
| 241 | [为运算表达式设计优先级](../problems/algorithms/0001-0499/0241_different-ways-to-add-parentheses.md) | Medium | `未刷` | 75.3% | 953 | Secondary |
| 263 | [丑数](../problems/algorithms/0001-0499/0263_ugly-number.md) | Easy | `已刷` | 50.2% | 538 | Primary |
| 264 | [丑数 II](../problems/algorithms/0001-0499/0264_ugly-number-ii.md) | Medium | `已刷` | 58.2% | 1318 | Secondary |
| 268 | [丢失的数字](../problems/algorithms/0001-0499/0268_missing-number.md) | Easy | `已刷` | 68.2% | 930 | Secondary |
| 273 | [整数转换英文表示](../problems/algorithms/0001-0499/0273_integer-to-english-words.md) | Hard | `已刷` | 37.3% | 352 | Primary |
| 279 | [完全平方数](../problems/algorithms/0001-0499/0279_perfect-squares.md) | Medium | `已刷` | 68.2% | 2410 | Secondary |
| 282 | [给表达式添加运算符](../problems/algorithms/0001-0499/0282_expression-add-operators.md) | Hard | `已刷` | 47.3% | 517 | Primary |
| 292 | [Nim 游戏](../problems/algorithms/0001-0499/0292_nim-game.md) | Easy | `已刷` | 70.7% | 813 | Secondary |
| 313 | [超级丑数](../problems/algorithms/0001-0499/0313_super-ugly-number.md) | Medium | `未刷` | 54.7% | 445 | Secondary |
| 319 | [灯泡开关](../problems/algorithms/0001-0499/0319_bulb-switcher.md) | Medium | `未刷` | 58.2% | 411 | Primary |
| 326 | [3 的幂](../problems/algorithms/0001-0499/0326_power-of-three.md) | Easy | `已刷` | 54.4% | 395 | Primary |
| 335 | [路径交叉](../problems/algorithms/0001-0499/0335_self-crossing.md) | Hard | `已刷` | 42.7% | 187 | Secondary |
| 342 | [4的幂](../problems/algorithms/0001-0499/0342_power-of-four.md) | Easy | `已刷` | 54.1% | 427 | Secondary |
| 343 | [整数拆分](../problems/algorithms/0001-0499/0343_integer-break.md) | Medium | `未刷` | 65.1% | 1567 | Secondary |
| 357 | [统计各位数字都不同的数字个数](../problems/algorithms/0001-0499/0357_count-numbers-with-unique-digits.md) | Medium | `未刷` | 61.0% | 378 | Secondary |
| 367 | [有效的完全平方数](../problems/algorithms/0001-0499/0367_valid-perfect-square.md) | Easy | `已刷` | 45.5% | 638 | Secondary |
| 368 | [最大整除子集](../problems/algorithms/0001-0499/0368_largest-divisible-subset.md) | Medium | `未刷` | 47.5% | 662 | Secondary |
| 371 | [两整数之和](../problems/algorithms/0001-0499/0371_sum-of-two-integers.md) | Medium | `已刷` | 63.3% | 791 | Secondary |
| 372 | [超级次方](../problems/algorithms/0001-0499/0372_super-pow.md) | Medium | `未刷` | 56.1% | 364 | Primary |
| 375 | [猜数字大小 II](../problems/algorithms/0001-0499/0375_guess-number-higher-or-lower-ii.md) | Medium | `未刷` | 64.3% | 661 | Primary |
| 380 | [O(1) 时间插入、删除和获取随机元素](../problems/algorithms/0001-0499/0380_insert-delete-getrandom-o1.md) | Medium | `未刷` | 53.0% | 1032 | Secondary |
| 381 | [O(1) 时间插入、删除和获取随机元素 - 允许重复](../problems/algorithms/0001-0499/0381_insert-delete-getrandom-o1-duplicates-allowed.md) | Hard | `未刷` | 41.7% | 300 | Secondary |
| 382 | [链表随机节点](../problems/algorithms/0001-0499/0382_linked-list-random-node.md) | Medium | `未刷` | 72.7% | 390 | Secondary |
| 384 | [打乱数组](../problems/algorithms/0001-0499/0384_shuffle-an-array.md) | Medium | `未刷` | 62.6% | 376 | Secondary |
| 390 | [消除游戏](../problems/algorithms/0001-0499/0390_elimination-game.md) | Medium | `未刷` | 58.6% | 360 | Primary |
| 391 | [完美矩形](../problems/algorithms/0001-0499/0391_perfect-rectangle.md) | Hard | `未刷` | 46.3% | 284 | Secondary |
| 396 | [旋转函数](../problems/algorithms/0001-0499/0396_rotate-function.md) | Medium | `未刷` | 54.3% | 325 | Secondary |
| 398 | [随机数索引](../problems/algorithms/0001-0499/0398_random-pick-index.md) | Medium | `未刷` | 68.0% | 297 | Secondary |
| 400 | [第 N 位数字](../problems/algorithms/0001-0499/0400_nth-digit.md) | Medium | `已刷` | 45.9% | 449 | Secondary |
| 405 | [数字转换为十六进制数](../problems/algorithms/0001-0499/0405_convert-a-number-to-hexadecimal.md) | Easy | `已刷` | 55.1% | 332 | Secondary |
| 412 | [Fizz Buzz](../problems/algorithms/0001-0499/0412_fizz-buzz.md) | Easy | `已刷` | 70.2% | 371 | Primary |
| 415 | [字符串相加](../problems/algorithms/0001-0499/0415_add-strings.md) | Easy | `已刷` | 55.2% | 928 | Primary |
| 423 | [从英文中重建数字](../problems/algorithms/0001-0499/0423_reconstruct-original-digits-from-english.md) | Medium | `未刷` | 60.6% | 229 | Primary |
| 441 | [排列硬币](../problems/algorithms/0001-0499/0441_arranging-coins.md) | Easy | `已刷` | 45.1% | 332 | Secondary |
| 445 | [两数相加 II](../problems/algorithms/0001-0499/0445_add-two-numbers-ii.md) | Medium | `未刷` | 62.1% | 815 | Primary |
| 447 | [回旋镖的数量](../problems/algorithms/0001-0499/0447_number-of-boomerangs.md) | Medium | `已刷` | 68.8% | 341 | Primary |
| 453 | [最小操作次数使数组元素相等](../problems/algorithms/0001-0499/0453_minimum-moves-to-equal-array-elements.md) | Medium | `已刷` | 62.4% | 635 | Primary |
| 458 | [可怜的小猪](../problems/algorithms/0001-0499/0458_poor-pigs.md) | Hard | `未刷` | 64.2% | 450 | Secondary |
| 462 | [最小操作次数使数组元素相等 II](../problems/algorithms/0001-0499/0462_minimum-moves-to-equal-array-elements-ii.md) | Medium | `已刷` | 63.7% | 348 | Primary |
| 464 | [我能赢吗](../problems/algorithms/0001-0499/0464_can-i-win.md) | Medium | `未刷` | 40.9% | 596 | Secondary |
| 470 | [用 Rand7() 实现 Rand10()](../problems/algorithms/0001-0499/0470_implement-rand10-using-rand7.md) | Medium | `未刷` | 55.9% | 533 | Secondary |
| 477 | [汉明距离总和](../problems/algorithms/0001-0499/0477_total-hamming-distance.md) | Medium | `未刷` | 61.7% | 325 | Secondary |
| 478 | [在圆内随机生成点](../problems/algorithms/0001-0499/0478_generate-random-point-in-a-circle.md) | Medium | `未刷` | 49.0% | 179 | Secondary |
| 479 | [最大回文数乘积](../problems/algorithms/0001-0499/0479_largest-palindrome-product.md) | Hard | `未刷` | 60.4% | 151 | Primary |
| 483 | [最小好进制](../problems/algorithms/0001-0499/0483_smallest-good-base.md) | Hard | `未刷` | 58.7% | 175 | Secondary |
| 486 | [预测赢家](../problems/algorithms/0001-0499/0486_predict-the-winner.md) | Medium | `未刷` | 60.5% | 803 | Primary |
| 492 | [构造矩形](../problems/algorithms/0001-0499/0492_construct-the-rectangle.md) | Easy | `已刷` | 62.9% | 152 | Primary |
| 504 | [七进制数](../problems/algorithms/0500-0999/0504_base-7.md) | Easy | `已刷` | 52.1% | 240 | Primary |
| 507 | [完美数](../problems/algorithms/0500-0999/0507_perfect-number.md) | Easy | `已刷` | 49.5% | 218 | Primary |
| 519 | [随机翻转矩阵](../problems/algorithms/0500-0999/0519_random-flip-matrix.md) | Medium | `未刷` | 46.7% | 165 | Secondary |
| 523 | [连续的子数组和](../problems/algorithms/0500-0999/0523_continuous-subarray-sum.md) | Medium | `未刷` | 30.0% | 669 | Secondary |
| 528 | [按权重随机选择](../problems/algorithms/0500-0999/0528_random-pick-with-weight.md) | Medium | `未刷` | 50.2% | 369 | Secondary |
| 537 | [复数乘法](../problems/algorithms/0500-0999/0537_complex-number-multiplication.md) | Medium | `未刷` | 74.1% | 169 | Primary |
| 539 | [最小时间差](../problems/algorithms/0500-0999/0539_minimum-time-difference.md) | Medium | `未刷` | 65.5% | 274 | Secondary |
| 553 | [最优除法](../problems/algorithms/0500-0999/0553_optimal-division.md) | Medium | `未刷` | 64.9% | 242 | Secondary |
| 556 | [下一个更大元素 III](../problems/algorithms/0500-0999/0556_next-greater-element-iii.md) | Medium | `未刷` | 37.1% | 388 | Secondary |
| 564 | [寻找最近的回文数](../problems/algorithms/0500-0999/0564_find-the-closest-palindrome.md) | Hard | `未刷` | 30.6% | 299 | Primary |
| 587 | [安装栅栏](../problems/algorithms/0500-0999/0587_erect-the-fence.md) | Hard | `未刷` | 60.0% | 243 | Secondary |
| 593 | [有效的正方形](../problems/algorithms/0500-0999/0593_valid-square.md) | Medium | `未刷` | 47.5% | 192 | Secondary |
| 598 | [区间加法 II](../problems/algorithms/0500-0999/0598_range-addition-ii.md) | Easy | `未刷` | 61.4% | 242 | Secondary |
| 628 | [三个数的最大乘积](../problems/algorithms/0500-0999/0628_maximum-product-of-three-numbers.md) | Easy | `未刷` | 52.4% | 522 | Primary |
| 633 | [平方数之和](../problems/algorithms/0500-0999/0633_sum-of-square-numbers.md) | Medium | `未刷` | 38.6% | 526 | Secondary |
| 650 | [两个键的键盘](../problems/algorithms/0500-0999/0650_2-keys-keyboard.md) | Medium | `未刷` | 58.0% | 588 | Secondary |
| 667 | [优美的排列 II](../problems/algorithms/0500-0999/0667_beautiful-arrangement-ii.md) | Medium | `未刷` | 66.7% | 260 | Primary |
| 668 | [乘法表中第k小的数](../problems/algorithms/0500-0999/0668_kth-smallest-number-in-multiplication-table.md) | Hard | `未刷` | 60.2% | 408 | Primary |
| 670 | [最大交换](../problems/algorithms/0500-0999/0670_maximum-swap.md) | Medium | `未刷` | 49.3% | 549 | Secondary |
| 672 | [灯泡开关 Ⅱ](../problems/algorithms/0500-0999/0672_bulb-switcher-ii.md) | Medium | `未刷` | 60.4% | 251 | Secondary |
| 679 | [24 点游戏](../problems/algorithms/0500-0999/0679_24-game.md) | Hard | `未刷` | 56.5% | 527 | Secondary |
| 710 | [黑名单中的随机数](../problems/algorithms/0500-0999/0710_random-pick-with-blacklist.md) | Hard | `未刷` | 43.4% | 259 | Secondary |
| 728 | [自除数](../problems/algorithms/0500-0999/0728_self-dividing-numbers.md) | Easy | `未刷` | 75.9% | 284 | Primary |
| 738 | [单调递增的数字](../problems/algorithms/0500-0999/0738_monotone-increasing-digits.md) | Medium | `未刷` | 51.8% | 555 | Secondary |
| 754 | [到达终点数字](../problems/algorithms/0500-0999/0754_reach-a-number.md) | Medium | `未刷` | 51.6% | 434 | Primary |
| 770 | [基本计算器 IV](../problems/algorithms/0500-0999/0770_basic-calculator-iv.md) | Hard | `未刷` | 55.3% | 66 | Primary |
| 775 | [全局倒置与局部倒置](../problems/algorithms/0500-0999/0775_global-and-local-inversions.md) | Medium | `未刷` | 49.7% | 219 | Primary |
| 779 | [第K个语法符号](../problems/algorithms/0500-0999/0779_k-th-symbol-in-grammar.md) | Medium | `未刷` | 50.2% | 317 | Secondary |
| 781 | [森林中的兔子](../problems/algorithms/0500-0999/0781_rabbits-in-forest.md) | Medium | `未刷` | 57.9% | 334 | Secondary |
| 782 | [变为棋盘](../problems/algorithms/0500-0999/0782_transform-to-chessboard.md) | Hard | `未刷` | 62.6% | 223 | Secondary |
| 788 | [旋转数字](../problems/algorithms/0500-0999/0788_rotated-digits.md) | Medium | `未刷` | 67.8% | 246 | Secondary |
| 789 | [逃脱阻碍者](../problems/algorithms/0500-0999/0789_escape-the-ghosts.md) | Medium | `未刷` | 68.8% | 127 | Primary |
| 793 | [阶乘函数后 K 个零](../problems/algorithms/0500-0999/0793_preimage-size-of-factorial-zeroes-function.md) | Hard | `未刷` | 49.2% | 227 | Secondary |
| 805 | [数组的均值分割](../problems/algorithms/0500-0999/0805_split-array-with-same-average.md) | Hard | `未刷` | 42.5% | 325 | Secondary |
| 808 | [分汤](../problems/algorithms/0500-0999/0808_soup-servings.md) | Medium | `未刷` | 58.8% | 295 | Secondary |
| 810 | [黑板异或游戏](../problems/algorithms/0500-0999/0810_chalkboard-xor-game.md) | Hard | `未刷` | 72.3% | 168 | Secondary |
| 812 | [最大三角形面积](../problems/algorithms/0500-0999/0812_largest-triangle-area.md) | Easy | `未刷` | 70.2% | 233 | Secondary |
| 829 | [连续整数求和](../problems/algorithms/0500-0999/0829_consecutive-numbers-sum.md) | Hard | `未刷` | 46.1% | 308 | Primary |
| 836 | [矩形重叠](../problems/algorithms/0500-0999/0836_rectangle-overlap.md) | Easy | `未刷` | 51.4% | 344 | Secondary |
| 840 | [矩阵中的幻方](../problems/algorithms/0500-0999/0840_magic-squares-in-grid.md) | Medium | `未刷` | 42.9% | 91 | Secondary |
| 843 | [猜猜这个单词](../problems/algorithms/0500-0999/0843_guess-the-word.md) | Hard | `未刷` | 37.1% | 149 | Secondary |
| 869 | [重新排序得到 2 的幂](../problems/algorithms/0500-0999/0869_reordered-power-of-2.md) | Medium | `未刷` | 65.0% | 215 | Primary |
| 877 | [石子游戏](../problems/algorithms/0500-0999/0877_stone-game.md) | Medium | `未刷` | 77.6% | 588 | Secondary |
| 878 | [第 N 个神奇数字](../problems/algorithms/0500-0999/0878_nth-magical-number.md) | Hard | `未刷` | 40.7% | 265 | Primary |
| 883 | [三维形体投影面积](../problems/algorithms/0500-0999/0883_projection-area-of-3d-shapes.md) | Easy | `未刷` | 77.1% | 159 | Secondary |
| 887 | [鸡蛋掉落](../problems/algorithms/0500-0999/0887_super-egg-drop.md) | Hard | `未刷` | 33.4% | 1119 | Secondary |
| 891 | [子序列宽度之和](../problems/algorithms/0500-0999/0891_sum-of-subsequence-widths.md) | Hard | `未刷` | 47.6% | 224 | Primary |
| 892 | [三维形体的表面积](../problems/algorithms/0500-0999/0892_surface-area-of-3d-shapes.md) | Easy | `未刷` | 66.0% | 203 | Secondary |
| 899 | [有序队列](../problems/algorithms/0500-0999/0899_orderly-queue.md) | Hard | `未刷` | 63.6% | 210 | Primary |
| 902 | [最大为 N 的数字组合](../problems/algorithms/0500-0999/0902_numbers-at-most-n-given-digit-set.md) | Hard | `未刷` | 49.0% | 320 | Secondary |
| 906 | [超级回文数](../problems/algorithms/0500-0999/0906_super-palindromes.md) | Hard | `未刷` | 37.0% | 70 | Primary |
| 908 | [最小差值 I](../problems/algorithms/0500-0999/0908_smallest-range-i.md) | Easy | `未刷` | 76.9% | 222 | Primary |
| 910 | [最小差值 II](../problems/algorithms/0500-0999/0910_smallest-range-ii.md) | Medium | `未刷` | 43.6% | 284 | Secondary |
| 913 | [猫和老鼠](../problems/algorithms/0500-0999/0913_cat-and-mouse.md) | Hard | `未刷` | 49.2% | 369 | Secondary |
| 920 | [播放列表的数量](../problems/algorithms/0500-0999/0920_number-of-music-playlists.md) | Hard | `未刷` | 57.3% | 153 | Primary |
| 927 | [三等分](../problems/algorithms/0500-0999/0927_three-equal-parts.md) | Hard | `未刷` | 44.3% | 223 | Primary |
| 932 | [漂亮数组](../problems/algorithms/0500-0999/0932_beautiful-array.md) | Medium | `未刷` | 68.5% | 252 | Primary |
| 939 | [最小面积矩形](../problems/algorithms/0500-0999/0939_minimum-area-rectangle.md) | Medium | `未刷` | 51.4% | 176 | Secondary |
| 957 | [N 天后的牢房](../problems/algorithms/0500-0999/0957_prison-cells-after-n-days.md) | Medium | `未刷` | 38.6% | 165 | Secondary |
| 963 | [最小面积矩形 II](../problems/algorithms/0500-0999/0963_minimum-area-rectangle-ii.md) | Medium | `未刷` | 54.1% | 77 | Secondary |
| 964 | [表示数字的最少运算符](../problems/algorithms/0500-0999/0964_least-operators-to-express-number.md) | Hard | `未刷` | 48.4% | 72 | Secondary |
| 970 | [强整数](../problems/algorithms/0500-0999/0970_powerful-integers.md) | Medium | `未刷` | 47.0% | 124 | Primary |
| 972 | [相等的有理数](../problems/algorithms/0500-0999/0972_equal-rational-numbers.md) | Hard | `未刷` | 44.9% | 35 | Primary |
| 973 | [最接近原点的 K 个点](../problems/algorithms/0500-0999/0973_k-closest-points-to-origin.md) | Medium | `未刷` | 66.0% | 477 | Secondary |
| 976 | [三角形的最大周长](../problems/algorithms/0500-0999/0976_largest-perimeter-triangle.md) | Easy | `未刷` | 59.1% | 342 | Secondary |
| 989 | [数组形式的整数加法](../problems/algorithms/0500-0999/0989_add-to-array-form-of-integer.md) | Easy | `未刷` | 45.0% | 270 | Primary |
| 991 | [坏了的计算器](../problems/algorithms/0500-0999/0991_broken-calculator.md) | Medium | `未刷` | 54.6% | 217 | Secondary |
| 996 | [平方数组的数目](../problems/algorithms/0500-0999/0996_number-of-squareful-arrays.md) | Hard | `未刷` | 55.2% | 140 | Secondary |
| 1006 | [笨阶乘](../problems/algorithms/1000-1499/1006_clumsy-factorial.md) | Medium | `未刷` | 64.2% | 206 | Primary |
| 1012 | [至少有 1 位重复的数字](../problems/algorithms/1000-1499/1012_numbers-with-repeated-digits.md) | Hard | `未刷` | 55.5% | 292 | Secondary |
| 1015 | [可被 K 整除的最小整数](../problems/algorithms/1000-1499/1015_smallest-integer-divisible-by-k.md) | Medium | `未刷` | 50.4% | 219 | Primary |
| 1017 | [负二进制转换](../problems/algorithms/1000-1499/1017_convert-to-base-2.md) | Medium | `未刷` | 66.1% | 238 | Primary |
| 1025 | [除数博弈](../problems/algorithms/1000-1499/1025_divisor-game.md) | Easy | `未刷` | 71.1% | 455 | Primary |
| 1030 | [距离顺序排列矩阵单元格](../problems/algorithms/1000-1499/1030_matrix-cells-in-distance-order.md) | Easy | `已刷` | 71.2% | 161 | Secondary |
| 1033 | [移动石子直到连续](../problems/algorithms/1000-1499/1033_moving-stones-until-consecutive.md) | Medium | `已刷` | 51.1% | 86 | Primary |
| 1037 | [有效的回旋镖](../problems/algorithms/1000-1499/1037_valid-boomerang.md) | Easy | `已刷` | 48.5% | 119 | Secondary |
| 1040 | [移动石子直到连续 II](../problems/algorithms/1000-1499/1040_moving-stones-until-consecutive-ii.md) | Medium | `已刷` | 65.5% | 243 | Secondary |
| 1041 | [困于环中的机器人](../problems/algorithms/1000-1499/1041_robot-bounded-in-circle.md) | Medium | `已刷` | 56.1% | 343 | Primary |
| 1073 | [负二进制数相加](../problems/algorithms/1000-1499/1073_adding-two-negabinary-numbers.md) | Medium | `已刷` | 41.9% | 139 | Primary |
| 1093 | [大样本统计](../problems/algorithms/1000-1499/1093_statistics-from-a-large-sample.md) | Medium | `已刷` | 42.1% | 76 | Secondary |
| 1103 | [分糖果 II](../problems/algorithms/1000-1499/1103_distribute-candies-to-people.md) | Easy | `已刷` | 68.0% | 163 | Primary |
| 1104 | [二叉树寻路](../problems/algorithms/1000-1499/1104_path-in-zigzag-labelled-binary-tree.md) | Medium | `已刷` | 75.9% | 234 | Secondary |
| 1131 | [绝对值表达式的最大值](../problems/algorithms/1000-1499/1131_maximum-of-absolute-value-expression.md) | Medium | `已刷` | 51.0% | 90 | Primary |
| 1140 | [石子游戏 II](../problems/algorithms/1000-1499/1140_stone-game-ii.md) | Medium | `已刷` | 71.1% | 343 | Secondary |
| 1154 | [一年中的第几天](../problems/algorithms/1000-1499/1154_day-of-the-year.md) | Easy | `已刷` | 62.1% | 155 | Primary |
| 1185 | [一周中的第几天](../problems/algorithms/1000-1499/1185_day-of-the-week.md) | Easy | `已刷` | 63.6% | 180 | Primary |
| 1201 | [丑数 III](../problems/algorithms/1000-1499/1201_ugly-number-iii.md) | Medium | `已刷` | 34.1% | 191 | Primary |
| 1217 | [玩筹码](../problems/algorithms/1000-1499/1217_minimum-cost-to-move-chips-to-the-same-position.md) | Easy | `已刷` | 75.1% | 238 | Secondary |
| 1227 | [飞机座位分配概率](../problems/algorithms/1000-1499/1227_airplane-seat-assignment-probability.md) | Medium | `未刷` | 70.2% | 185 | Secondary |
| 1232 | [缀点成线](../problems/algorithms/1000-1499/1232_check-if-it-is-a-straight-line.md) | Easy | `已刷` | 43.0% | 169 | Secondary |
| 1237 | [找出给定方程的正整数解](../problems/algorithms/1000-1499/1237_find-positive-integer-solution-for-a-given-equation.md) | Medium | `已刷` | 78.5% | 134 | Secondary |
| 1238 | [循环码排列](../problems/algorithms/1000-1499/1238_circular-permutation-in-binary-representation.md) | Medium | `已刷` | 77.5% | 149 | Secondary |
| 1247 | [交换字符使得字符串相同](../problems/algorithms/1000-1499/1247_minimum-swaps-to-make-strings-equal.md) | Medium | `已刷` | 69.0% | 185 | Secondary |
| 1248 | [统计「优美子数组」](../problems/algorithms/1000-1499/1248_count-number-of-nice-subarrays.md) | Medium | `已刷` | 63.2% | 345 | Secondary |
| 1252 | [奇数值单元格的数目](../problems/algorithms/1000-1499/1252_cells-with-odd-values-in-a-matrix.md) | Easy | `已刷` | 79.7% | 162 | Primary |
| 1266 | [访问所有点的最小时间](../problems/algorithms/1000-1499/1266_minimum-time-visiting-all-points.md) | Easy | `已刷` | 84.9% | 134 | Secondary |
| 1276 | [不浪费原料的汉堡制作方案](../problems/algorithms/1000-1499/1276_number-of-burgers-with-no-waste-of-ingredients.md) | Medium | `已刷` | 58.2% | 78 | Primary |
| 1281 | [整数的各位积和之差](../problems/algorithms/1000-1499/1281_subtract-the-product-and-sum-of-digits-of-an-integer.md) | Easy | `已刷` | 80.0% | 208 | Primary |
| 1290 | [二进制链表转整数](../problems/algorithms/1000-1499/1290_convert-binary-number-in-a-linked-list-to-integer.md) | Easy | `已刷` | 80.7% | 223 | Primary |
| 1295 | [统计位数为偶数的数字](../problems/algorithms/1000-1499/1295_find-numbers-with-even-number-of-digits.md) | Easy | `已刷` | 80.1% | 124 | Primary |
| 1304 | [和为零的 N 个不同整数](../problems/algorithms/1000-1499/1304_find-n-unique-integers-sum-up-to-zero.md) | Easy | `已刷` | 72.6% | 112 | Primary |
| 1307 | [口算难题](../problems/algorithms/1000-1499/1307_verbal-arithmetic-puzzle.md) | Hard | `已刷` | 35.9% | 83 | Primary |
| 1317 | [将整数转换为两个无零整数的和](../problems/algorithms/1000-1499/1317_convert-integer-to-the-sum-of-two-no-zero-integers.md) | Easy | `已刷` | 63.7% | 65 | Primary |
| 1323 | [6 和 9 组成的最大数字](../problems/algorithms/1000-1499/1323_maximum-69-number.md) | Easy | `已刷` | 77.2% | 110 | Secondary |
| 1330 | [翻转子数组得到最大的数组值](../problems/algorithms/1000-1499/1330_reverse-subarray-to-maximize-array-value.md) | Hard | `已刷` | 57.1% | 182 | Secondary |
| 1342 | [将数字变成 0 的操作次数](../problems/algorithms/1000-1499/1342_number-of-steps-to-reduce-a-number-to-zero.md) | Easy | `已刷` | 74.8% | 299 | Secondary |
| 1344 | [时钟指针的夹角](../problems/algorithms/1000-1499/1344_angle-between-hands-of-a-clock.md) | Medium | `已刷` | 65.2% | 75 | Primary |
| 1352 | [最后 K 个数的乘积](../problems/algorithms/1000-1499/1352_product-of-the-last-k-numbers.md) | Medium | `已刷` | 56.5% | 144 | Secondary |
| 1359 | [有效的快递序列数目](../problems/algorithms/1000-1499/1359_count-all-valid-pickup-and-delivery-options.md) | Hard | `已刷` | 61.1% | 80 | Primary |
| 1360 | [日期之间隔几天](../problems/algorithms/1000-1499/1360_number-of-days-between-two-dates.md) | Easy | `已刷` | 53.3% | 76 | Primary |
| 1363 | [形成三的最大倍数](../problems/algorithms/1000-1499/1363_largest-multiple-of-three.md) | Hard | `已刷` | 37.6% | 102 | Secondary |
| 1399 | [统计最大组的数目](../problems/algorithms/1000-1499/1399_count-largest-group.md) | Easy | `已刷` | 72.2% | 81 | Primary |
| 1401 | [圆和矩形是否有重叠](../problems/algorithms/1000-1499/1401_circle-and-rectangle-overlapping.md) | Medium | `已刷` | 54.7% | 129 | Secondary |
| 1406 | [石子游戏 III](../problems/algorithms/1000-1499/1406_stone-game-iii.md) | Hard | `已刷` | 65.4% | 159 | Secondary |
| 1432 | [改变一个整数能得到的最大差值](../problems/algorithms/1000-1499/1432_max-difference-you-can-get-from-changing-an-integer.md) | Medium | `已刷` | 44.1% | 46 | Secondary |
| 1442 | [形成两个异或相等数组的三元组数目](../problems/algorithms/1000-1499/1442_count-triplets-that-can-form-two-arrays-of-equal-xor.md) | Medium | `已刷` | 80.1% | 262 | Secondary |
| 1453 | [圆形靶内的最大飞镖数量](../problems/algorithms/1000-1499/1453_maximum-number-of-darts-inside-of-a-circular-dartboard.md) | Hard | `已刷` | 40.6% | 46 | Secondary |
| 1467 | [两个盒子中球的颜色数相同的概率](../problems/algorithms/1000-1499/1467_probability-of-a-two-boxes-having-the-same-number-of-distinct-balls.md) | Hard | `已刷` | 62.2% | 66 | Secondary |
| 1478 | [安排邮筒](../problems/algorithms/1000-1499/1478_allocate-mailboxes.md) | Hard | `已刷` | 64.8% | 143 | Secondary |
| 1486 | [数组异或操作](../problems/algorithms/1000-1499/1486_xor-operation-in-an-array.md) | Easy | `已刷` | 80.6% | 266 | Secondary |
| 1510 | [石子游戏 IV](../problems/algorithms/1500-1999/1510_stone-game-iv.md) | Hard | `已刷` | 67.2% | 94 | Secondary |
| 1512 | [好数对的数目](../problems/algorithms/1500-1999/1512_number-of-good-pairs.md) | Easy | `已刷` | 80.8% | 291 | Primary |
| 1513 | [仅含 1 的子串数](../problems/algorithms/1500-1999/1513_number-of-substrings-with-only-1s.md) | Medium | `已刷` | 47.8% | 51 | Primary |
| 1515 | [服务中心的最佳位置](../problems/algorithms/1500-1999/1515_best-position-for-a-service-centre.md) | Hard | `已刷` | 36.3% | 73 | Secondary |
| 1518 | [换水问题](../problems/algorithms/1500-1999/1518_water-bottles.md) | Easy | `已刷` | 71.4% | 202 | Primary |
| 1523 | [在区间范围内统计奇数数目](../problems/algorithms/1500-1999/1523_count-odd-numbers-in-an-interval-range.md) | Easy | `已刷` | 52.8% | 153 | Secondary |
| 1524 | [和为奇数的子数组数目](../problems/algorithms/1500-1999/1524_number-of-sub-arrays-with-odd-sum.md) | Medium | `已刷` | 56.7% | 140 | Secondary |
| 1551 | [使数组中所有元素相等的最小操作数](../problems/algorithms/1500-1999/1551_minimum-operations-to-make-array-equal.md) | Medium | `已刷` | 82.7% | 48 | Primary |
| 1561 | [你可以获得的最大硬币数目](../problems/algorithms/1500-1999/1561_maximum-number-of-coins-you-can-get.md) | Medium | `已刷` | 83.8% | 82 | Primary |
| 1563 | [石子游戏 V](../problems/algorithms/1500-1999/1563_stone-game-v.md) | Hard | `已刷` | 47.6% | 83 | Primary |
| 1569 | [将子数组重新排列得到同一个二叉搜索树的方案数](../problems/algorithms/1500-1999/1569_number-of-ways-to-reorder-array-to-get-same-bst.md) | Hard | `已刷` | 61.3% | 93 | Secondary |
| 1573 | [分割字符串的方案数](../problems/algorithms/1500-1999/1573_number-of-ways-to-split-a-string.md) | Medium | `已刷` | 34.4% | 26 | Primary |
| 1577 | [数的平方等于两数乘积的方法数](../problems/algorithms/1500-1999/1577_number-of-ways-where-square-of-number-is-equal-to-product-of-two-numbers.md) | Medium | `已刷` | 41.4% | 53 | Primary |
| 1588 | [所有奇数长度子数组的和](../problems/algorithms/1500-1999/1588_sum-of-all-odd-length-subarrays.md) | Easy | `已刷` | 81.9% | 302 | Secondary |
| 1610 | [可见点的最大数目](../problems/algorithms/1500-1999/1610_maximum-number-of-visible-points.md) | Hard | `已刷` | 44.5% | 145 | Secondary |
| 1611 | [使整数变为 0 的最少操作次数](../problems/algorithms/1500-1999/1611_minimum-one-bit-operations-to-make-integers-zero.md) | Hard | `已刷` | 72.1% | 101 | Secondary |
| 1621 | [大小为 K 的不重叠线段的数目](../problems/algorithms/1500-1999/1621_number-of-sets-of-k-non-overlapping-line-segments.md) | Medium | `已刷` | 62.3% | 86 | Secondary |
| 1641 | [统计字典序元音字符串的数目](../problems/algorithms/1500-1999/1641_count-sorted-vowel-strings.md) | Medium | `已刷` | 82.7% | 188 | Primary |
| 1643 | [第 K 条最小指令](../problems/algorithms/1500-1999/1643_kth-smallest-instructions.md) | Hard | `已刷` | 52.0% | 65 | Primary |
| 1648 | [销售价值减少的颜色球](../problems/algorithms/1500-1999/1648_sell-diminishing-valued-colored-balls.md) | Medium | `已刷` | 34.5% | 110 | Secondary |
| 1680 | [连接连续二进制数字](../problems/algorithms/1500-1999/1680_concatenation-of-consecutive-binary-numbers.md) | Medium | `已刷` | 62.8% | 84 | Secondary |
| 1685 | [有序数组中差绝对值之和](../problems/algorithms/1500-1999/1685_sum-of-absolute-differences-in-a-sorted-array.md) | Medium | `已刷` | 73.7% | 92 | Secondary |
| 1686 | [石子游戏 VI](../problems/algorithms/1500-1999/1686_stone-game-vi.md) | Medium | `已刷` | 65.6% | 129 | Secondary |
| 1688 | [比赛中的配对次数](../problems/algorithms/1500-1999/1688_count-of-matches-in-tournament.md) | Easy | `已刷` | 81.7% | 133 | Primary |
| 1690 | [石子游戏 VII](../problems/algorithms/1500-1999/1690_stone-game-vii.md) | Medium | `已刷` | 65.7% | 153 | Secondary |
| 1716 | [计算力扣银行的钱](../problems/algorithms/1500-1999/1716_calculate-money-in-leetcode-bank.md) | Easy | `已刷` | 71.5% | 107 | Primary |
| 1728 | [猫和老鼠 II](../problems/algorithms/1500-1999/1728_cat-and-mouse-ii.md) | Hard | `已刷` | 65.7% | 200 | Secondary |
| 1739 | [放置盒子](../problems/algorithms/1500-1999/1739_building-boxes.md) | Hard | `已刷` | 63.0% | 103 | Secondary |
| 1742 | [盒子中小球的最大数量](../problems/algorithms/1500-1999/1742_maximum-number-of-balls-in-a-box.md) | Easy | `已刷` | 77.5% | 115 | Primary |
| 1753 | [移除石子的最大得分](../problems/algorithms/1500-1999/1753_maximum-score-from-removing-stones.md) | Medium | `已刷` | 70.9% | 113 | Secondary |
| 1759 | [统计同质子字符串的数目](../problems/algorithms/1500-1999/1759_count-number-of-homogenous-substrings.md) | Medium | `已刷` | 52.2% | 89 | Primary |
| 1776 | [车队 II](../problems/algorithms/1500-1999/1776_car-fleet-ii.md) | Hard | `已刷` | 54.2% | 94 | Secondary |
| 1780 | [判断一个数字是否可以表示成三的幂的和](../problems/algorithms/1500-1999/1780_check-if-number-is-a-sum-of-powers-of-three.md) | Medium | `已刷` | 75.2% | 154 | Primary |
| 1802 | [有界数组中指定下标处的最大值](../problems/algorithms/1500-1999/1802_maximum-value-at-a-given-index-in-a-bounded-array.md) | Medium | `已刷` | 37.8% | 251 | Secondary |
| 1806 | [还原排列的最少操作步数](../problems/algorithms/1500-1999/1806_minimum-number-of-operations-to-reinitialize-a-permutation.md) | Medium | `已刷` | 76.8% | 109 | Primary |
| 1812 | [判断国际象棋棋盘中一个格子的颜色](../problems/algorithms/1500-1999/1812_determine-color-of-a-chessboard-square.md) | Easy | `已刷` | 82.7% | 73 | Primary |
| 1814 | [统计一个数组中好对子的数目](../problems/algorithms/1500-1999/1814_count-nice-pairs-in-an-array.md) | Medium | `已刷` | 50.4% | 144 | Primary |
| 1822 | [数组元素积的符号](../problems/algorithms/1500-1999/1822_sign-of-the-product-of-an-array.md) | Easy | `已刷` | 68.6% | 121 | Primary |
| 1823 | [找出游戏的获胜者](../problems/algorithms/1500-1999/1823_find-the-winner-of-the-circular-game.md) | Medium | `已刷` | 77.3% | 239 | Secondary |
| 1828 | [统计一个圆中点的数目](../problems/algorithms/1500-1999/1828_queries-on-number-of-points-inside-a-circle.md) | Medium | `已刷` | 87.7% | 81 | Secondary |
| 1830 | [使字符串有序的最少操作次数](../problems/algorithms/1500-1999/1830_minimum-number-of-operations-to-make-string-sorted.md) | Hard | `已刷` | 54.3% | 39 | Primary |
| 1835 | [所有数对按位与结果的异或和](../problems/algorithms/1500-1999/1835_find-xor-sum-of-all-pairs-bitwise-and.md) | Hard | `已刷` | 61.3% | 46 | Secondary |
| 1837 | [K 进制表示下的各位数字总和](../problems/algorithms/1500-1999/1837_sum-of-digits-in-base-k.md) | Easy | `已刷` | 78.7% | 43 | Primary |
| 1840 | [最高建筑高度](../problems/algorithms/1500-1999/1840_maximum-building-height.md) | Hard | `已刷` | 51.9% | 83 | Primary |
| 1860 | [增长的内存泄露](../problems/algorithms/1500-1999/1860_incremental-memory-leak.md) | Medium | `已刷` | 77.3% | 16 | Primary |
| 1863 | [找出所有子集的异或总和再求和](../problems/algorithms/1500-1999/1863_sum-of-all-subset-xor-totals.md) | Easy | `已刷` | 85.9% | 225 | Secondary |
| 1866 | [恰有 K 根木棍可以看到的排列数目](../problems/algorithms/1500-1999/1866_number-of-ways-to-rearrange-sticks-with-k-sticks-visible.md) | Hard | `已刷` | 65.3% | 87 | Primary |
| 1872 | [石子游戏 VIII](../problems/algorithms/1500-1999/1872_stone-game-viii.md) | Hard | `已刷` | 70.9% | 71 | Secondary |
| 1884 | [鸡蛋掉落-两枚鸡蛋](../problems/algorithms/1500-1999/1884_egg-drop-with-2-eggs-and-n-floors.md) | Medium | `未刷` | 78.1% | 153 | Secondary |
| 1896 | [反转表达式值的最少操作次数](../problems/algorithms/1500-1999/1896_minimum-cost-to-change-the-final-value-of-expression.md) | Hard | `已刷` | 51.6% | 35 | Secondary |
| 1903 | [字符串中的最大奇数](../problems/algorithms/1500-1999/1903_largest-odd-number-in-string.md) | Easy | `已刷` | 63.4% | 44 | Secondary |
| 1904 | [你完成的完整对局数](../problems/algorithms/1500-1999/1904_the-number-of-full-rounds-you-have-played.md) | Medium | `已刷` | 33.7% | 26 | Primary |
| 1916 | [统计为蚁群构筑房间的不同顺序](../problems/algorithms/1500-1999/1916_count-ways-to-build-rooms-in-an-ant-colony.md) | Hard | `已刷` | 60.8% | 52 | Secondary |
| 1922 | [统计好数字的数目](../problems/algorithms/1500-1999/1922_count-good-numbers.md) | Medium | `已刷` | 49.5% | 66 | Primary |
| 1925 | [统计平方和三元组的数目](../problems/algorithms/1500-1999/1925_count-square-sum-triples.md) | Easy | `已刷` | 71.5% | 46 | Primary |
| 1927 | [求和游戏](../problems/algorithms/1500-1999/1927_sum-game.md) | Medium | `已刷` | 57.1% | 48 | Primary |
| 1954 | [收集足够苹果的最小花园周长](../problems/algorithms/1500-1999/1954_minimum-garden-perimeter-to-collect-enough-apples.md) | Medium | `已刷` | 63.6% | 77 | Secondary |
| 1969 | [数组元素的最小非零乘积](../problems/algorithms/1500-1999/1969_minimum-non-zero-product-of-the-array-elements.md) | Medium | `已刷` | 43.1% | 91 | Secondary |
| 2019 | [解出数学表达式的学生分数](../problems/algorithms/2000-2499/2019_the-score-of-students-solving-math-expression.md) | Hard | `已刷` | 40.4% | 21 | Secondary |
| 2028 | [找出缺失的观测数据](../problems/algorithms/2000-2499/2028_find-missing-observations.md) | Medium | `已刷` | 53.2% | 107 | Primary |
| 2029 | [石子游戏 IX](../problems/algorithms/2000-2499/2029_stone-game-ix.md) | Medium | `已刷` | 48.9% | 163 | Secondary |
| 2033 | [获取单值网格的最小操作数](../problems/algorithms/2000-2499/2033_minimum-operations-to-make-a-uni-value-grid.md) | Medium | `已刷` | 56.8% | 72 | Secondary |
| 2038 | [如果相邻两个颜色均相同则删除当前颜色](../problems/algorithms/2000-2499/2038_remove-colored-pieces-if-both-neighbors-are-the-same-color.md) | Medium | `已刷` | 63.9% | 99 | Primary |
| 2048 | [下一个更大的数值平衡数](../problems/algorithms/2000-2499/2048_next-greater-numerically-balanced-number.md) | Medium | `已刷` | 60.7% | 98 | Primary |
| 2063 | [所有子字符串中的元音](../problems/algorithms/2000-2499/2063_vowels-of-all-substrings.md) | Medium | `已刷` | 55.3% | 42 | Primary |
| 2081 | [k 镜像数字的和](../problems/algorithms/2000-2499/2081_sum-of-k-mirror-numbers.md) | Hard | `已刷` | 57.7% | 58 | Primary |
| 2101 | [引爆最多的炸弹](../problems/algorithms/2000-2499/2101_detonate-the-maximum-bombs.md) | Medium | `已刷` | 51.9% | 134 | Secondary |
| 2110 | [股票平滑下跌阶段的数目](../problems/algorithms/2000-2499/2110_number-of-smooth-descent-periods-of-a-stock.md) | Medium | `已刷` | 61.5% | 64 | Secondary |
| 2119 | [反转两次的数字](../problems/algorithms/2000-2499/2119_a-number-after-a-double-reversal.md) | Easy | `已刷` | 74.6% | 44 | Primary |
| 2125 | [银行中的激光束数量](../problems/algorithms/2000-2499/2125_number-of-laser-beams-in-a-bank.md) | Medium | `已刷` | 85.4% | 43 | Secondary |
| 2139 | [得到目标值的最少行动次数](../problems/algorithms/2000-2499/2139_minimum-moves-to-reach-target-score.md) | Medium | `已刷` | 54.1% | 38 | Secondary |
| 2147 | [分隔长廊的方案数](../problems/algorithms/2000-2499/2147_number-of-ways-to-divide-a-long-corridor.md) | Hard | `已刷` | 52.1% | 53 | Secondary |
| 2160 | [拆分数位后四位数字的最小和](../problems/algorithms/2000-2499/2160_minimum-sum-of-four-digit-number-after-splitting-digits.md) | Easy | `已刷` | 81.0% | 44 | Secondary |
| 2162 | [设置时间的最少代价](../problems/algorithms/2000-2499/2162_minimum-cost-to-set-cooking-time.md) | Medium | `已刷` | 37.1% | 7 | Primary |
| 2165 | [重排数字的最小值](../problems/algorithms/2000-2499/2165_smallest-value-of-the-rearranged-number.md) | Medium | `已刷` | 56.5% | 21 | Primary |
| 2169 | [得到 0 的操作数](../problems/algorithms/2000-2499/2169_count-operations-to-obtain-zero.md) | Easy | `已刷` | 75.3% | 44 | Primary |
| 2177 | [找到和为给定整数的三个连续整数](../problems/algorithms/2000-2499/2177_find-three-consecutive-integers-that-sum-to-a-given-number.md) | Medium | `已刷` | 71.8% | 21 | Primary |
| 2178 | [拆分成最多数目的正偶数之和](../problems/algorithms/2000-2499/2178_maximum-split-of-positive-even-integers.md) | Medium | `已刷` | 64.8% | 116 | Secondary |
| 2180 | [统计各位数字之和为偶数的整数个数](../problems/algorithms/2000-2499/2180_count-integers-with-even-digit-sum.md) | Easy | `已刷` | 67.4% | 83 | Primary |
| 2195 | [向数组中追加 K 个整数](../problems/algorithms/2000-2499/2195_append-k-integers-with-minimal-sum.md) | Medium | `已刷` | 26.1% | 60 | Secondary |
| 2217 | [找到指定长度的回文数](../problems/algorithms/2000-2499/2217_find-palindrome-with-fixed-length.md) | Medium | `已刷` | 35.8% | 35 | Primary |
| 2221 | [数组的三角和](../problems/algorithms/2000-2499/2221_find-triangular-sum-of-an-array.md) | Medium | `已刷` | 79.6% | 40 | Primary |
| 2235 | [两整数相加](../problems/algorithms/2000-2499/2235_add-two-integers.md) | Easy | `未刷` | 73.7% | 466 | Primary |
| 2240 | [买钢笔和铅笔的方案数](../problems/algorithms/2000-2499/2240_number-of-ways-to-buy-pens-and-pencils.md) | Medium | `已刷` | 62.0% | 101 | Primary |
| 2249 | [统计圆内格点数目](../problems/algorithms/2000-2499/2249_count-lattice-points-inside-a-circle.md) | Medium | `已刷` | 56.6% | 32 | Secondary |
| 2266 | [统计打字方案数](../problems/algorithms/2000-2499/2266_count-number-of-texts.md) | Medium | `已刷` | 52.5% | 167 | Secondary |
| 2269 | [找到一个数字的 K 美丽值](../problems/algorithms/2000-2499/2269_find-the-k-beauty-of-a-number.md) | Easy | `已刷` | 68.2% | 70 | Secondary |
| 2310 | [个位数字为 K 的整数之和](../problems/algorithms/2000-2499/2310_sum-of-numbers-with-units-digit-k.md) | Medium | `已刷` | 29.8% | 41 | Secondary |
| 2317 | [操作后的最大异或和](../problems/algorithms/2000-2499/2317_maximum-xor-after-operations.md) | Medium | `已刷` | 85.9% | 62 | Secondary |
| 2338 | [统计理想数组的数目](../problems/algorithms/2000-2499/2338_count-the-number-of-ideal-arrays.md) | Hard | `已刷` | 46.5% | 106 | Primary |
| 2348 | [全 0 子数组的数目](../problems/algorithms/2000-2499/2348_number-of-zero-filled-subarrays.md) | Medium | `已刷` | 66.8% | 53 | Primary |
| 2358 | [分组的最大数量](../problems/algorithms/2000-2499/2358_maximum-number-of-groups-entering-a-competition.md) | Medium | `已刷` | 66.2% | 40 | Secondary |
| 2364 | [统计坏数对的数目](../problems/algorithms/2000-2499/2364_count-number-of-bad-pairs.md) | Medium | `已刷` | 57.7% | 116 | Primary |
| 2366 | [将数组排序的最少替换次数](../problems/algorithms/2000-2499/2366_minimum-replacements-to-sort-the-array.md) | Hard | `已刷` | 46.8% | 54 | Secondary |
| 2376 | [统计特殊整数](../problems/algorithms/2000-2499/2376_count-special-integers.md) | Hard | `已刷` | 60.1% | 161 | Secondary |
| 2396 | [严格回文的数字](../problems/algorithms/2000-2499/2396_strictly-palindromic-number.md) | Medium | `已刷` | 87.3% | 38 | Primary |
| 2400 | [恰好移动 k 步到达某一位置的方法数目](../problems/algorithms/2000-2499/2400_number-of-ways-to-reach-a-position-after-exactly-k-steps.md) | Medium | `已刷` | 36.2% | 75 | Primary |
| 2409 | [统计共同度过的日子数](../problems/algorithms/2000-2499/2409_count-days-spent-together.md) | Easy | `已刷` | 58.2% | 101 | Secondary |
| 2440 | [创建价值相同的连通块](../problems/algorithms/2000-2499/2440_create-components-with-same-value.md) | Hard | `已刷` | 62.4% | 42 | Secondary |
| 2442 | [反转之后不同整数的数目](../problems/algorithms/2000-2499/2442_count-number-of-distinct-integers-after-reverse-operations.md) | Medium | `已刷` | 76.4% | 17 | Primary |
| 2443 | [反转之后的数字和](../problems/algorithms/2000-2499/2443_sum-of-number-and-its-reverse.md) | Medium | `已刷` | 47.6% | 14 | Primary |
| 2455 | [可被三整除的偶数的平均值](../problems/algorithms/2000-2499/2455_average-value-of-even-numbers-that-are-divisible-by-three.md) | Easy | `已刷` | 64.2% | 53 | Primary |
| 2457 | [美丽整数的最小增量](../problems/algorithms/2000-2499/2457_minimum-addition-to-make-integer-beautiful.md) | Medium | `已刷` | 40.6% | 34 | Secondary |
| 2469 | [温度转换](../problems/algorithms/2000-2499/2469_convert-the-temperature.md) | Easy | `已刷` | 73.8% | 178 | Primary |
| 2481 | [分割圆的最少切割次数](../problems/algorithms/2000-2499/2481_minimum-cuts-to-divide-a-circle.md) | Easy | `已刷` | 59.4% | 61 | Secondary |
| 2485 | [找出中枢整数](../problems/algorithms/2000-2499/2485_find-the-pivot-integer.md) | Easy | `已刷` | 77.4% | 82 | Secondary |
| 2513 | [最小化两个数组中的最大值](../problems/algorithms/2500-2999/2513_minimize-the-maximum-of-two-arrays.md) | Medium | `已刷` | 38.6% | 59 | Secondary |
| 2514 | [统计同位异构字符串数目](../problems/algorithms/2500-2999/2514_count-anagrams.md) | Hard | `已刷` | 49.6% | 22 | Primary |
| 2520 | [统计能整除数字的位数](../problems/algorithms/2500-2999/2520_count-the-digits-that-divide-a-number.md) | Easy | `已刷` | 83.3% | 57 | Primary |
| 2525 | [根据规则将箱子分类](../problems/algorithms/2500-2999/2525_categorize-box-according-to-criteria.md) | Easy | `已刷` | 48.0% | 44 | Primary |
| 2527 | [查询数组异或美丽值](../problems/algorithms/2500-2999/2527_find-xor-beauty-of-array.md) | Medium | `已刷` | 74.9% | 42 | Secondary |
| 2535 | [数组元素和与数字和的绝对差](../problems/algorithms/2500-2999/2535_difference-between-element-sum-and-digit-sum-of-an-array.md) | Easy | `已刷` | 84.9% | 34 | Primary |
| 2541 | [使数组中所有元素相等的最小操作数 II](../problems/algorithms/2500-2999/2541_minimum-operations-to-make-array-equal-ii.md) | Medium | `已刷` | 33.7% | 12 | Secondary |
| 2544 | [交替数字和](../problems/algorithms/2500-2999/2544_alternating-digit-sum.md) | Easy | `已刷` | 77.5% | 65 | Primary |
| 2549 | [统计桌面上的不同数字](../problems/algorithms/2500-2999/2549_count-distinct-numbers-on-board.md) | Easy | `已刷` | 68.2% | 63 | Primary |
| 2550 | [猴子碰撞的方法数](../problems/algorithms/2500-2999/2550_count-collisions-of-monkeys-on-a-polygon.md) | Medium | `已刷` | 31.9% | 30 | Primary |
| 2566 | [替换一个数字后的最大差值](../problems/algorithms/2500-2999/2566_maximum-difference-by-remapping-a-digit.md) | Easy | `已刷` | 68.9% | 42 | Secondary |
| 2575 | [找出字符串的可整除数组](../problems/algorithms/2500-2999/2575_find-the-divisibility-array-of-a-string.md) | Medium | `已刷` | 43.6% | 61 | Primary |
| 2578 | [最小和分割](../problems/algorithms/2500-2999/2578_split-with-minimum-sum.md) | Easy | `未刷` | 80.8% | 96 | Secondary |
| 2579 | [统计染色格子数](../problems/algorithms/2500-2999/2579_count-total-number-of-colored-cells.md) | Medium | `未刷` | 64.9% | 13 | Primary |
| 2582 | [递枕头](../problems/algorithms/2500-2999/2582_pass-the-pillow.md) | Easy | `未刷` | 57.6% | 76 | Primary |
| 2591 | [将钱分给最多的儿童](../problems/algorithms/2500-2999/2591_distribute-money-to-maximum-children.md) | Easy | `未刷` | 26.8% | 132 | Secondary |
| 2597 | [美丽子集的数目](../problems/algorithms/2500-2999/2597_the-number-of-beautiful-subsets.md) | Medium | `未刷` | 50.5% | 97 | Primary |
| 2598 | [执行操作后的最大 MEX](../problems/algorithms/2500-2999/2598_smallest-missing-non-negative-integer-after-operations.md) | Medium | `未刷` | 49.5% | 49 | Secondary |
| 2600 | [K 件物品的最大和](../problems/algorithms/2500-2999/2600_k-items-with-the-maximum-sum.md) | Easy | `已刷` | 67.8% | 47 | Secondary |
| 2651 | [计算列车到站时间](../problems/algorithms/2500-2999/2651_calculate-delayed-arrival-time.md) | Easy | `已刷` | 84.4% | 88 | Secondary |
| 2652 | [倍数求和](../problems/algorithms/2500-2999/2652_sum-multiples.md) | Easy | `已刷` | 77.6% | 85 | Primary |
| 2681 | [英雄的力量](../problems/algorithms/2500-2999/2681_power-of-heroes.md) | Hard | `已刷` | 42.1% | 162 | Secondary |
| 2698 | [求一个整数的惩罚数](../problems/algorithms/2500-2999/2698_find-the-punishment-number-of-an-integer.md) | Medium | `已刷` | 77.7% | 159 | Primary |
| 2719 | [统计整数数目](../problems/algorithms/2500-2999/2719_count-of-integers.md) | Hard | `已刷` | 54.5% | 124 | Secondary |
| 2729 | [判断一个数是否迷人](../problems/algorithms/2500-2999/2729_check-if-the-number-is-fascinating.md) | Easy | `已刷` | 60.9% | 11 | Primary |
| 2739 | [总行驶距离](../problems/algorithms/2500-2999/2739_total-distance-traveled.md) | Easy | `已刷` | 57.2% | 59 | Primary |
| 2745 | [构造最长的新字符串](../problems/algorithms/2500-2999/2745_construct-the-longest-new-string.md) | Medium | `已刷` | 60.8% | 39 | Secondary |
| 2750 | [将数组划分成若干好子数组的方式](../problems/algorithms/2500-2999/2750_ways-to-split-array-into-good-subarrays.md) | Medium | `已刷` | 42.4% | 18 | Secondary |
| 2769 | [找出最大的可达成数字](../problems/algorithms/2500-2999/2769_find-the-maximum-achievable-number.md) | Easy | `新题2023+` | 89.7% | 52 | Primary |
| 2790 | [长度递增组的最大数目](../problems/algorithms/2500-2999/2790_maximum-number-of-groups-with-increasing-length.md) | Hard | `新题2023+` | 25.0% | 43 | Secondary |
| 2806 | [取整购买后的账户余额](../problems/algorithms/2500-2999/2806_account-balance-after-rounded-purchase.md) | Easy | `新题2023+` | 69.0% | 35 | Primary |
| 2816 | [翻倍以链表形式表示的数字](../problems/algorithms/2500-2999/2816_double-a-number-represented-as-a-linked-list.md) | Medium | `新题2023+` | 66.6% | 49 | Primary |
| 2827 | [范围中美丽整数的数目](../problems/algorithms/2500-2999/2827_number-of-beautiful-integers-in-the-range.md) | Hard | `新题2023+` | 38.4% | 33 | Secondary |
| 2829 | [k-avoiding 数组的最小总和](../problems/algorithms/2500-2999/2829_determine-the-minimum-sum-of-a-k-avoiding-array.md) | Medium | `新题2023+` | 67.9% | 52 | Secondary |
| 2834 | [找出美丽数组的最小和](../problems/algorithms/2500-2999/2834_find-the-minimum-possible-sum-of-a-beautiful-array.md) | Medium | `新题2023+` | 35.6% | 62 | Secondary |
| 2842 | [统计一个字符串的 k 子序列美丽值最大的数目](../problems/algorithms/2500-2999/2842_count-k-subsequences-of-a-string-with-maximum-beauty.md) | Hard | `新题2023+` | 32.8% | 12 | Primary |
| 2843 | [统计对称整数的数目](../problems/algorithms/2500-2999/2843_count-symmetric-integers.md) | Easy | `新题2023+` | 77.3% | 51 | Primary |
| 2844 | [生成特殊数字的最少操作](../problems/algorithms/2500-2999/2844_minimum-operations-to-make-a-special-number.md) | Medium | `新题2023+` | 52.5% | 62 | Secondary |
| 2849 | [判断能否在给定时间到达单元格](../problems/algorithms/2500-2999/2849_determine-if-a-cell-is-reachable-at-a-given-time.md) | Medium | `新题2023+` | 27.1% | 23 | Primary |
| 2851 | [字符串转换](../problems/algorithms/2500-2999/2851_string-transformation.md) | Hard | `新题2023+` | 45.7% | 33 | Secondary |
| 2864 | [最大二进制奇数](../problems/algorithms/2500-2999/2864_maximum-odd-binary-number.md) | Easy | `新题2023+` | 84.0% | 32 | Secondary |
| 2894 | [分类求和并作差](../problems/algorithms/2500-2999/2894_divisible-and-non-divisible-sums-difference.md) | Easy | `新题2023+` | 88.1% | 28 | Primary |
| 2928 | [给小朋友们分糖果 I](../problems/algorithms/2500-2999/2928_distribute-candies-among-children-i.md) | Easy | `新题2023+` | 81.9% | 67 | Primary |
| 2929 | [给小朋友们分糖果 II](../problems/algorithms/2500-2999/2929_distribute-candies-among-children-ii.md) | Medium | `新题2023+` | 52.3% | 51 | Primary |
| 2930 | [重新排列后包含指定子字符串的字符串数目](../problems/algorithms/2500-2999/2930_number-of-strings-which-can-be-rearranged-to-contain-substring.md) | Medium | `新题2023+` | 64.3% | 22 | Primary |
| 2939 | [最大异或乘积](../problems/algorithms/2500-2999/2939_maximum-xor-product.md) | Medium | `新题2023+` | 33.9% | 21 | Secondary |
| 2946 | [循环移位后的矩阵相似检查](../problems/algorithms/2500-2999/2946_matrix-similarity-after-cyclic-shifts.md) | Easy | `新题2023+` | 72.3% | 25 | Secondary |
| 2954 | [统计感冒序列的数目](../problems/algorithms/2500-2999/2954_count-the-number-of-infection-sequences.md) | Hard | `新题2023+` | 42.4% | 21 | Primary |
| 2961 | [双模幂运算](../problems/algorithms/2500-2999/2961_double-modular-exponentiation.md) | Medium | `新题2023+` | 62.1% | 31 | Primary |
| 2963 | [统计好分割方案的数目](../problems/algorithms/2500-2999/2963_count-the-number-of-good-partitions.md) | Hard | `新题2023+` | 54.6% | 21 | Primary |
| 2965 | [找出缺失和重复的数字](../problems/algorithms/2500-2999/2965_find-missing-and-repeated-values.md) | Easy | `新题2023+` | 83.3% | 33 | Secondary |
| 2967 | [使数组成为等数数组的最小代价](../problems/algorithms/2500-2999/2967_minimum-cost-to-make-array-equalindromic.md) | Medium | `新题2023+` | 25.4% | 18 | Secondary |
| 2999 | [统计强大整数的数目](../problems/algorithms/2500-2999/2999_count-the-number-of-powerful-integers.md) | Hard | `新题2023+` | 45.3% | 79 | Secondary |
| 3001 | [捕获黑皇后需要的最少移动次数](../problems/algorithms/3000-3499/3001_minimum-moves-to-capture-the-queen.md) | Medium | `新题2023+` | 31.6% | 43 | Primary |
| 3014 | [输入单词需要的最少按键次数 I](../problems/algorithms/3000-3499/3014_minimum-number-of-pushes-to-type-word-i.md) | Easy | `新题2023+` | 69.3% | 19 | Secondary |
| 3021 | [Alice 和 Bob 玩鲜花游戏](../problems/algorithms/3000-3499/3021_alice-and-bob-playing-flower-game.md) | Medium | `新题2023+` | 60.2% | 29 | Primary |
| 3024 | [三角形类型](../problems/algorithms/3000-3499/3024_type-of-triangle.md) | Easy | `新题2023+` | 60.7% | 20 | Primary |
| 3025 | [人员站位的方案数 I](../problems/algorithms/3000-3499/3025_find-the-number-of-ways-to-place-people-i.md) | Medium | `新题2023+` | 58.8% | 27 | Secondary |
| 3027 | [人员站位的方案数 II](../problems/algorithms/3000-3499/3027_find-the-number-of-ways-to-place-people-ii.md) | Hard | `新题2023+` | 64.0% | 29 | Secondary |
| 3047 | [求交集区域内的最大正方形面积](../problems/algorithms/3000-3499/3047_find-the-largest-area-of-square-inside-two-rectangles.md) | Medium | `新题2023+` | 63.1% | 31 | Secondary |
| 3079 | [求出加密整数的和](../problems/algorithms/3000-3499/3079_find-the-sum-of-encrypted-integers.md) | Easy | `新题2023+` | 78.4% | 11 | Primary |
| 3084 | [统计以给定字符开头和结尾的子字符串总数](../problems/algorithms/3000-3499/3084_count-substrings-starting-and-ending-with-given-character.md) | Medium | `新题2023+` | 54.1% | 10 | Primary |
| 3091 | [执行操作使数据元素之和大于等于 K](../problems/algorithms/3000-3499/3091_apply-operations-to-make-sum-of-array-greater-than-or-equal-to-k.md) | Medium | `新题2023+` | 51.3% | 11 | Secondary |
| 3099 | [哈沙德数](../problems/algorithms/3000-3499/3099_harshad-number.md) | Easy | `新题2023+` | 84.7% | 33 | Primary |
| 3100 | [换水问题 II](../problems/algorithms/3000-3499/3100_water-bottles-ii.md) | Medium | `新题2023+` | 77.4% | 16 | Primary |
| 3101 | [交替子数组计数](../problems/algorithms/3000-3499/3101_count-alternating-subarrays.md) | Medium | `新题2023+` | 64.3% | 45 | Primary |
| 3102 | [最小化曼哈顿距离](../problems/algorithms/3000-3499/3102_minimize-manhattan-distances.md) | Hard | `新题2023+` | 53.8% | 57 | Secondary |
| 3116 | [单面值组合的第 K 小金额](../problems/algorithms/3000-3499/3116_kth-smallest-amount-with-single-denomination-combination.md) | Hard | `新题2023+` | 37.5% | 28 | Primary |
| 3128 | [直角三角形](../problems/algorithms/3000-3499/3128_right-triangles.md) | Medium | `新题2023+` | 68.5% | 72 | Primary |
| 3153 | [所有数对中数位差之和](../problems/algorithms/3000-3499/3153_sum-of-digit-differences-of-all-pairs.md) | Medium | `新题2023+` | 54.3% | 57 | Primary |
| 3154 | [到达第 K 级台阶的方案数](../problems/algorithms/3000-3499/3154_find-number-of-ways-to-reach-the-k-th-stair.md) | Hard | `新题2023+` | 51.2% | 46 | Secondary |
| 3178 | [找出 K 秒后拿着球的孩子](../problems/algorithms/3000-3499/3178_find-the-child-who-has-the-ball-after-k-seconds.md) | Easy | `新题2023+` | 69.3% | 7 | Primary |
| 3179 | [K 秒后第 N 个元素的值](../problems/algorithms/3000-3499/3179_find-the-n-th-value-after-k-seconds.md) | Medium | `新题2023+` | 59.9% | 12 | Secondary |
| 3190 | [使所有元素都可以被 3 整除的最少操作数](../problems/algorithms/3000-3499/3190_find-minimum-operations-to-make-all-elements-divisible-by-three.md) | Easy | `新题2023+` | 87.6% | 20 | Primary |
| 3222 | [求出硬币游戏的赢家](../problems/algorithms/3000-3499/3222_find-the-winning-player-in-coin-game.md) | Easy | `新题2023+` | 66.6% | 30 | Primary |
| 3227 | [字符串元音游戏](../problems/algorithms/3000-3499/3227_vowels-game-in-a-string.md) | Medium | `新题2023+` | 70.3% | 18 | Primary |
| 3232 | [判断是否可以赢得数字游戏](../problems/algorithms/3000-3499/3232_find-if-digit-game-can-be-won.md) | Easy | `新题2023+` | 86.4% | 28 | Primary |
| 3235 | [判断矩形的两个角落是否可达](../problems/algorithms/3000-3499/3235_check-if-the-rectangle-corner-is-reachable.md) | Hard | `新题2023+` | 40.2% | 51 | Secondary |
| 3250 | [单调数组对的数目 I](../problems/algorithms/3000-3499/3250_find-the-count-of-monotonic-pairs-i.md) | Hard | `新题2023+` | 66.0% | 40 | Secondary |
| 3251 | [单调数组对的数目 II](../problems/algorithms/3000-3499/3251_find-the-count-of-monotonic-pairs-ii.md) | Hard | `新题2023+` | 60.0% | 33 | Secondary |
| 3264 | [K 次乘运算后的最终数组 I](../problems/algorithms/3000-3499/3264_final-array-state-after-k-multiplication-operations-i.md) | Easy | `新题2023+` | 82.1% | 35 | Secondary |
| 3270 | [求出数字答案](../problems/algorithms/3000-3499/3270_find-the-key-of-the-numbers.md) | Easy | `新题2023+` | 84.0% | 19 | Primary |
| 3272 | [统计好整数的数目](../problems/algorithms/3000-3499/3272_find-the-count-of-good-integers.md) | Hard | `新题2023+` | 73.4% | 35 | Primary |
| 3274 | [检查棋盘方格颜色是否相同](../problems/algorithms/3000-3499/3274_check-if-two-chessboard-squares-have-the-same-color.md) | Easy | `新题2023+` | 79.3% | 29 | Primary |
| 3280 | [将日期转换为二进制表示](../problems/algorithms/3000-3499/3280_convert-date-to-binary.md) | Easy | `新题2023+` | 88.0% | 35 | Primary |
| 3283 | [吃掉所有兵需要的最多移动次数](../problems/algorithms/3000-3499/3283_maximum-number-of-moves-to-kill-all-pawns.md) | Hard | `新题2023+` | 53.9% | 18 | Secondary |
| 3289 | [数字小镇中的捣蛋鬼](../problems/algorithms/3000-3499/3289_the-two-sneaky-numbers-of-digitville.md) | Easy | `新题2023+` | 86.4% | 27 | Primary |
| 3296 | [移山所需的最少秒数](../problems/algorithms/3000-3499/3296_minimum-number-of-seconds-to-make-mountain-height-zero.md) | Medium | `新题2023+` | 51.6% | 71 | Secondary |
| 3300 | [替换为数位和以后的最小元素](../problems/algorithms/3000-3499/3300_minimum-element-after-replacement-with-digit-sum.md) | Easy | `新题2023+` | 87.9% | 19 | Primary |
| 3304 | [找出第 K 个字符 I](../problems/algorithms/3000-3499/3304_find-the-k-th-character-in-string-game-i.md) | Easy | `新题2023+` | 77.3% | 31 | Secondary |
| 3307 | [找出第 K 个字符 II](../problems/algorithms/3000-3499/3307_find-the-k-th-character-in-string-game-ii.md) | Hard | `新题2023+` | 53.3% | 37 | Secondary |
| 3317 | [安排活动的方案数](../problems/algorithms/3000-3499/3317_find-the-number-of-possible-ways-for-an-event.md) | Hard | `新题2023+` | 54.6% | 13 | Primary |
| 3335 | [字符串转换后的长度 I](../problems/algorithms/3000-3499/3335_total-characters-in-string-after-transformations-i.md) | Medium | `新题2023+` | 47.5% | 53 | Secondary |
| 3337 | [字符串转换后的长度 II](../problems/algorithms/3000-3499/3337_total-characters-in-string-after-transformations-ii.md) | Hard | `新题2023+` | 54.4% | 28 | Secondary |
| 3343 | [统计平衡排列的数目](../problems/algorithms/3000-3499/3343_count-number-of-balanced-permutations.md) | Hard | `新题2023+` | 52.3% | 33 | Primary |
| 3345 | [最小可整除数位乘积 I](../problems/algorithms/3000-3499/3345_smallest-divisible-digit-product-i.md) | Easy | `新题2023+` | 69.2% | 11 | Primary |
| 3352 | [统计小于 N 的 K 可约简整数](../problems/algorithms/3000-3499/3352_count-k-reducible-numbers-less-than-n.md) | Hard | `新题2023+` | 52.2% | 7 | Primary |
| 3360 | [移除石头游戏](../problems/algorithms/3000-3499/3360_stone-removal-game.md) | Easy | `新题2023+` | 62.8% | 11 | Primary |
| 3370 | [仅含置位位的最小整数](../problems/algorithms/3000-3499/3370_smallest-number-with-all-set-bits.md) | Easy | `新题2023+` | 83.2% | 24 | Secondary |
| 3380 | [用点构造面积最大的矩形 I](../problems/algorithms/3000-3499/3380_maximum-area-rectangle-with-point-constraints-i.md) | Medium | `新题2023+` | 54.0% | 3 | Secondary |
| 3382 | [用点构造面积最大的矩形 II](../problems/algorithms/3000-3499/3382_maximum-area-rectangle-with-point-constraints-ii.md) | Hard | `新题2023+` | 28.8% | 9 | Secondary |
| 3395 | [唯一中间众数子序列 I](../problems/algorithms/3000-3499/3395_subsequences-with-a-unique-middle-mode-i.md) | Hard | `新题2023+` | 42.2% | 5 | Primary |
| 3404 | [统计特殊子序列的数目](../problems/algorithms/3000-3499/3404_count-special-subsequences.md) | Medium | `新题2023+` | 43.0% | 22 | Primary |
| 3405 | [统计恰好有 K 个相等相邻元素的数组数目](../problems/algorithms/3000-3499/3405_count-the-number-of-arrays-with-k-matching-adjacent-elements.md) | Hard | `新题2023+` | 58.5% | 32 | Primary |
| 3426 | [所有安放棋子方案的曼哈顿距离](../problems/algorithms/3000-3499/3426_manhattan-distances-of-all-arrangements-of-pieces.md) | Hard | `新题2023+` | 56.4% | 7 | Primary |
| 3428 | [最多 K 个元素的子序列的最值之和](../problems/algorithms/3000-3499/3428_maximum-and-minimum-sums-of-at-most-size-k-subsequences.md) | Medium | `新题2023+` | 31.9% | 13 | Primary |
| 3430 | [最多 K 个元素的子数组的最值之和](../problems/algorithms/3000-3499/3430_maximum-and-minimum-sums-of-at-most-size-k-subarrays.md) | Hard | `新题2023+` | 41.3% | 12 | Secondary |
| 3432 | [统计元素和差值为偶数的分区方案](../problems/algorithms/3000-3499/3432_count-partitions-with-even-sum-difference.md) | Easy | `新题2023+` | 87.7% | 19 | Secondary |
| 3433 | [统计用户被提及情况](../problems/algorithms/3000-3499/3433_count-mentions-per-user.md) | Medium | `新题2023+` | 51.6% | 23 | Secondary |
| 3443 | [K 次修改后的最大曼哈顿距离](../problems/algorithms/3000-3499/3443_maximum-manhattan-distance-after-k-changes.md) | Medium | `新题2023+` | 61.3% | 32 | Primary |
| 3461 | [判断操作后字符串中的数字是否相等 I](../problems/algorithms/3000-3499/3461_check-if-digits-are-equal-in-string-after-operations-i.md) | Easy | `新题2023+` | 77.4% | 17 | Primary |
| 3463 | [判断操作后字符串中的数字是否相等 II](../problems/algorithms/3000-3499/3463_check-if-digits-are-equal-in-string-after-operations-ii.md) | Hard | `新题2023+` | 28.5% | 17 | Primary |
| 3464 | [正方形上的点之间的最大距离](../problems/algorithms/3000-3499/3464_maximize-the-distance-between-points-on-a-square.md) | Hard | `新题2023+` | 57.6% | 37 | Secondary |
| 3468 | [可行数组的数目](../problems/algorithms/3000-3499/3468_find-the-number-of-copy-arrays.md) | Medium | `新题2023+` | 50.5% | 10 | Primary |
| 3470 | [全排列 IV](../problems/algorithms/3000-3499/3470_permutations-iv.md) | Hard | `新题2023+` | 42.9% | 4 | Primary |
| 3492 | [船上可以装载的最大集装箱数量](../problems/algorithms/3000-3499/3492_maximum-containers-on-a-ship.md) | Easy | `新题2023+` | 82.4% | 5 | Primary |
| 3495 | [使数组元素都变为零的最少操作次数](../problems/algorithms/3000-3499/3495_minimum-operations-to-make-array-elements-zero.md) | Hard | `新题2023+` | 52.9% | 29 | Secondary |
| 3512 | [使数组和能被 K 整除的最少操作次数](../problems/algorithms/3500-3999/3512_minimum-operations-to-make-array-sum-divisible-by-k.md) | Easy | `新题2023+` | 89.5% | 16 | Primary |
| 3513 | [不同 XOR 三元组的数目 I](../problems/algorithms/3500-3999/3513_number-of-unique-xor-triplets-i.md) | Medium | `新题2023+` | 58.0% | 19 | Secondary |
| 3514 | [不同 XOR 三元组的数目 II](../problems/algorithms/3500-3999/3514_number-of-unique-xor-triplets-ii.md) | Medium | `新题2023+` | 53.3% | 16 | Secondary |
| 3516 | [找到最近的人](../problems/algorithms/3500-3999/3516_find-closest-person.md) | Easy | `新题2023+` | 87.4% | 21 | Primary |
| 3518 | [最小回文排列 II](../problems/algorithms/3500-3999/3518_smallest-palindromic-rearrangement-ii.md) | Hard | `新题2023+` | 41.4% | 22 | Primary |
| 3519 | [统计逐位非递减的整数](../problems/algorithms/3500-3999/3519_count-numbers-with-non-decreasing-digits.md) | Hard | `新题2023+` | 56.9% | 7 | Secondary |
| 3524 | [求出数组的 X 值 I](../problems/algorithms/3500-3999/3524_find-x-value-of-array-i.md) | Medium | `新题2023+` | 60.5% | 35 | Secondary |
| 3525 | [求出数组的 X 值 II](../problems/algorithms/3500-3999/3525_find-x-value-of-array-ii.md) | Hard | `新题2023+` | 62.9% | 26 | Secondary |
| 3536 | [两个数字的最大乘积](../problems/algorithms/3500-3999/3536_maximum-product-of-two-digits.md) | Easy | `新题2023+` | 81.7% | 9 | Primary |
| 3539 | [魔法序列的数组乘积之和](../problems/algorithms/3500-3999/3539_find-sum-of-array-product-of-magical-sequences.md) | Hard | `新题2023+` | 70.0% | 25 | Secondary |
| 3547 | [图中边值的最大和](../problems/algorithms/3500-3999/3547_maximum-sum-of-edge-values-in-a-graph.md) | Hard | `新题2023+` | 49.7% | 1 | Secondary |
| 3550 | [数位和等于下标的最小下标](../problems/algorithms/3500-3999/3550_smallest-index-with-digit-sum-equal-to-index.md) | Easy | `新题2023+` | 83.5% | 19 | Primary |
| 3558 | [给边赋权值的方案数 I](../problems/algorithms/3500-3999/3558_number-of-ways-to-assign-edge-weights-i.md) | Medium | `新题2023+` | 58.7% | 31 | Secondary |
| 3560 | [木材运输的最小成本](../problems/algorithms/3500-3999/3560_find-minimum-log-transportation-cost.md) | Easy | `新题2023+` | 51.7% | 5 | Primary |
| 3577 | [统计计算机解锁顺序排列数](../problems/algorithms/3500-3999/3577_count-the-number-of-computer-unlocking-permutations.md) | Medium | `新题2023+` | 63.6% | 29 | Primary |
| 3588 | [找到最大三角形面积](../problems/algorithms/3500-3999/3588_find-maximum-area-of-a-triangle.md) | Medium | `新题2023+` | 46.9% | 2 | Secondary |
| 3602 | [十六进制和三十六进制转化](../problems/algorithms/3500-3999/3602_hexadecimal-and-hexatrigesimal-conversion.md) | Easy | `新题2023+` | 82.0% | 2 | Primary |
| 3609 | [到达目标点的最小移动次数](../problems/algorithms/3500-3999/3609_minimum-moves-to-reach-target-in-grid.md) | Hard | `新题2023+` | 33.1% | 4 | Primary |
| 3621 | [位计数深度为 K 的整数数目 I](../problems/algorithms/3500-3999/3621_number-of-integers-with-popcount-depth-equal-to-k-i.md) | Hard | `新题2023+` | 45.8% | 3 | Secondary |
| 3622 | [判断整除性](../problems/algorithms/3500-3999/3622_check-divisibility-by-digit-sum-and-product.md) | Easy | `新题2023+` | 71.2% | 10 | Primary |
| 3623 | [统计梯形的数目 I](../problems/algorithms/3500-3999/3623_count-number-of-trapezoids-i.md) | Medium | `新题2023+` | 44.0% | 44 | Secondary |
| 3625 | [统计梯形的数目 II](../problems/algorithms/3500-3999/3625_count-number-of-trapezoids-ii.md) | Hard | `新题2023+` | 47.7% | 24 | Secondary |
| 3630 | [划分数组得到最大异或运算和与运算之和](../problems/algorithms/3500-3999/3630_partition-array-for-maximum-xor-and-and.md) | Hard | `新题2023+` | 44.3% | 8 | Secondary |
| 3648 | [覆盖网格的最少传感器数目](../problems/algorithms/3500-3999/3648_minimum-sensors-to-cover-grid.md) | Medium | `新题2023+` | 70.1% | 9 | Primary |
| 3663 | [出现频率最低的数字](../problems/algorithms/3500-3999/3663_find-the-least-frequent-digit.md) | Easy | `新题2023+` | 71.9% | 2 | Primary |
| 3666 | [使二进制字符串全为 1 的最少操作次数](../problems/algorithms/3500-3999/3666_minimum-operations-to-equalize-binary-string.md) | Hard | `新题2023+` | 44.7% | 28 | Secondary |
| 3677 | [统计二进制回文数字的数目](../problems/algorithms/3500-3999/3677_count-binary-palindromic-numbers.md) | Hard | `新题2023+` | 31.8% | 2 | Secondary |
| 3680 | [生成赛程](../problems/algorithms/3500-3999/3680_generate-schedule.md) | Medium | `新题2023+` | 46.2% | 8 | Secondary |
| 3681 | [子序列最大 XOR 值](../problems/algorithms/3500-3999/3681_maximum-xor-of-subsequences.md) | Hard | `新题2023+` | 63.1% | 7 | Secondary |
| 3697 | [计算十进制表示](../problems/algorithms/3500-3999/3697_compute-decimal-representation.md) | Easy | `新题2023+` | 62.0% | 2 | Primary |
| 3704 | [统计和为 N 的无零数对](../problems/algorithms/3500-3999/3704_count-no-zero-pairs-that-sum-to-n.md) | Hard | `新题2023+` | 34.8% | 5 | Secondary |
| 3723 | [数位平方和的最大值](../problems/algorithms/3500-3999/3723_maximize-sum-of-squares-of-digits.md) | Medium | `新题2023+` | 66.6% | 13 | Secondary |
| 3726 | [移除十进制表示中的所有零](../problems/algorithms/3500-3999/3726_remove-zeros-in-decimal-representation.md) | Easy | `新题2023+` | 76.2% | 2 | Primary |
| 3732 | [一次替换后的三元素最大乘积](../problems/algorithms/3500-3999/3732_maximum-product-of-three-elements-after-one-replacement.md) | Medium | `新题2023+` | 62.0% | 4 | Secondary |
| 3733 | [完成所有送货任务的最少时间](../problems/algorithms/3500-3999/3733_minimum-time-to-complete-all-deliveries.md) | Medium | `新题2023+` | 44.8% | 6 | Secondary |
| 3736 | [最小操作次数使数组元素相等 III](../problems/algorithms/3500-3999/3736_minimum-moves-to-equal-array-elements-iii.md) | Easy | `新题2023+` | 89.2% | 16 | Primary |
| 3747 | [统计移除零后不同整数的数目](../problems/algorithms/3500-3999/3747_count-distinct-integers-after-removing-zeros.md) | Medium | `新题2023+` | 35.0% | 15 | Secondary |
| 3750 | [最少翻转次数得到反转二进制字符串](../problems/algorithms/3500-3999/3750_minimum-number-of-flips-to-reverse-binary-string.md) | Easy | `新题2023+` | 81.1% | 1 | Secondary |
| 3751 | [范围内总波动值 I](../problems/algorithms/3500-3999/3751_total-waviness-of-numbers-in-range-i.md) | Medium | `新题2023+` | 84.1% | 10 | Secondary |
| 3752 | [字典序最小和为目标值且绝对值是排列的数组](../problems/algorithms/3500-3999/3752_lexicographically-smallest-negated-permutation-that-sums-to-target.md) | Medium | `新题2023+` | 38.6% | 7 | Secondary |
| 3753 | [范围内总波动值 II](../problems/algorithms/3500-3999/3753_total-waviness-of-numbers-in-range-ii.md) | Hard | `新题2023+` | 61.9% | 27 | Secondary |
| 3754 | [连接非零数字并乘以其数字和 I](../problems/algorithms/3500-3999/3754_concatenate-non-zero-digits-and-multiply-by-sum-i.md) | Easy | `新题2023+` | 68.2% | 11 | Primary |
| 3756 | [连接非零数字并乘以其数字和 II](../problems/algorithms/3500-3999/3756_concatenate-non-zero-digits-and-multiply-by-sum-ii.md) | Medium | `新题2023+` | 41.8% | 35 | Secondary |
| 3757 | [有效子序列的数量](../problems/algorithms/3500-3999/3757_number-of-effective-subsequences.md) | Hard | `新题2023+` | 57.8% | 5 | Secondary |
| 3761 | [镜像对之间最小绝对距离](../problems/algorithms/3500-3999/3761_minimum-absolute-distance-between-mirror-pairs.md) | Medium | `新题2023+` | 61.5% | 29 | Primary |
| 3762 | [使数组元素相等的最小操作次数](../problems/algorithms/3500-3999/3762_minimum-operations-to-equalize-subarrays.md) | Hard | `新题2023+` | 47.3% | 11 | Secondary |
| 3782 | [交替删除操作后最后剩下的整数](../problems/algorithms/3500-3999/3782_last-remaining-integer-after-alternating-deletion-operations.md) | Hard | `新题2023+` | 68.6% | 9 | Primary |
| 3783 | [整数的镜像距离](../problems/algorithms/3500-3999/3783_mirror-distance-of-an-integer.md) | Easy | `新题2023+` | 87.8% | 9 | Primary |
| 3789 | [采购的最小花费](../problems/algorithms/3500-3999/3789_minimum-cost-to-acquire-required-items.md) | Medium | `新题2023+` | 52.0% | 17 | Secondary |
| 3790 | [最小全 1 倍数](../problems/algorithms/3500-3999/3790_smallest-all-ones-multiple.md) | Medium | `新题2023+` | 48.3% | 8 | Primary |
| 3805 | [统计凯撒加密对数目](../problems/algorithms/3500-3999/3805_count-caesar-cipher-pairs.md) | Medium | `新题2023+` | 67.6% | 20 | Primary |
| 3821 | [二进制中恰好K个1的第N小整数](../problems/algorithms/3500-3999/3821_find-nth-smallest-integer-with-k-one-bits.md) | Hard | `新题2023+` | 55.4% | 6 | Secondary |
| 3828 | [删除子数组后的最终元素](../problems/algorithms/3500-3999/3828_final-element-after-subarray-deletions.md) | Medium | `新题2023+` | 58.2% | 8 | Primary |
| 3848 | [阶数数字排列](../problems/algorithms/3500-3999/3848_check-digitorial-permutation.md) | Medium | `新题2023+` | 54.0% | 3 | Primary |
| 3855 | [给定范围内 K 位数字之和](../problems/algorithms/3500-3999/3855_sum-of-k-digit-numbers-in-a-range.md) | Hard | `新题2023+` | 52.1% | 5 | Primary |
| 3857 | [拆分到 1 的最小总代价](../problems/algorithms/3500-3999/3857_minimum-cost-to-split-into-ones.md) | Medium | `新题2023+` | 79.9% | 3 | Secondary |
| 3869 | [统计区间内奇妙数的数目](../problems/algorithms/3500-3999/3869_count-fancy-numbers-in-a-range.md) | Hard | `新题2023+` | 45.8% | 2 | Secondary |
| 3870 | [统计范围内的逗号](../problems/algorithms/3500-3999/3870_count-commas-in-range.md) | Easy | `新题2023+` | 76.7% | 17 | Primary |
| 3871 | [统计范围内的逗号 II](../problems/algorithms/3500-3999/3871_count-commas-in-range-ii.md) | Medium | `新题2023+` | 51.5% | 23 | Primary |
| 3875 | [构造奇偶一致的数组 I](../problems/algorithms/3500-3999/3875_construct-uniform-parity-array-i.md) | Easy | `新题2023+` | 83.6% | 12 | Primary |
| 3876 | [构造奇偶一致的数组 II](../problems/algorithms/3500-3999/3876_construct-uniform-parity-array-ii.md) | Medium | `新题2023+` | 65.0% | 12 | Primary |
| 3881 | [恰好看到 K 个人的方向选择](../problems/algorithms/3500-3999/3881_direction-assignments-with-exactly-k-visible-people.md) | Medium | `新题2023+` | 34.9% | 4 | Primary |
| 3886 | [可排序整数求和](../problems/algorithms/3500-3999/3886_sum-of-sortable-integers.md) | Hard | `新题2023+` | 57.2% | 21 | Primary |
| 3894 | [交通信号灯的颜色](../problems/algorithms/3500-3999/3894_traffic-signal-color.md) | Easy | `新题2023+` | 83.0% | 1 | Primary |
| 3895 | [统计数字出现总次数](../problems/algorithms/3500-3999/3895_count-digit-appearances.md) | Medium | `新题2023+` | 86.9% | 4 | Primary |
| 3899 | [三角形的内角度数](../problems/algorithms/3500-3999/3899_angles-of-a-triangle.md) | Medium | `新题2023+` | 63.9% | 2 | Secondary |
| 3908 | [有效数字整数](../problems/algorithms/3500-3999/3908_valid-digit-number.md) | Easy | `新题2023+` | 79.3% | 0 | Primary |
| 3932 | [统计区间内的完全 K 次幂数量](../problems/algorithms/3500-3999/3932_count-k-th-roots-in-a-range.md) | Medium | `新题2023+` | 30.0% | 7 | Secondary |
| 3945 | [计算数字频率得分](../problems/algorithms/3500-3999/3945_digit-frequency-score.md) | Easy | `新题2023+` | 88.6% | 1 | Primary |
| 3959 | [判定好整数](../problems/algorithms/3500-3999/3959_check-good-integer.md) | Easy | `新题2023+` | 82.8% | 1 | Primary |
| 3966 | [统计范围内的好整数](../problems/algorithms/3500-3999/3966_count-good-integers-in-a-range.md) | Hard | `新题2023+` | 63.3% | 0 | Secondary |
| 3968 | [移动后的最大曼哈顿距离](../problems/algorithms/3500-3999/3968_maximum-manhattan-distance-after-all-moves.md) | Medium | `新题2023+` | 77.7% | 2 | Primary |
| 3971 | [最大总价值](../problems/algorithms/3500-3999/3971_maximum-total-value.md) | Hard | `新题2023+` | 58.8% | 4 | Secondary |
| 3982 | [最大数字范围的整数之和](../problems/algorithms/3500-3999/3982_sum-of-integers-with-maximum-digit-range.md) | Easy | `新题2023+` | 78.9% | 1 | Primary |
| 3986 | [统计起止时间经过的秒数](../problems/algorithms/3500-3999/3986_number-of-elapsed-seconds-between-two-times.md) | Easy | `新题2023+` | 83.8% | 3 | Secondary |
| 3987 | [处理所有元素的成本](../problems/algorithms/3500-3999/3987_minimum-total-cost-to-process-all-elements.md) | Medium | `新题2023+` | 31.7% | 0 | Primary |
| 3988 | [创建一个恰好有 K 条路径的网格图 I](../problems/algorithms/3500-3999/3988_create-grid-with-exactly-k-paths-i.md) | Medium | `新题2023+` | 43.1% | 6 | Primary |
| 3993 | [交替数列的最大元素](../problems/algorithms/3500-3999/3993_maximum-value-of-an-alternating-sequence.md) | Medium | `新题2023+` | 43.3% | 0 | Secondary |
| 3996 | [偶数次骑士移动](../problems/algorithms/3500-3999/3996_even-number-of-knight-moves.md) | Easy | `新题2023+` | 78.2% | 3 | Primary |
| 4000 | [给定数位和的最大整数](../problems/algorithms/4000-4499/4000_largest-integer-with-given-digit-sum.md) | Easy | `新题2023+` | 60.5% | 1 | Secondary |
| 4002 | [统计有效序列数目](../problems/algorithms/4000-4499/4002_count-valid-sequences.md) | Medium | `新题2023+` | 49.4% | 6 | Primary |
| 4021 | [得到旋转回文字符串的最少操作次数 I](../problems/algorithms/4000-4499/4021_minimum-operations-to-make-a-rotated-palindrome-i.md) | Medium | `新题2023+` | 69.7% | 1 | Primary |
| 4022 | [无限字符串里第 K 个数字](../problems/algorithms/4000-4499/4022_k-th-digit-in-infinite-string.md) | Medium | `新题2023+` | 46.2% | 1 | Secondary |
| 4034 | [象到达目标格子的最少移动步数](../problems/algorithms/4000-4499/4034_minimum-bishop-moves-to-reach-target.md) | Medium | `新题2023+` | 70.3% | 3 | Primary |
| 4039 | [解码值之和](../problems/algorithms/4000-4499/4039_sum-of-decoded-numbers.md) | Medium | `新题2023+` | 49.2% | 1 | Secondary |
| 4050 | [得到恰好 N 分的最少天数](../problems/algorithms/4000-4499/4050_minimum-days-to-score-exactly-n-points.md) | Medium | `新题2023+` | 53.4% | 6 | Secondary |
| 4061 | [皇后到达目标格子的最少移动步数](../problems/algorithms/4000-4499/4061_minimum-queen-moves-to-reach-target.md) | Easy | `新题2023+` | 60.1% | 2 | Primary |
| LCP 06 | [拿硬币](../problems/cn_special/LCP/LCP_06_na-ying-bi.md) | Easy | `未刷` | 84.3% | 135 | Primary |
| LCP 11 | [期望个数统计](../problems/cn_special/LCP/LCP_11_qi-wang-ge-shu-tong-ji.md) | Easy | `未刷` | 73.0% | 42 | Secondary |
| LCP 15 | [游乐园的迷宫](../problems/cn_special/LCP/LCP_15_you-le-yuan-de-mi-gong.md) | Hard | `未刷` | 62.1% | 25 | Secondary |
| LCP 16 | [游乐园的游览计划](../problems/cn_special/LCP/LCP_16_you-le-yuan-de-you-lan-ji-hua.md) | Hard | `未刷` | 38.1% | 32 | Secondary |
| LCP 17 | [速算机器人](../problems/cn_special/LCP/LCP_17_nGK0Fy.md) | Easy | `未刷` | 79.7% | 52 | Primary |
| LCP 22 | [黑白方格画](../problems/cn_special/LCP/LCP_22_ccw6C7.md) | Easy | `未刷` | 36.3% | 75 | Primary |
| LCP 24 | [数字游戏](../problems/cn_special/LCP/LCP_24_5TxKeK.md) | Hard | `未刷` | 58.9% | 92 | Secondary |
| LCP 25 | [古董键盘](../problems/cn_special/LCP/LCP_25_Uh984O.md) | Hard | `未刷` | 40.2% | 38 | Primary |
| LCP 27 | [黑盒光线反射](../problems/cn_special/LCP/LCP_27_IQvJ9i.md) | Hard | `未刷` | 36.3% | 22 | Secondary |
| LCP 29 | [乐团站位](../problems/cn_special/LCP/LCP_29_SNJvJP.md) | Medium | `未刷` | 21.8% | 79 | Primary |
| LCP 37 | [最小矩形面积](../problems/cn_special/LCP/LCP_37_zui-xiao-ju-xing-mian-ji.md) | Hard | `未刷` | 25.2% | 27 | Secondary |
| LCP 42 | [玩具套圈](../problems/cn_special/LCP/LCP_42_vFjcfV.md) | Hard | `未刷` | 30.4% | 18 | Secondary |
| LCP 46 | [志愿者调配](../problems/cn_special/LCP/LCP_46_05ZEDJ.md) | Medium | `未刷` | 48.3% | 13 | Secondary |
| LCP 48 | [无限棋局](../problems/cn_special/LCP/LCP_48_fsa7oZ.md) | Hard | `未刷` | 29.9% | 12 | Primary |
| LCP 70 | [沙地治理](../problems/cn_special/LCP/LCP_70_XxZZjK.md) | Hard | `未刷` | 33.5% | 10 | Primary |
| LCR 001 | [两数相除](../problems/cn_special/LCR/LCR_001_xoh6Oh.md) | Easy | `未刷` | 21.3% | 308 | Primary |
| LCR 002 | [二进制求和](../problems/cn_special/LCR/LCR_002_JFETK5.md) | Easy | `未刷` | 54.0% | 91 | Secondary |
| LCR 025 | [两数相加 II](../problems/cn_special/LCR/LCR_025_lMSNwu.md) | Medium | `未刷` | 58.3% | 114 | Primary |
| LCR 030 | [O(1) 时间插入、删除和获取随机元素](../problems/cn_special/LCR/LCR_030_FortPu.md) | Medium | `未刷` | 54.1% | 83 | Secondary |
| LCR 035 | [最小时间差](../problems/cn_special/LCR/LCR_035_569nqc.md) | Medium | `未刷` | 66.4% | 54 | Secondary |
| LCR 036 | [逆波兰表达式求值](../problems/cn_special/LCR/LCR_036_8Zf90G.md) | Medium | `未刷` | 55.8% | 67 | Primary |
| LCR 071 | [按权重随机选择](../problems/cn_special/LCR/LCR_071_cuyjEf.md) | Medium | `未刷` | 51.1% | 63 | Secondary |
| LCR 072 | [x 的平方根](../problems/cn_special/LCR/LCR_072_jJ0w9p.md) | Easy | `未刷` | 43.0% | 73 | Secondary |
| LCR 098 | [不同路径](../problems/cn_special/LCR/LCR_098_2AoeFn.md) | Medium | `未刷` | 75.2% | 66 | Primary |
| LCR 101 | [分割等和子集](../problems/cn_special/LCR/LCR_101_NUPfPr.md) | Easy | `未刷` | 48.6% | 102 | Primary |
| LCR 127 | [跳跃训练](../problems/cn_special/LCR/LCR_127_qing-wa-tiao-tai-jie-wen-ti-lcof.md) | Easy | `未刷` | 45.0% | 428 | Secondary |
| LCR 131 | [砍竹子 I](../problems/cn_special/LCR/LCR_131_jian-sheng-zi-lcof.md) | Medium | `未刷` | 57.4% | 633 | Secondary |
| LCR 132 | [砍竹子 II](../problems/cn_special/LCR/LCR_132_jian-sheng-zi-ii-lcof.md) | Medium | `未刷` | 31.2% | 274 | Secondary |
| LCR 134 | [Pow(x, n)](../problems/cn_special/LCR/LCR_134_shu-zhi-de-zheng-shu-ci-fang-lcof.md) | Medium | `未刷` | 35.3% | 447 | Primary |
| LCR 135 | [报数](../problems/cn_special/LCR/LCR_135_da-yin-cong-1dao-zui-da-de-nwei-shu-lcof.md) | Easy | `未刷` | 77.6% | 320 | Primary |
| LCR 162 | [数字 1 的个数](../problems/cn_special/LCR/LCR_162_1nzheng-shu-zhong-1chu-xian-de-ci-shu-lcof.md) | Hard | `未刷` | 50.4% | 479 | Secondary |
| LCR 163 | [找到第 k 位数字](../problems/cn_special/LCR/LCR_163_shu-zi-xu-lie-zhong-mou-yi-wei-de-shu-zi-lcof.md) | Medium | `未刷` | 43.1% | 372 | Secondary |
| LCR 168 | [丑数](../problems/cn_special/LCR/LCR_168_chou-shu-lcof.md) | Medium | `未刷` | 63.9% | 525 | Secondary |
| LCR 173 | [点名](../problems/cn_special/LCR/LCR_173_que-shi-de-shu-zi-lcof.md) | Easy | `未刷` | 44.7% | 450 | Secondary |
| LCR 180 | [文件组合](../problems/cn_special/LCR/LCR_180_he-wei-sde-lian-xu-zheng-shu-xu-lie-lcof.md) | Easy | `未刷` | 70.3% | 587 | Primary |
| LCR 182 | [动态口令](../problems/cn_special/LCR/LCR_182_zuo-xuan-zhuan-zi-fu-chuan-lcof.md) | Easy | `未刷` | 85.3% | 489 | Primary |
| LCR 185 | [统计结果概率](../problems/cn_special/LCR/LCR_185_nge-tou-zi-de-dian-shu-lcof.md) | Medium | `未刷` | 58.1% | 608 | Secondary |
| LCR 187 | [破冰游戏](../problems/cn_special/LCR/LCR_187_yuan-quan-zhong-zui-hou-sheng-xia-de-shu-zi-lcof.md) | Easy | `未刷` | 65.1% | 890 | Primary |
| LCR 190 | [加密运算](../problems/cn_special/LCR/LCR_190_bu-yong-jia-jian-cheng-chu-zuo-jia-fa-lcof.md) | Easy | `未刷` | 60.9% | 477 | Secondary |
| LCS 01 | [下载插件](../problems/cn_special/LCS/LCS_01_Ju9Xwi.md) | Easy | `未刷` | 53.6% | 53 | Secondary |
| 面试题 01.07 | [旋转矩阵](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_01_07_rotate-matrix-lcci.md) | Medium | `未刷` | 71.7% | 309 | Secondary |
| 面试题 02.05 | [链表求和](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_02_05_sum-lists-lcci.md) | Medium | `未刷` | 47.2% | 208 | Primary |
| 面试题 05.02 | [二进制数转字符串](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_05_02_binary-number-to-string-lcci.md) | Medium | `未刷` | 76.9% | 149 | Secondary |
| 面试题 05.08 | [绘制直线](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_05_08_draw-line-lcci.md) | Medium | `未刷` | 53.8% | 31 | Secondary |
| 面试题 08.01 | [三步问题](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_08_01_three-steps-problem-lcci.md) | Easy | `未刷` | 36.5% | 133 | Secondary |
| 面试题 08.05 | [递归乘法](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_08_05_recursive-mulitply-lcci.md) | Medium | `未刷` | 65.3% | 126 | Secondary |
| 面试题 08.11 | [硬币](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_08_11_coin-lcci.md) | Medium | `未刷` | 49.8% | 299 | Secondary |
| 面试题 16.01 | [交换数字](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_16_01_swap-numbers-lcci.md) | Medium | `未刷` | 80.2% | 112 | Secondary |
| 面试题 16.03 | [交点](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_16_03_intersection-lcci.md) | Hard | `未刷` | 44.8% | 90 | Secondary |
| 面试题 16.05 | [阶乘尾数](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_16_05_factorial-zeros-lcci.md) | Easy | `未刷` | 42.0% | 105 | Primary |
| 面试题 16.07 | [最大数值](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_16_07_maximum-lcci.md) | Easy | `未刷` | 74.8% | 161 | Secondary |
| 面试题 16.08 | [整数的英语表示](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_16_08_english-int-lcci.md) | Hard | `未刷` | 40.6% | 27 | Primary |
| 面试题 16.09 | [运算](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_16_09_operations-lcci.md) | Medium | `未刷` | 58.1% | 33 | Secondary |
| 面试题 16.11 | [跳水板](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_16_11_diving-board-lcci.md) | Easy | `未刷` | 43.7% | 123 | Primary |
| 面试题 16.13 | [平分正方形](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_16_13_bisect-squares-lcci.md) | Medium | `未刷` | 45.2% | 22 | Secondary |
| 面试题 16.14 | [最佳直线](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_16_14_best-line-lcci.md) | Medium | `未刷` | 55.5% | 33 | Secondary |
| 面试题 16.18 | [模式匹配](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_16_18_pattern-matching-lcci.md) | Medium | `未刷` | 34.1% | 156 | Primary |
| 面试题 16.26 | [计算器](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_16_26_calculator-lcci.md) | Medium | `未刷` | 41.0% | 120 | Secondary |
| 面试题 17.01 | [不用加号的加法](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_17_01_add-without-plus-lcci.md) | Easy | `未刷` | 64.6% | 108 | Secondary |
| 面试题 17.04 | [消失的数字](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_17_04_missing-number-lcci.md) | Easy | `未刷` | 58.0% | 135 | Secondary |
| 面试题 17.06 | [2出现的次数](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_17_06_number-of-2s-in-range-lcci.md) | Hard | `未刷` | 50.8% | 89 | Secondary |
| 面试题 17.09 | [第 k 个数](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_17_09_get-kth-magic-number-lcci.md) | Medium | `未刷` | 55.3% | 261 | Secondary |
