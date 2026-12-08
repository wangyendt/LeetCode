---
id: "3719"
slug: "longest-balanced-subarray-i"
difficulty: "Medium"
category: "Algorithms"
tags: ["segment-tree","array","hash-table","divide-and-conquer","prefix-sum"]
ac_rate: 59.92582781456954
likes: 25
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/longest-balanced-subarray-i/"
leetcode_com_url: "https://leetcode.com/problems/longest-balanced-subarray-i/"
---

# 3719. 最长平衡子数组 I / Longest Balanced Subarray I

## 中文题目

给你一个整数数组 `nums`。

如果子数组中 **不同偶数** 的数量等于 **不同奇数** 的数量，则称该 **子数组** 是 **平衡的** 。

返回 **最长** 平衡子数组的长度。

**子数组** 是数组中连续且 **非空** 的一段元素序列。

**示例 1:**

**输入:** nums = \[2,5,4,3\]

**输出:** 4

**解释:**

- 最长平衡子数组是 `[2, 5, 4, 3]`。
- 它有 2 个不同的偶数 `[2, 4]` 和 2 个不同的奇数 `[5, 3]`。因此，答案是 4 。

**示例 2:**

**输入:** nums = \[3,2,2,5,4\]

**输出:** 5

**解释:**

- 最长平衡子数组是 `[3, 2, 2, 5, 4]` 。
- 它有 2 个不同的偶数 `[2, 4]` 和 2 个不同的奇数 `[3, 5]`。因此，答案是 5。

**示例 3:**

**输入:** nums = \[1,2,3,2\]

**输出:** 3

**解释:**

- 最长平衡子数组是 `[2, 3, 2]`。
- 它有 1 个不同的偶数 `[2]` 和 1 个不同的奇数 `[3]`。因此，答案是 3。

**提示:**

- `1 <= nums.length <= 1500`
- `1 <= nums[i] <= 105`

## English Statement

You are given an integer array `nums`.

A **subarray** is called **balanced** if the number of **distinct even** numbers in the subarray is equal to the number of **distinct odd** numbers.

Return the length of the **longest** balanced subarray.

**Example 1:**

**Input:** nums = \[2,5,4,3\]

**Output:** 4

**Explanation:**

- The longest balanced subarray is `[2, 5, 4, 3]`.
- It has 2 distinct even numbers `[2, 4]` and 2 distinct odd numbers `[5, 3]`. Thus, the answer is 4.

**Example 2:**

**Input:** nums = \[3,2,2,5,4\]

**Output:** 5

**Explanation:**

- The longest balanced subarray is `[3, 2, 2, 5, 4]`.
- It has 2 distinct even numbers `[2, 4]` and 2 distinct odd numbers `[3, 5]`. Thus, the answer is 5.

**Example 3:**

**Input:** nums = \[1,2,3,2\]

**Output:** 3

**Explanation:**

- The longest balanced subarray is `[2, 3, 2]`.
- It has 1 distinct even number `[2]` and 1 distinct odd number `[3]`. Thus, the answer is 3.

**Constraints:**

- `1 <= nums.length <= 1500`
- `1 <= nums[i] <= 105`

## Hints

- Use brute force
- Try every subarray and use a map/set data structure to track the distinct even and odd numbers

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def longestBalanced(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int longestBalanced(vector<int>& nums) {
        
    }
};
```
