---
id: "2916"
slug: "subarrays-distinct-element-sum-of-squares-ii"
difficulty: "Hard"
category: "Algorithms"
tags: ["binary-indexed-tree","segment-tree","array","hash-table"]
ac_rate: 52.99431508449498
likes: 32
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/subarrays-distinct-element-sum-of-squares-ii/"
leetcode_com_url: "https://leetcode.com/problems/subarrays-distinct-element-sum-of-squares-ii/"
---

# 2916. 子数组不同元素数目的平方和 II / Subarrays Distinct Element Sum of Squares II

## 中文题目

给你一个下标从 **0** 开始的整数数组 `nums` 。

定义 `nums` 一个子数组的 **不同计数** 值如下：

- 令 `nums[i..j]` 表示 `nums` 中所有下标在 `i` 到 `j` 范围内的元素构成的子数组（满足 `0 <= i <= j < nums.length` ），那么我们称子数组 `nums[i..j]` 中不同值的数目为 `nums[i..j]` 的不同计数。

请你返回 `nums` 中所有子数组的 **不同计数** 的 **平方** 和。

由于答案可能会很大，请你将它对 `109 + 7` **取余** 后返回。

子数组指的是一个数组里面一段连续 **非空** 的元素序列。

**示例 1：**

```
输入：nums = [1,2,1]
输出：15
解释：六个子数组分别为：
[1]: 1 个互不相同的元素。
[2]: 1 个互不相同的元素。
[1]: 1 个互不相同的元素。
[1,2]: 2 个互不相同的元素。
[2,1]: 2 个互不相同的元素。
[1,2,1]: 2 个互不相同的元素。
所有不同计数的平方和为 12 + 12 + 12 + 22 + 22 + 22 = 15 。
```

**示例 2：**

```
输入：nums = [2,2]
输出：3
解释：三个子数组分别为：
[2]: 1 个互不相同的元素。
[2]: 1 个互不相同的元素。
[2,2]: 1 个互不相同的元素。
所有不同计数的平方和为 12 + 12 + 12 = 3 。
```

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 105`

## English Statement

You are given a **0-indexed** integer array `nums`.

The **distinct count** of a subarray of `nums` is defined as:

- Let `nums[i..j]` be a subarray of `nums` consisting of all the indices from `i` to `j` such that `0 <= i <= j < nums.length`. Then the number of distinct values in `nums[i..j]` is called the distinct count of `nums[i..j]`.

Return *the sum of the **squares** of **distinct counts** of all subarrays of* `nums`.

Since the answer may be very large, return it **modulo** `109 + 7`.

A subarray is a contiguous **non-empty** sequence of elements within an array.

**Example 1:**

```
Input: nums = [1,2,1]
Output: 15
Explanation: Six possible subarrays are:
[1]: 1 distinct value
[2]: 1 distinct value
[1]: 1 distinct value
[1,2]: 2 distinct values
[2,1]: 2 distinct values
[1,2,1]: 2 distinct values
The sum of the squares of the distinct counts in all subarrays is equal to 12 + 12 + 12 + 22 + 22 + 22 = 15.
```

**Example 2:**

```
Input: nums = [2,2]
Output: 3
Explanation: Three possible subarrays are:
[2]: 1 distinct value
[2]: 1 distinct value
[2,2]: 1 distinct value
The sum of the squares of the distinct counts in all subarrays is equal to 12 + 12 + 12 = 3.
```

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 105`

## Hints

- Consider the sum of the count of distinct values of subarrays ending with index `i`, let’s call it `sum`. Now if you need the sum of all subarrays ending with index `i + 1` think how it can be related to `sum` and what extra will be needed to add to this.
- You can find that extra sum using the segment tree.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int sumCounts(vector<int>& nums) {
        
    }
};
```
