---
id: "152"
slug: "maximum-product-subarray"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming"]
ac_rate: 44.96470833794802
likes: 2657
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-product-subarray/"
leetcode_com_url: "https://leetcode.com/problems/maximum-product-subarray/"
---

# 152. 乘积最大子数组 / Maximum Product Subarray

## 中文题目

给你一个整数数组 `nums` ，请你找出数组中乘积最大的非空连续 子数组（该子数组中至少包含一个数字），并返回该子数组所对应的乘积。

测试用例的答案是一个 **32-位** 整数。

**请注意**，一个只包含一个元素的数组的乘积是这个元素的值。

**示例 1:**

```
输入: nums = [2,3,-2,4]
输出: 6
解释: 子数组 [2,3] 有最大乘积 6。
```

**示例 2:**

```
输入: nums = [-2,0,-1]
输出: 0
解释: 结果不能为 2, 因为 [-2,-1] 不是子数组。
```

**提示:**

- `1 <= nums.length <= 2 * 104`
- `-10 <= nums[i] <= 10`
- `nums` 的任何子数组的乘积都 **保证** 是一个 **32-位** 整数

## English Statement

Given an integer array `nums`, find a subarray that has the largest product, and return *the product*.

The test cases are generated so that the answer will fit in a **32-bit** integer.

**Note** that the product of an array with a single element is the value of that element.

**​​​​​​​Example 1:**

```
Input: nums = [2,3,-2,4]
Output: 6
Explanation: [2,3] has the largest product 6.
```

**Example 2:**

```
Input: nums = [-2,0,-1]
Output: 0
Explanation: The result cannot be 2, because [-2,-1] is not a subarray.
```

**Constraints:**

- `1 <= nums.length <= 2 * 104`
- `-10 <= nums[i] <= 10`
- The product of any subarray of `nums` is **guaranteed** to fit in a **32-bit** integer.

## Hints

_No hints available._

## Similar Questions

- [最大子数组和](https://leetcode.cn/problems/maximum-subarray/) (Medium)
- [打家劫舍](https://leetcode.cn/problems/house-robber/) (Medium)
- [除了自身以外数组的乘积](https://leetcode.cn/problems/product-of-array-except-self/) (Medium)
- [三个数的最大乘积](https://leetcode.cn/problems/maximum-product-of-three-numbers/) (Easy)
- [乘积小于 K 的子数组](https://leetcode.cn/problems/subarray-product-less-than-k/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxProduct(vector<int>& nums) {
        
    }
};
```
