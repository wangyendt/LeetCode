---
id: "3584"
slug: "maximum-product-of-first-and-last-elements-of-a-subsequence"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","two-pointers"]
ac_rate: 47.0807117245112
likes: 15
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-product-of-first-and-last-elements-of-a-subsequence/"
leetcode_com_url: "https://leetcode.com/problems/maximum-product-of-first-and-last-elements-of-a-subsequence/"
---

# 3584. 子序列首尾元素的最大乘积 / Maximum Product of First and Last Elements of a Subsequence

## 中文题目

给你一个整数数组 `nums` 和一个整数 `m`。

返回任意大小为 `m` 的 **子序列** 中首尾元素乘积的**最大值**。

**子序列** 是可以通过删除原数组中的一些元素（或不删除任何元素），且不改变剩余元素顺序而得到的数组。

**示例 1：**

**输入：** nums = \[-1,-9,2,3,-2,-3,1\], m = 1

**输出：** 81

**解释：**

子序列 `[-9]` 的首尾元素乘积最大：`-9 * -9 = 81`。因此，答案是 81。

**示例 2：**

**输入：** nums = \[1,3,-5,5,6,-4\], m = 3

**输出：** 20

**解释：**

子序列 `[-5, 6, -4]` 的首尾元素乘积最大。

**示例 3：**

**输入：** nums = \[2,-1,2,-6,5,2,-5,7\], m = 2

**输出：** 35

**解释：**

子序列 `[5, 7]` 的首尾元素乘积最大。

**提示:**

- `1 <= nums.length <= 105`
- `-105 <= nums[i] <= 105`
- `1 <= m <= nums.length`

## English Statement

You are given an integer array `nums` and an integer `m`.

Return the **maximum** product of the first and last elements of any **subsequence** of `nums` of size `m`.

**Example 1:**

**Input:** nums = \[-1,-9,2,3,-2,-3,1\], m = 1

**Output:** 81

**Explanation:**

The subsequence `[-9]` has the largest product of the first and last elements: `-9 * -9 = 81`. Therefore, the answer is 81.

**Example 2:**

**Input:** nums = \[1,3,-5,5,6,-4\], m = 3

**Output:** 20

**Explanation:**

The subsequence `[-5, 6, -4]` has the largest product of the first and last elements.

**Example 3:**

**Input:** nums = \[2,-1,2,-6,5,2,-5,7\], m = 2

**Output:** 35

**Explanation:**

The subsequence `[5, 7]` has the largest product of the first and last elements.

**Constraints:**

- `1 <= nums.length <= 105`
- `-105 <= nums[i] <= 105`
- `1 <= m <= nums.length`

## Hints

- We can select nums\[i\] as the first element of the subsequence, and the last one can be any of nums\[i + m - 1\], nums\[i + m\], ..., nums\[n - 1\].
- If we select the first element from the largest i, the suffix just gets longer, and we can update the minimum and maximum values dynamically.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maximumProduct(self, nums: List[int], m: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maximumProduct(vector<int>& nums, int m) {
        
    }
};
```
