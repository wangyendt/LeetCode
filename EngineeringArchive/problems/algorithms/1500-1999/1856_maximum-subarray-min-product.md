---
id: "1856"
slug: "maximum-subarray-min-product"
difficulty: "Medium"
category: "Algorithms"
tags: ["stack","array","cartesian-tree","prefix-sum","monotonic-stack"]
ac_rate: 40.23787251102499
likes: 156
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-subarray-min-product/"
leetcode_com_url: "https://leetcode.com/problems/maximum-subarray-min-product/"
---

# 1856. 子数组最小乘积的最大值 / Maximum Subarray Min-Product

## 中文题目

一个数组的 **最小乘积** 定义为这个数组中 **最小值** **乘以** 数组的 **和** 。

- 比方说，数组 `[3,2,5]` （最小值是 `2`）的最小乘积为 `2 * (3+2+5) = 2 * 10 = 20` 。

给你一个正整数数组 `nums` ，请你返回 `nums` 任意 **非空子数组** 的**最小乘积** 的 **最大值** 。由于答案可能很大，请你返回答案对 `109 + 7` **取余** 的结果。

请注意，最小乘积的最大值考虑的是取余操作 **之前** 的结果。题目保证最小乘积的最大值在 **不取余** 的情况下可以用 **64 位有符号整数** 保存。

**子数组** 定义为一个数组的 **连续** 部分。

**示例 1：**

```
输入：nums = [1,2,3,2]
输出：14
解释：最小乘积的最大值由子数组 [2,3,2] （最小值是 2）得到。
2 * (2+3+2) = 2 * 7 = 14 。
```

**示例 2：**

```
输入：nums = [2,3,3,1,2]
输出：18
解释：最小乘积的最大值由子数组 [3,3] （最小值是 3）得到。
3 * (3+3) = 3 * 6 = 18 。
```

**示例 3：**

```
输入：nums = [3,1,5,6,4,2]
输出：60
解释：最小乘积的最大值由子数组 [5,6,4] （最小值是 4）得到。
4 * (5+6+4) = 4 * 15 = 60 。
```

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 107`

## English Statement

The **min-product** of an array is equal to the **minimum value** in the array **multiplied by** the array's **sum**.

- For example, the array `[3,2,5]` (minimum value is `2`) has a min-product of `2 * (3+2+5) = 2 * 10 = 20`.

Given an array of integers `nums`, return *the **maximum min-product** of any **non-empty subarray** of* `nums`. Since the answer may be large, return it **modulo** `109 + 7`.

Note that the min-product should be maximized **before** performing the modulo operation. Testcases are generated such that the maximum min-product **without** modulo will fit in a **64-bit signed integer**.

A **subarray** is a **contiguous** part of an array.

**Example 1:**

```
Input: nums = [1,2,3,2]
Output: 14
Explanation: The maximum min-product is achieved with the subarray [2,3,2] (minimum value is 2).
2 * (2+3+2) = 2 * 7 = 14.
```

**Example 2:**

```
Input: nums = [2,3,3,1,2]
Output: 18
Explanation: The maximum min-product is achieved with the subarray [3,3] (minimum value is 3).
3 * (3+3) = 3 * 6 = 18.
```

**Example 3:**

```
Input: nums = [3,1,5,6,4,2]
Output: 60
Explanation: The maximum min-product is achieved with the subarray [5,6,4] (minimum value is 4).
4 * (5+6+4) = 4 * 15 = 60.
```

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 107`

## Hints

- Is there a way we can sort the elements to simplify the problem?
- Can we find the maximum min-product for every value in the array?

## Similar Questions

- [元素值大于变化阈值的子数组](https://leetcode.cn/problems/subarray-with-elements-greater-than-varying-threshold/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def maxSumMinProduct(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxSumMinProduct(vector<int>& nums) {
        
    }
};
```
