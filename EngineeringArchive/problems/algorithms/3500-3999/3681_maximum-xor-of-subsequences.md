---
id: "3681"
slug: "maximum-xor-of-subsequences"
difficulty: "Hard"
category: "Algorithms"
tags: ["greedy","bit-manipulation","array","math"]
ac_rate: 63.09306569343066
likes: 7
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-xor-of-subsequences/"
leetcode_com_url: "https://leetcode.com/problems/maximum-xor-of-subsequences/"
---

# 3681. 子序列最大 XOR 值 / Maximum XOR of Subsequences

## 中文题目

给你一个长度为 `n` 的整数数组 `nums`，其中每个元素都是非负整数。

选择 **两个** 子序列 `nums`（它们可以为空并且 **允许****重叠**），每个子序列保留原始元素的顺序，并且定义：

- `X` 是第一个子序列中所有元素的按位 XOR。
- `Y` 是第二个子序列中所有元素的按位 XOR。

返回 **最大** 的 `X XOR Y` 值。

**子序列** 是通过删除某些或不删除任何元素，而不改变剩余元素的顺序，从另一个数组派生出的数组。

**注意：**一个 **空** 子序列的 XOR 为 0。

**示例 1：**

**输入：** nums = \[1,2,3\]

**输出：** 3

**解释：**

选择子序列：

- 第一个子序列 `[2]`，其 XOR 为 2。
- 第二个子序列 `[2,3]`，其 XOR 为 1。

然后，两个子序列的 XOR 为 `2 XOR 1 = 3`。

这是从任何两个子序列中可以得到的最大 XOR 值。

**示例 2：**

**输入：** nums = \[5,2\]

**输出：** 7

**解释：**

选择子序列：

- 第一个子序列 `[5]`，其 XOR 为 5。
- 第二个子序列 `[2]`，其 XOR 为 2。

然后，两个子序列的 XOR 为 `5 XOR 2 = 7`。

这是从任何两个子序列中可以得到的最大 XOR 值。

**提示：**

- `2 <= nums.length <= 105`
- `0 <= nums[i] <= 109`

## English Statement

You are given an integer array `nums` of length `n` where each element is a non-negative integer.

Select **two** subsequences of `nums` (they may be empty and are **allowed** to **overlap**), each preserving the original order of elements, and let:

- `X` be the bitwise XOR of all elements in the first subsequence.
- `Y` be the bitwise XOR of all elements in the second subsequence.

Return the **maximum** possible value of `X XOR Y`.

**Note:** The XOR of an **empty** subsequence is 0.

**Example 1:**

**Input:** nums = \[1,2,3\]

**Output:** 3

**Explanation:**

Choose subsequences:

- First subsequence `[2]`, whose XOR is 2.
- Second subsequence `[2,3]`, whose XOR is 1.

Then, XOR of both subsequences = `2 XOR 1 = 3`.

This is the maximum XOR value achievable from any two subsequences.

**Example 2:**

**Input:** nums = \[5,2\]

**Output:** 7

**Explanation:**

Choose subsequences:

- First subsequence `[5]`, whose XOR is 5.
- Second subsequence `[2]`, whose XOR is 2.

Then, XOR of both subsequences = `5 XOR 2 = 7`.

This is the maximum XOR value achievable from any two subsequences.

**Constraints:**

- `2 <= nums.length <= 105`
- `0 <= nums[i] <= 109`

## Hints

- Build a linear XOR basis from all numbers and take the maximum XOR achievable from it.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxXorSubsequences(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxXorSubsequences(vector<int>& nums) {
        
    }
};
```
