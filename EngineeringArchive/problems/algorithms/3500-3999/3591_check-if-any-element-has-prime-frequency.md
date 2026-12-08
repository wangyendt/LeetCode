---
id: "3591"
slug: "check-if-any-element-has-prime-frequency"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","math","counting","number-theory"]
ac_rate: 62.08195411482708
likes: 5
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/check-if-any-element-has-prime-frequency/"
leetcode_com_url: "https://leetcode.com/problems/check-if-any-element-has-prime-frequency/"
---

# 3591. 检查元素频次是否为质数 / Check if Any Element Has Prime Frequency

## 中文题目

给你一个整数数组 `nums`。

如果数组中任一元素的 **频次** 是 **质数**，返回 `true`；否则，返回 `false`。

元素 `x` 的 **频次** 是它在数组中出现的次数。

质数是一个大于 1 的自然数，并且只有两个因数：1 和它本身。

**示例 1：**

**输入：** nums = \[1,2,3,4,5,4\]

**输出：** true

**解释：**

数字 4 的频次是 2，而 2 是质数。

**示例 2：**

**输入：** nums = \[1,2,3,4,5\]

**输出：** false

**解释：**

所有元素的频次都是 1。

**示例 3：**

**输入：** nums = \[2,2,2,4,4\]

**输出：** true

**解释：**

数字 2 和 4 的频次都是质数。

**提示：**

- `1 <= nums.length <= 100`
- `0 <= nums[i] <= 100`

## English Statement

You are given an integer array `nums`.

Return `true` if the frequency of any element of the array is **prime**, otherwise, return `false`.

The **frequency** of an element `x` is the number of times it occurs in the array.

A prime number is a natural number greater than 1 with only two factors, 1 and itself.

**Example 1:**

**Input:** nums = \[1,2,3,4,5,4\]

**Output:** true

**Explanation:**

4 has a frequency of two, which is a prime number.

**Example 2:**

**Input:** nums = \[1,2,3,4,5\]

**Output:** false

**Explanation:**

All elements have a frequency of one.

**Example 3:**

**Input:** nums = \[2,2,2,4,4\]

**Output:** true

**Explanation:**

Both 2 and 4 have a prime frequency.

**Constraints:**

- `1 <= nums.length <= 100`
- `0 <= nums[i] <= 100`

## Hints

- Implement a function to check if a number is prime
- Find the frequencies of all the distinct elements in the array (using data structures like map in C++), check if there is any element with prime frequency

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def checkPrimeFrequency(self, nums: List[int]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool checkPrimeFrequency(vector<int>& nums) {
        
    }
};
```
