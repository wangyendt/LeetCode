---
id: "3621"
slug: "number-of-integers-with-popcount-depth-equal-to-k-i"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","math","dynamic-programming","combinatorics"]
ac_rate: 45.76768046903628
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/number-of-integers-with-popcount-depth-equal-to-k-i/"
leetcode_com_url: "https://leetcode.com/problems/number-of-integers-with-popcount-depth-equal-to-k-i/"
---

# 3621. 位计数深度为 K 的整数数目 I / Number of Integers With Popcount-Depth Equal to K I

## 中文题目

给你两个整数 `n` 和 `k`。

对于任意正整数 `x`，定义以下序列：

- `p0 = x`
- `pi+1 = popcount(pi)`，对于所有 `i >= 0`，其中 `popcount(y)` 是 `y` 的二进制表示中 1 的数量。

这个序列最终会达到值 1。

`x` 的 **popcount-depth** （位计数深度）定义为使得 `pd = 1` 的 **最小** 整数 `d >= 0`。

例如，如果 `x = 7`（二进制表示 `"111"`）。那么，序列是：`7 → 3 → 2 → 1`，所以 7 的 popcount-depth 是 3。

你的任务是确定范围 `[1, n]` 中 popcount-depth **恰好** 等于 `k` 的整数数量。

返回这些整数的数量。

**示例 1:**

**输入:** n = 4, k = 1

**输出:** 2

**解释:**

在范围 `[1, 4]` 中，以下整数的 popcount-depth 恰好等于 1：

| x | 二进制 | 序列 |
| --- | --- | --- |
| 2 | `"10"` | `2 → 1` |
| 4 | `"100"` | `4 → 1` |

因此，答案是 2。

**示例 2:**

**输入:** n = 7, k = 2

**输出:** 3

**解释:**

在范围 `[1, 7]` 中，以下整数的 popcount-depth 恰好等于 2：

| x | 二进制 | 序列 |
| --- | --- | --- |
| 3 | `"11"` | `3 → 2 → 1` |
| 5 | `"101"` | `5 → 2 → 1` |
| 6 | `"110"` | `6 → 2 → 1` |

因此，答案是 3。

**提示:**

- `1 <= n <= 1015`
- `0 <= k <= 5`

## English Statement

You are given two integers `n` and `k`.

For any positive integer `x`, define the following sequence:

- `p0 = x`
- `pi+1 = popcount(pi)` for all `i >= 0`, where `popcount(y)` is the number of set bits (1's) in the binary representation of `y`.

This sequence will eventually reach the value 1.

The **popcount-depth** of `x` is defined as the **smallest** integer `d >= 0` such that `pd = 1`.

For example, if `x = 7` (binary representation `"111"`). Then, the sequence is: `7 → 3 → 2 → 1`, so the popcount-depth of 7 is 3.

Your task is to determine the number of integers in the range `[1, n]` whose popcount-depth is **exactly** equal to `k`.

Return the number of such integers.

**Example 1:**

**Input:** n = 4, k = 1

**Output:** 2

**Explanation:**

The following integers in the range `[1, 4]` have popcount-depth exactly equal to 1:

| x | Binary | Sequence |
| --- | --- | --- |
| 2 | `"10"` | `2 → 1` |
| 4 | `"100"` | `4 → 1` |

Thus, the answer is 2.

**Example 2:**

**Input:** n = 7, k = 2

**Output:** 3

**Explanation:**

The following integers in the range `[1, 7]` have popcount-depth exactly equal to 2:

| x | Binary | Sequence |
| --- | --- | --- |
| 3 | `"11"` | `3 → 2 → 1` |
| 5 | `"101"` | `5 → 2 → 1` |
| 6 | `"110"` | `6 → 2 → 1` |

Thus, the answer is 3.

**Constraints:**

- `1 <= n <= 1015`
- `0 <= k <= 5`

## Hints

- Use digit dynamic programming on the binary representation of `n`: let `dp[pos][ones][tight]` = number of ways to choose bits from the most significant down to position `pos` with exactly `ones` ones so far, where `tight` indicates whether you're still matching the prefix of `n`.
- Precompute `depth[j]` for all `j` from `0` to `64` by repeatedly applying `popcount(j)` until you reach `1`.
- After your DP, let `dp_final[j]` be the count of numbers <= `n` that have exactly `j` ones; the answer is the sum of all `dp_final[j]` for which `depth[j] == k`.

## Similar Questions

- [在无限流中寻找模式 II](https://leetcode.cn/problems/find-pattern-in-infinite-stream-ii/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def popcountDepth(self, n: int, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long popcountDepth(long long n, int k) {
        
    }
};
```
