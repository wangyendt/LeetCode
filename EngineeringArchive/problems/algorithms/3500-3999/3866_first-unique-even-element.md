---
id: "3866"
slug: "first-unique-even-element"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","counting"]
ac_rate: 67.05354787654973
likes: 0
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/first-unique-even-element/"
leetcode_com_url: "https://leetcode.com/problems/first-unique-even-element/"
---

# 3866. 找到第一个唯一偶数 / First Unique Even Element

## 中文题目

给你一个整数数组 `nums`。

请你返回一个整数，表示 `nums` 中出现 **恰好** 一次的第一个 **偶数**（以数组下标最早为准）。如果不存在这样的整数，返回 -1。

如果一个整数 `x` 能被 2 整除，那么它就被认为是 **偶数**。

**示例 1：**

**输入：** nums = \[3,4,2,5,4,6\]

**输出：** 2

**解释：**

2 和 6 都是偶数，并且它们都恰好出现一次。因为 2 在数组中出现得更早，所以答案是 2。

**示例 2：**

**输入：** nums = \[4,4\]

**输出：** -1

**解释：**

没有恰好出现一次的偶数，所以返回 -1。

**提示：**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`

## English Statement

You are given an integer array `nums`.

Return an integer denoting the first **even** integer (earliest by array index) that appears **exactly** once in `nums`. If no such integer exists, return -1.

An integer `x` is considered **even** if it is divisible by 2.

**Example 1:**

**Input:** nums = \[3,4,2,5,4,6\]

**Output:** 2

**Explanation:**

Both 2 and 6 are even and they appear exactly once. Since 2 occurs first in the array, the answer is 2.

**Example 2:**

**Input:** nums = \[4,4\]

**Output:** -1

**Explanation:**

No even integer appears exactly once, so return -1.

**Constraints:**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def firstUniqueEven(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int firstUniqueEven(vector<int>& nums) {
        
    }
};
```
