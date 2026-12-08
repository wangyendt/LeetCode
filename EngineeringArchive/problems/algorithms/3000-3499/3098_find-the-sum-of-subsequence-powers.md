---
id: "3098"
slug: "find-the-sum-of-subsequence-powers"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","dynamic-programming","sorting"]
ac_rate: 54.118732100383475
likes: 40
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-sum-of-subsequence-powers/"
leetcode_com_url: "https://leetcode.com/problems/find-the-sum-of-subsequence-powers/"
---

# 3098. 求出所有子序列的能量和 / Find the Sum of Subsequence Powers

## 中文题目

给你一个长度为 `n` 的整数数组 `nums` 和一个 **正** 整数 `k` 。

一个 子序列 的 **能量** 定义为子序列中 **任意** 两个元素的差值绝对值的 **最小值** 。

请你返回 `nums` 中长度 **等于** `k` 的 **所有** 子序列的 **能量和** 。

由于答案可能会很大，将答案对 `109 + 7` **取余** 后返回。

**示例 1：**

**输入：**nums = \[1,2,3,4\], k = 3

**输出：**4

**解释：**

`nums` 中总共有 4 个长度为 3 的子序列：`[1,2,3]` ，`[1,3,4]` ，`[1,2,4]` 和 `[2,3,4]` 。能量和为 `|2 - 3| + |3 - 4| + |2 - 1| + |3 - 4| = 4` 。

**示例 2：**

**输入：**nums = \[2,2\], k = 2

**输出：**0

**解释：**

`nums` 中唯一一个长度为 2 的子序列是 `[2,2]` 。能量和为 `|2 - 2| = 0` 。

**示例 3：**

**输入：**nums = \[4,3,-1\], k = 2

**输出：**10

**解释：**

`nums` 总共有 3 个长度为 2 的子序列：`[4,3]` ，`[4,-1]` 和 `[3,-1]` 。能量和为 `|4 - 3| + |4 - (-1)| + |3 - (-1)| = 10` 。

**提示：**

- `2 <= n == nums.length <= 50`
- ` -108 <= nums[i] <= 108  `
- `2 <= k <= n`

## English Statement

You are given an integer array `nums` of length `n`, and a **positive** integer `k`.

The **power** of a subsequence is defined as the **minimum** absolute difference between **any** two elements in the subsequence.

Return *the **sum** of **powers** of **all** subsequences of* `nums` *which have length* ***equal to*** `k`.

Since the answer may be large, return it **modulo** `109 + 7`.

**Example 1:**

**Input:** nums = \[1,2,3,4\], k = 3

**Output:** 4

**Explanation:**

There are 4 subsequences in `nums` which have length 3: `[1,2,3]`, `[1,3,4]`, `[1,2,4]`, and `[2,3,4]`. The sum of powers is `|2 - 3| + |3 - 4| + |2 - 1| + |3 - 4| = 4`.

**Example 2:**

**Input:** nums = \[2,2\], k = 2

**Output:** 0

**Explanation:**

The only subsequence in `nums` which has length 2 is `[2,2]`. The sum of powers is `|2 - 2| = 0`.

**Example 3:**

**Input:** nums = \[4,3,-1\], k = 2

**Output:** 10

**Explanation:**

There are 3 subsequences in `nums` which have length 2: `[4,3]`, `[4,-1]`, and `[3,-1]`. The sum of powers is `|4 - 3| + |4 - (-1)| + |3 - (-1)| = 10`.

**Constraints:**

- `2 <= n == nums.length <= 50`
- ` -108 <= nums[i] <= 108  `
- `2 <= k <= n`

## Hints

- Sort `nums`.
- There are at most `n2` distinct differences.
- For a particular difference `d`, let `dp[len][i][j]` be the number of subsequences of length `len` in the subarray `nums[0..i]` where the last element picked was at index `j`.
- For each index, we can check if it can be picked if `nums[i] - nums[j] <= d`.

## Similar Questions

- [满足条件的子序列数目](https://leetcode.cn/problems/number-of-subsequences-that-satisfy-the-given-sum-condition/) (Medium)
- [最接近目标值的子序列和](https://leetcode.cn/problems/closest-subsequence-sum/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def sumOfPowers(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int sumOfPowers(vector<int>& nums, int k) {
        
    }
};
```
