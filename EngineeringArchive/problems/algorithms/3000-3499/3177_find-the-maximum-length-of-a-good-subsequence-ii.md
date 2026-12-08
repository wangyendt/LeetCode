---
id: "3177"
slug: "find-the-maximum-length-of-a-good-subsequence-ii"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","hash-table","dynamic-programming"]
ac_rate: 52.53741054001301
likes: 41
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-maximum-length-of-a-good-subsequence-ii/"
leetcode_com_url: "https://leetcode.com/problems/find-the-maximum-length-of-a-good-subsequence-ii/"
---

# 3177. 求出最长好子序列 II / Find the Maximum Length of a Good Subsequence II

## 中文题目

给你一个整数数组 `nums` 和一个 **非负** 整数 `k` 。如果一个整数序列 `seq` 满足在范围下标范围 `[0, seq.length - 2]` 中存在 **不超过** `k` 个下标 `i` 满足 `seq[i] != seq[i + 1]` ，那么我们称这个整数序列为 **好** 序列。

请你返回 `nums` 中 **好** 子序列 的最长长度

**示例 1：**

**输入：**nums = \[1,2,1,1,3\], k = 2

**输出：**4

**解释：**

最长好子序列为 `[1,2,1,1,3]` 。

**示例 2：**

**输入：**nums = \[1,2,3,4,5,1\], k = 0

**输出：**2

**解释：**

最长好子序列为 `[1,2,3,4,5,1]` 。

**提示：**

- `1 <= nums.length <= 5 * 103`
- `1 <= nums[i] <= 109`
- `0 <= k <= min(50, nums.length)`

## English Statement

You are given an integer array `nums` and a **non-negative** integer `k`. A sequence of integers `seq` is called **good** if there are **at most** `k` indices `i` in the range `[0, seq.length - 2]` such that `seq[i] != seq[i + 1]`.

Return the **maximum** possible length of a **good** subsequence of `nums`.

**Example 1:**

**Input:** nums = \[1,2,1,1,3\], k = 2

**Output:** 4

**Explanation:**

The maximum length subsequence is `[1,2,1,1,3]`.

**Example 2:**

**Input:** nums = \[1,2,3,4,5,1\], k = 0

**Output:** 2

**Explanation:**

The maximum length subsequence is `[1,2,3,4,5,1]`.

**Constraints:**

- `1 <= nums.length <= 5 * 103`
- `1 <= nums[i] <= 109`
- `0 <= k <= min(50, nums.length)`

## Hints

- The absolute values in `nums` don’t really matter. So we can remap the set of values to the range `[0, n - 1]`.
- Let `dp[i][j]` be the length of the longest subsequence till index `j` with at most `i` positions such that `seq[i] != seq[i + 1]`.
- For each value `x` from left to right, update `dp[i][x] = max(dp[i][x] + 1, dp[i - 1][y] + 1)`, where `y != x`.

## Similar Questions

- [最长递增子序列](https://leetcode.cn/problems/longest-increasing-subsequence/) (Medium)
- [最长重复子数组](https://leetcode.cn/problems/maximum-length-of-repeated-subarray/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maximumLength(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maximumLength(vector<int>& nums, int k) {
        
    }
};
```
