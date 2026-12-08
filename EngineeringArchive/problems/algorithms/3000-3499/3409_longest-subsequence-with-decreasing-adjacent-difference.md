---
id: "3409"
slug: "longest-subsequence-with-decreasing-adjacent-difference"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming"]
ac_rate: 39.119390347163424
likes: 14
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/longest-subsequence-with-decreasing-adjacent-difference/"
leetcode_com_url: "https://leetcode.com/problems/longest-subsequence-with-decreasing-adjacent-difference/"
---

# 3409. 最长相邻绝对差递减子序列 / Longest Subsequence With Decreasing Adjacent Difference

## 中文题目

给你一个整数数组 `nums` 。

你的任务是找到 `nums` 中的 **最长 子序列** `seq` ，这个子序列中相邻元素的 **绝对差** 构成一个 **非递增** 整数序列。换句话说，`nums` 中的序列 `seq0`, `seq1`, `seq2`, ..., `seqm` 满足 `|seq1 - seq0| >= |seq2 - seq1| >= ... >= |seqm - seqm - 1|` 。

请你返回这个子序列的长度。

**示例 1：**

**输入：**nums = \[16,6,3\]

**输出：**3

**解释：**

最长子序列是 `[16, 6, 3]` ，相邻绝对差值为 `[10, 3]` 。

**示例 2：**

**输入：**nums = \[6,5,3,4,2,1\]

**输出：**4

**解释：**

最长子序列是 `[6, 4, 2, 1]` ，相邻绝对差值为 `[2, 2, 1]` 。

**示例 3：**

**输入：**nums = \[10,20,10,19,10,20\]

**输出：**5

**解释：**

最长子序列是 `[10, 20, 10, 19, 10]` ，相邻绝对差值为 `[10, 10, 9, 9]` 。

**提示：**

- `2 <= nums.length <= 104`
- `1 <= nums[i] <= 300`

## English Statement

You are given an array of integers `nums`.

Your task is to find the length of the **longest** subsequence `seq` of `nums`, such that the **absolute differences** between *consecutive* elements form a **non-increasing sequence** of integers. In other words, for a subsequence `seq0`, `seq1`, `seq2`, ..., `seqm` of `nums`, `|seq1 - seq0| >= |seq2 - seq1| >= ... >= |seqm - seqm - 1|`.

Return the length of such a subsequence.

**Example 1:**

**Input:** nums = \[16,6,3\]

**Output:** 3

**Explanation:**

The longest subsequence is `[16, 6, 3]` with the absolute adjacent differences `[10, 3]`.

**Example 2:**

**Input:** nums = \[6,5,3,4,2,1\]

**Output:** 4

**Explanation:**

The longest subsequence is `[6, 4, 2, 1]` with the absolute adjacent differences `[2, 2, 1]`.

**Example 3:**

**Input:** nums = \[10,20,10,19,10,20\]

**Output:** 5

**Explanation:**

The longest subsequence is `[10, 20, 10, 19, 10]` with the absolute adjacent differences `[10, 10, 9, 9]`.

**Constraints:**

- `2 <= nums.length <= 104`
- `1 <= nums[i] <= 300`

## Hints

- Use dynamic programming.
- Store the maximum answer for each index and every possible difference.

## Similar Questions

- [最长递增子序列](https://leetcode.cn/problems/longest-increasing-subsequence/) (Medium)
- [最长递增子序列 II](https://leetcode.cn/problems/longest-increasing-subsequence-ii/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def longestSubsequence(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int longestSubsequence(vector<int>& nums) {
        
    }
};
```
