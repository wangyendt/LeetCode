---
id: "1567"
slug: "maximum-length-of-subarray-with-positive-product"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","dynamic-programming"]
ac_rate: 45.30562566716881
likes: 270
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-length-of-subarray-with-positive-product/"
leetcode_com_url: "https://leetcode.com/problems/maximum-length-of-subarray-with-positive-product/"
---

# 1567. 乘积为正数的最长子数组长度 / Maximum Length of Subarray With Positive Product

## 中文题目

给你一个整数数组 `nums` ，请你求出乘积为正数的最长子数组的长度。

一个数组的子数组是由原数组中零个或者更多个连续数字组成的数组。

请你返回乘积为正数的最长子数组长度。

**示例 1：**

```
输入：nums = [1,-2,-3,4]
输出：4
解释：数组本身乘积就是正数，值为 24 。
```

**示例 2：**

```
输入：nums = [0,1,-2,-3,-4]
输出：3
解释：最长乘积为正数的子数组为 [1,-2,-3] ，乘积为 6 。
注意，我们不能把 0 也包括到子数组中，因为这样乘积为 0 ，不是正数。
```

**示例 3：**

```
输入：nums = [-1,-2,-3,0,1]
输出：2
解释：乘积为正数的最长子数组是 [-1,-2] 或者 [-2,-3] 。
```

**提示：**

- `1 <= nums.length <= 10^5`
- `-10^9 <= nums[i] <= 10^9`

## English Statement

Given an array of integers `nums`, find the maximum length of a subarray where the product of all its elements is positive.

A subarray of an array is a consecutive sequence of zero or more values taken out of that array.

Return *the maximum length of a subarray with positive product*.

**Example 1:**

```
Input: nums = [1,-2,-3,4]
Output: 4
Explanation: The array nums already has a positive product of 24.
```

**Example 2:**

```
Input: nums = [0,1,-2,-3,-4]
Output: 3
Explanation: The longest subarray with positive product is [1,-2,-3] which has a product of 6.
Notice that we cannot include 0 in the subarray since that'll make the product 0 which is not positive.
```

**Example 3:**

```
Input: nums = [-1,-2,-3,0,1]
Output: 2
Explanation: The longest subarray with positive product is [-1,-2] or [-2,-3].
```

**Constraints:**

- `1 <= nums.length <= 105`
- `-109 <= nums[i] <= 109`

## Hints

- Split the whole array into subarrays by zeroes since a subarray with positive product cannot contain any zero.
- If the subarray has even number of negative numbers, the whole subarray has positive product.
- Otherwise, we have two choices, either - remove the prefix till the first negative element in this subarray, or remove the suffix starting from the last negative element in this subarray.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def getMaxLen(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int getMaxLen(vector<int>& nums) {
        
    }
};
```
