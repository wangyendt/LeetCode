---
id: "3688"
slug: "bitwise-or-of-even-numbers-in-an-array"
difficulty: "Easy"
category: "Algorithms"
tags: ["bit-manipulation","array","simulation"]
ac_rate: 85.80182072829132
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/bitwise-or-of-even-numbers-in-an-array/"
leetcode_com_url: "https://leetcode.com/problems/bitwise-or-of-even-numbers-in-an-array/"
---

# 3688. 偶数的按位或运算 / Bitwise OR of Even Numbers in an Array

## 中文题目

给你一个整数数组 `nums`。

返回数组中所有 **偶数** 的按位 **或** 运算结果。

如果 `nums` 中没有偶数，返回 0。

**示例 1：**

**输入：** nums = \[1,2,3,4,5,6\]

**输出：** 6

**解释：**

偶数为 2、4 和 6。它们的按位或运算结果是 6。

**示例 2：**

**输入：** nums = \[7,9,11\]

**输出：** 0

**解释：**

数组中没有偶数，因此结果为 0。

**示例 3：**

**输入：** nums = \[1,8,16\]

**输出：** 24

**解释：**

偶数为 8 和 16。它们的按位或运算结果是 24。

**提示：**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`

## English Statement

You are given an integer array `nums`.

Return the bitwise **OR** of all **even** numbers in the array.

If there are no even numbers in `nums`, return 0.

**Example 1:**

**Input:** nums = \[1,2,3,4,5,6\]

**Output:** 6

**Explanation:**

The even numbers are 2, 4, and 6. Their bitwise OR equals 6.

**Example 2:**

**Input:** nums = \[7,9,11\]

**Output:** 0

**Explanation:**

There are no even numbers, so the result is 0.

**Example 3:**

**Input:** nums = \[1,8,16\]

**Output:** 24

**Explanation:**

The even numbers are 8 and 16. Their bitwise OR equals 24.

**Constraints:**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`

## Hints

- Simulate as described

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def evenNumberBitwiseORs(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int evenNumberBitwiseORs(vector<int>& nums) {
        
    }
};
```
