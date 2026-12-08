---
id: "2527"
slug: "find-xor-beauty-of-array"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","array","math"]
ac_rate: 74.89310382633484
likes: 42
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/find-xor-beauty-of-array/"
leetcode_com_url: "https://leetcode.com/problems/find-xor-beauty-of-array/"
---

# 2527. 查询数组异或美丽值 / Find Xor-Beauty of Array

## 中文题目

给你一个下标从 **0** 开始的整数数组 `nums` 。

三个下标 `i` ，`j` 和 `k` 的 **有效值** 定义为 `((nums[i] | nums[j]) & nums[k])` 。

一个数组的 **异或美丽值** 是数组中所有满足 `0 <= i, j, k < n` **的三元组** `(i, j, k)` 的 **有效值** 的异或结果。

请你返回 `nums` 的异或美丽值。

**注意：**

- `val1 | val2` 是 `val1` 和 `val2` 的按位或。
- `val1 & val2` 是 `val1` 和 `val2` 的按位与。

**示例 1：**

```
输入：nums = [1,4]
输出：5
解释：
三元组和它们对应的有效值如下：
- (0,0,0) 有效值为 ((1 | 1) & 1) = 1
- (0,0,1) 有效值为 ((1 | 1) & 4) = 0
- (0,1,0) 有效值为 ((1 | 4) & 1) = 1
- (0,1,1) 有效值为 ((1 | 4) & 4) = 4
- (1,0,0) 有效值为 ((4 | 1) & 1) = 1
- (1,0,1) 有效值为 ((4 | 1) & 4) = 4
- (1,1,0) 有效值为 ((4 | 4) & 1) = 0
- (1,1,1) 有效值为 ((4 | 4) & 4) = 4 
数组的异或美丽值为所有有效值的按位异或 1 ^ 0 ^ 1 ^ 4 ^ 1 ^ 4 ^ 0 ^ 4 = 5 。
```

**示例 2：**

```
输入：nums = [15,45,20,2,34,35,5,44,32,30]
输出：34
解释：数组的异或美丽值为 34 。
```

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`

## English Statement

You are given a **0-indexed** integer array `nums`.

The **effective value** of three indices `i`, `j`, and `k` is defined as `((nums[i] | nums[j]) & nums[k])`.

The **xor-beauty** of the array is the XORing of **the effective values of all the possible triplets** of indices `(i, j, k)` where `0 <= i, j, k < n`.

Return *the xor-beauty of* `nums`.

**Note** that:

- `val1 | val2` is bitwise OR of `val1` and `val2`.
- `val1 & val2` is bitwise AND of `val1` and `val2`.

**Example 1:**

```
Input: nums = [1,4]
Output: 5
Explanation: 
The triplets and their corresponding effective values are listed below:
- (0,0,0) with effective value ((1 | 1) & 1) = 1
- (0,0,1) with effective value ((1 | 1) & 4) = 0
- (0,1,0) with effective value ((1 | 4) & 1) = 1
- (0,1,1) with effective value ((1 | 4) & 4) = 4
- (1,0,0) with effective value ((4 | 1) & 1) = 1
- (1,0,1) with effective value ((4 | 1) & 4) = 4
- (1,1,0) with effective value ((4 | 4) & 1) = 0
- (1,1,1) with effective value ((4 | 4) & 4) = 4 
Xor-beauty of array will be bitwise XOR of all beauties = 1 ^ 0 ^ 1 ^ 4 ^ 1 ^ 4 ^ 0 ^ 4 = 5.
```

**Example 2:**

```
Input: nums = [15,45,20,2,34,35,5,44,32,30]
Output: 34
Explanation: The xor-beauty of the given array is 34.
```

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`

## Hints

- Try to simplify the given expression.
- Try constructing the answer bit by bit.

## Similar Questions

- [解码异或后的排列](https://leetcode.cn/problems/decode-xored-permutation/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def xorBeauty(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int xorBeauty(vector<int>& nums) {
        
    }
};
```
