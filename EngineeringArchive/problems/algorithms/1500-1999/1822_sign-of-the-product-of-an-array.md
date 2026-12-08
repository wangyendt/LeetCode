---
id: "1822"
slug: "sign-of-the-product-of-an-array"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","math"]
ac_rate: 68.63901580104266
likes: 121
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/sign-of-the-product-of-an-array/"
leetcode_com_url: "https://leetcode.com/problems/sign-of-the-product-of-an-array/"
---

# 1822. 数组元素积的符号 / Sign of the Product of an Array

## 中文题目

已知函数 `signFunc(x)` 将会根据 `x` 的正负返回特定值：

- 如果 `x` 是正数，返回 `1` 。
- 如果 `x` 是负数，返回 `-1` 。
- 如果 `x` 是等于 `0` ，返回 `0` 。

给你一个整数数组 `nums` 。令 `product` 为数组 `nums` 中所有元素值的乘积。

返回 `signFunc(product)` 。

**示例 1：**

```
输入：nums = [-1,-2,-3,-4,3,2,1]
输出：1
解释：数组中所有值的乘积是 144 ，且 signFunc(144) = 1
```

**示例 2：**

```
输入：nums = [1,5,0,2,-3]
输出：0
解释：数组中所有值的乘积是 0 ，且 signFunc(0) = 0
```

**示例 3：**

```
输入：nums = [-1,1,-1,1,-1]
输出：-1
解释：数组中所有值的乘积是 -1 ，且 signFunc(-1) = -1
```

**提示：**

- `1 <= nums.length <= 1000`
- `-100 <= nums[i] <= 100`

## English Statement

Implement a function `signFunc(x)` that returns:

- `1` if `x` is positive.
- `-1` if `x` is negative.
- `0` if `x` is equal to `0`.

You are given an integer array `nums`. Let `product` be the product of all values in the array `nums`.

Return `signFunc(product)`.

**Example 1:**

```
Input: nums = [-1,-2,-3,-4,3,2,1]
Output: 1
Explanation: The product of all values in the array is 144, and signFunc(144) = 1
```

**Example 2:**

```
Input: nums = [1,5,0,2,-3]
Output: 0
Explanation: The product of all values in the array is 0, and signFunc(0) = 0
```

**Example 3:**

```
Input: nums = [-1,1,-1,1,-1]
Output: -1
Explanation: The product of all values in the array is -1, and signFunc(-1) = -1
```

**Constraints:**

- `1 <= nums.length <= 1000`
- `-100 <= nums[i] <= 100`

## Hints

- If there is a 0 in the array the answer is 0
- To avoid overflow make all the negative numbers -1 and all positive numbers 1 and calculate the prod

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def arraySign(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int arraySign(vector<int>& nums) {
        
    }
};
```
