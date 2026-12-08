---
id: "1862"
slug: "sum-of-floored-pairs"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","math","binary-search","counting","enumeration","prefix-sum"]
ac_rate: 37.526585762542226
likes: 55
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/sum-of-floored-pairs/"
leetcode_com_url: "https://leetcode.com/problems/sum-of-floored-pairs/"
---

# 1862. 向下取整数对和 / Sum of Floored Pairs

## 中文题目

给你一个整数数组 `nums` ，请你返回所有下标对 `0 <= i, j < nums.length` 的 `floor(nums[i] / nums[j])` 结果之和。由于答案可能会很大，请你返回答案对`109 + 7` **取余** 的结果。

函数 `floor()` 返回输入数字的整数部分。

**示例 1：**

```
输入：nums = [2,5,9]
输出：10
解释：
floor(2 / 5) = floor(2 / 9) = floor(5 / 9) = 0
floor(2 / 2) = floor(5 / 5) = floor(9 / 9) = 1
floor(5 / 2) = 2
floor(9 / 2) = 4
floor(9 / 5) = 1
我们计算每一个数对商向下取整的结果并求和得到 10 。
```

**示例 2：**

```
输入：nums = [7,7,7,7,7,7,7]
输出：49
```

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 105`

## English Statement

Given an integer array `nums`, return the sum of `floor(nums[i] / nums[j])` for all pairs of indices `0 <= i, j < nums.length` in the array. Since the answer may be too large, return it **modulo** `109 + 7`.

The `floor()` function returns the integer part of the division.

**Example 1:**

```
Input: nums = [2,5,9]
Output: 10
Explanation:
floor(2 / 5) = floor(2 / 9) = floor(5 / 9) = 0
floor(2 / 2) = floor(5 / 5) = floor(9 / 9) = 1
floor(5 / 2) = 2
floor(9 / 2) = 4
floor(9 / 5) = 1
We calculate the floor of the division for every pair of indices in the array then sum them up.
```

**Example 2:**

```
Input: nums = [7,7,7,7,7,7,7]
Output: 49
```

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 105`

## Hints

- Find the frequency (number of occurrences) of all elements in the array.
- For each element, iterate through its multiples and multiply frequencies to find the answer.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def sumOfFlooredPairs(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int sumOfFlooredPairs(vector<int>& nums) {
        
    }
};
```
