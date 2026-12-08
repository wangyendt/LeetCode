---
id: "3351"
slug: "sum-of-good-subsequences"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","hash-table","dynamic-programming"]
ac_rate: 36.695978658235354
likes: 19
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/sum-of-good-subsequences/"
leetcode_com_url: "https://leetcode.com/problems/sum-of-good-subsequences/"
---

# 3351. 好子序列的元素之和 / Sum of Good Subsequences

## 中文题目

给你一个整数数组 `nums`。**好子序列** 的定义是：子序列中任意 **两个** 连续元素的绝对差 **恰好** 为 1。

**子序列** 是指可以通过删除某个数组的部分元素（或不删除）得到的数组，并且不改变剩余元素的顺序。

返回 `nums` 中所有 **可能存在的** 好子序列的 **元素之和**。

因为答案可能非常大，返回结果需要对 `109 + 7` 取余。

**注意**，长度为 1 的子序列默认为好子序列。

**示例 1：**

**输入：**nums = \[1,2,1\]

**输出：**14

**解释：**

- 好子序列包括：`[1]`, `[2]`, `[1]`, `[1,2]`, `[2,1]`, `[1,2,1]`。
- 这些子序列的元素之和为 14。

**示例 2：**

**输入：**nums = \[3,4,5\]

**输出：**40

**解释：**

- 好子序列包括：`[3]`, `[4]`, `[5]`, `[3,4]`, `[4,5]`, `[3,4,5]`。
- 这些子序列的元素之和为 40。

**提示：**

- `1 <= nums.length <= 105`
- `0 <= nums[i] <= 105`

## English Statement

You are given an integer array `nums`. A **good** subsequence is defined as a subsequence of `nums` where the absolute difference between any **two** consecutive elements in the subsequence is **exactly** 1.

Return the **sum** of all *possible* **good subsequences** of `nums`.

Since the answer may be very large, return it **modulo** `109 + 7`.

**Note** that a subsequence of size 1 is considered good by definition.

**Example 1:**

**Input:** nums = \[1,2,1\]

**Output:** 14

**Explanation:**

- Good subsequences are: `[1]`, `[2]`, `[1]`, `[1,2]`, `[2,1]`, `[1,2,1]`.
- The sum of elements in these subsequences is 14.

**Example 2:**

**Input:** nums = \[3,4,5\]

**Output:** 40

**Explanation:**

- Good subsequences are: `[3]`, `[4]`, `[5]`, `[3,4]`, `[4,5]`, `[3,4,5]`.
- The sum of elements in these subsequences is 40.

**Constraints:**

- `1 <= nums.length <= 105`
- `0 <= nums[i] <= 105`

## Hints

- Consider counting how many times each element occurs in all possible good subsequences. This can help you derive the final answer more easily.
- Use dynamic programming to track both the count and the sum of subsequences where the last element is `nums[i]`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def sumOfGoodSubsequences(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int sumOfGoodSubsequences(vector<int>& nums) {
        
    }
};
```
