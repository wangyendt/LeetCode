---
id: "3727"
slug: "maximum-alternating-sum-of-squares"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","sorting"]
ac_rate: 76.90150718541885
likes: 13
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-alternating-sum-of-squares/"
leetcode_com_url: "https://leetcode.com/problems/maximum-alternating-sum-of-squares/"
---

# 3727. 最大交替平方和 / Maximum Alternating Sum of Squares

## 中文题目

给你一个整数数组 `nums`。你可以以任意顺序 **重新排列元素** 。

数组 `arr` 的 **交替得分** 定义为：

- `score = arr[0]2 - arr[1]2 + arr[2]2 - arr[3]2 + ...`

在对 `nums` 重新排列后，返回其 **最大可能的交替得分**。

**示例 1：**

**输入：** nums = \[1,2,3\]

**输出：** 12

**解释：**

`nums` 的一种可行重排为 `[2,1,3]`，该排列在所有可能重排中给出了最大交替得分。

交替得分计算如下：

`score = 22 - 12 + 32 = 4 - 1 + 9 = 12`

**示例 2：**

**输入：** nums = \[1,-1,2,-2,3,-3\]

**输出：** 16

**解释：**

`nums` 的一种可行重排为 `[-3,-1,-2,1,3,2]`，该排列在所有可能重排中给出了最大交替得分。

交替得分计算如下：

`score = (-3)2 - (-1)2 + (-2)2 - (1)2 + (3)2 - (2)2 = 9 - 1 + 4 - 1 + 9 - 4 = 16`

**提示：**

- `1 <= nums.length <= 105`
- `-4 * 104 <= nums[i] <= 4 * 104`

## English Statement

You are given an integer array `nums`. You may **rearrange the elements** in any order.

The **alternating score** of an array `arr` is defined as:

- `score = arr[0]2 - arr[1]2 + arr[2]2 - arr[3]2 + ...`

Return an integer denoting the **maximum possible alternating score** of `nums` after rearranging its elements.

**Example 1:**

**Input:** nums = \[1,2,3\]

**Output:** 12

**Explanation:**

A possible rearrangement for `nums` is `[2,1,3]`, which gives the maximum alternating score among all possible rearrangements.

The alternating score is calculated as:

`score = 22 - 12 + 32 = 4 - 1 + 9 = 12`

**Example 2:**

**Input:** nums = \[1,-1,2,-2,3,-3\]

**Output:** 16

**Explanation:**

A possible rearrangement for `nums` is `[-3,-1,-2,1,3,2]`, which gives the maximum alternating score among all possible rearrangements.

The alternating score is calculated as:

`score = (-3)2 - (-1)2 + (-2)2 - (1)2 + (3)2 - (2)2 = 9 - 1 + 4 - 1 + 9 - 4 = 16`

**Constraints:**

- `1 <= nums.length <= 105`
- `-4 * 104 <= nums[i] <= 4 * 104`

## Hints

- The score uses squares of values. The original signs of `nums` don't affect the squared terms.
- In the alternating sum, even indices contribute positively and odd indices negatively.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxAlternatingSum(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maxAlternatingSum(vector<int>& nums) {
        
    }
};
```
