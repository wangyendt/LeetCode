---
id: "1464"
slug: "maximum-product-of-two-elements-in-an-array"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","sorting","heap-priority-queue"]
ac_rate: 78.37629521905109
likes: 133
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-product-of-two-elements-in-an-array/"
leetcode_com_url: "https://leetcode.com/problems/maximum-product-of-two-elements-in-an-array/"
---

# 1464. 数组中两元素的最大乘积 / Maximum Product of Two Elements in an Array

## 中文题目

给你一个整数数组 `nums`。

请你选择数组的两个 **不同** 下标 `i` 和 `j`*，*

返回 `(nums[i] - 1) * (nums[j] - 1)` 的 **最大值**。

**示例 1：**

```
输入：nums = [3,4,5,2]
输出：12 
解释：如果选择下标 i=1 和 j=2（下标从 0 开始），则可以获得最大值，(nums[1]-1)*(nums[2]-1) = (4-1)*(5-1) = 3*4 = 12 。 
```

**示例 2：**

```
输入：nums = [1,5,4,5]
输出：16
解释：选择下标 i=1 和 j=3（下标从 0 开始），则可以获得最大值 (5-1)*(5-1) = 16 。
```

**示例 3：**

```
输入：nums = [3,7]
输出：12
```

**提示：**

- `2 <= nums.length <= 500`
- `1 <= nums[i] <= 10^3`

## English Statement

You are given an array of integers `nums`.

Choose two **different** indices `i` and `j` of that array.

Return the **maximum** value of `(nums[i] - 1) * (nums[j] - 1)`.

**Example 1:**

```
Input: nums = [3,4,5,2]
Output: 12 
Explanation: If you choose the indices i=1 and j=2 (indexed from 0), you will get the maximum value, that is, (nums[1]-1)*(nums[2]-1) = (4-1)*(5-1) = 3*4 = 12. 
```

**Example 2:**

```
Input: nums = [1,5,4,5]
Output: 16
Explanation: Choosing the indices i=1 and j=3 (indexed from 0), you will get the maximum value of (5-1)*(5-1) = 16.
```

**Example 3:**

```
Input: nums = [3,7]
Output: 12
```

**Constraints:**

- `2 <= nums.length <= 500`
- `1 <= nums[i] <= 10^3`

## Hints

- Use brute force: two loops to select i and j, then select the maximum value of (nums\[i\]-1)\*(nums\[j\]-1).

## Similar Questions

_No similar questions listed._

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
