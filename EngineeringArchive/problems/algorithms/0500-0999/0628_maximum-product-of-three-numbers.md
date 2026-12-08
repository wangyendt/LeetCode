---
id: "628"
slug: "maximum-product-of-three-numbers"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","math","sorting"]
ac_rate: 52.43685155048981
likes: 522
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-product-of-three-numbers/"
leetcode_com_url: "https://leetcode.com/problems/maximum-product-of-three-numbers/"
---

# 628. 三个数的最大乘积 / Maximum Product of Three Numbers

## 中文题目

给你一个整型数组 `nums`。

在数组中找出由三个数组成的 **最大** 乘积，并返回这个 **最大** 乘积。

**示例 1：**

```
输入：nums = [1,2,-3]
输出：-6
解释：只有三个数字 1、2 和 -3，因此最大乘积是 1 * 2 * -3 = -6。
```

**示例 2：**

```
输入：nums = [1,2,3,4]
输出：24
解释：最大的乘积来自三个最大的数字：2 * 3 * 4 = 24。
```

**示例 3：**

```
输入：nums = [-1,-2,-3]
输出：-6
解释：只有三个数字 -1、-2 和 -3，因此最大乘积是 (-1) * (-2) * (-3) = -6。
```

**提示：**

- `3 <= nums.length <= 104`
- `-1000 <= nums[i] <= 1000`

## English Statement

You are given an integer array `nums`.

Find three numbers whose product is **maximum** and return the **maximum** product.

**Example 1:**

**Input:** nums = \[1,2,-3\]

**Output:** -6

**Explanation:**

The only three numbers are 1, 2, and -3, so the maximum product is `1 * 2 * -3 = -6`.

**Example 2:**

**Input:** nums = \[1,2,3,4\]

**Output:** 24

**Explanation:**

The largest product comes from the three greatest numbers: `2 * 3 * 4 = 24`.

**Example 3:**

**Input:** nums = \[-1,-2,-3\]

**Output:** -6

**Explanation:**

The only three numbers are -1, -2, and -3, so the maximum product is `(-1) * (-2) * (-3) = -6`.

**Constraints:**

- `3 <= nums.length <= 104`
- `-1000 <= nums[i] <= 1000`

## Hints

_No hints available._

## Similar Questions

- [乘积最大子数组](https://leetcode.cn/problems/maximum-product-subarray/) (Medium)
- [一次替换后的三元素最大乘积](https://leetcode.cn/problems/maximum-product-of-three-elements-after-one-replacement/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maximumProduct(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maximumProduct(vector<int>& nums) {
        
    }
};
```
