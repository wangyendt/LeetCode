---
id: "1390"
slug: "four-divisors"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","math","sieve-theory","prime-factorization"]
ac_rate: 50.771065027461255
likes: 69
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/four-divisors/"
leetcode_com_url: "https://leetcode.com/problems/four-divisors/"
---

# 1390. 四因数 / Four Divisors

## 中文题目

给你一个整数数组 `nums`，请你返回该数组中恰有四个因数的这些整数的各因数之和。如果数组中不存在满足题意的整数，则返回 `0` 。

**示例 1：**

```
输入：nums = [21,4,7]
输出：32
解释：
21 有 4 个因数：1, 3, 7, 21
4 有 3 个因数：1, 2, 4
7 有 2 个因数：1, 7
答案仅为 21 的所有因数的和。
```

**示例 2:**

```
输入: nums = [21,21]
输出: 64
```

**示例 3:**

```
输入: nums = [1,2,3,4,5]
输出: 0
```

**提示：**

- `1 <= nums.length <= 104`
- `1 <= nums[i] <= 105`

## English Statement

Given an integer array `nums`, return *the sum of divisors of the integers in that array that have exactly four divisors*. If there is no such integer in the array, return `0`.

**Example 1:**

```
Input: nums = [21,4,7]
Output: 32
Explanation: 
21 has 4 divisors: 1, 3, 7, 21
4 has 3 divisors: 1, 2, 4
7 has 2 divisors: 1, 7
The answer is the sum of divisors of 21 only.
```

**Example 2:**

```
Input: nums = [21,21]
Output: 64
```

**Example 3:**

```
Input: nums = [1,2,3,4,5]
Output: 0
```

**Constraints:**

- `1 <= nums.length <= 104`
- `1 <= nums[i] <= 105`

## Hints

- Find the divisors of each element in the array.
- You only need to loop to the square root of a number to find its divisors.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def sumFourDivisors(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int sumFourDivisors(vector<int>& nums) {
        
    }
};
```
