---
id: "313"
slug: "super-ugly-number"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","math","dynamic-programming"]
ac_rate: 54.69635657371986
likes: 445
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/super-ugly-number/"
leetcode_com_url: "https://leetcode.com/problems/super-ugly-number/"
---

# 313. 超级丑数 / Super Ugly Number

## 中文题目

**超级丑数** 是一个正整数，并满足其所有质因数都出现在质数数组 `primes` 中。

给你一个整数 `n` 和一个整数数组 `primes` ，返回第 `n` 个 **超级丑数** 。

题目数据保证第 `n` 个 **超级丑数** 在 **32-bit** 带符号整数范围内。

**示例 1：**

```
输入：n = 12, primes = [2,7,13,19]
输出：32 
解释：给定长度为 4 的质数数组 primes = [2,7,13,19]，前 12 个超级丑数序列为：[1,2,4,7,8,13,14,16,19,26,28,32] 。
```

**示例 2：**

```
输入：n = 1, primes = [2,3,5]
输出：1
解释：1 不含质因数，因此它的所有质因数都在质数数组 primes = [2,3,5] 中。
```

**提示：**

- `1 <= n <= 105`
- `1 <= primes.length <= 100`
- `2 <= primes[i] <= 1000`
- 题目数据 **保证** `primes[i]` 是一个质数
- `primes` 中的所有值都 **互不相同** ，且按 **递增顺序** 排列

## English Statement

A **super ugly number** is a positive integer whose prime factors are in the array `primes`.

Given an integer `n` and an array of integers `primes`, return *the* `nth` ***super ugly number***.

The `nth` **super ugly number** is **guaranteed** to fit in a **32-bit** signed integer.

**Example 1:**

```
Input: n = 12, primes = [2,7,13,19]
Output: 32
Explanation: [1,2,4,7,8,13,14,16,19,26,28,32] is the sequence of the first 12 super ugly numbers given primes = [2,7,13,19].
```

**Example 2:**

```
Input: n = 1, primes = [2,3,5]
Output: 1
Explanation: 1 has no prime factors, therefore all of its prime factors are in the array primes = [2,3,5].
```

**Constraints:**

- `1 <= n <= 105`
- `1 <= primes.length <= 100`
- `2 <= primes[i] <= 1000`
- `primes[i]` is **guaranteed** to be a prime number.
- All the values of `primes` are **unique** and sorted in **ascending order**.

## Hints

_No hints available._

## Similar Questions

- [丑数 II](https://leetcode.cn/problems/ugly-number-ii/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def nthSuperUglyNumber(self, n: int, primes: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int nthSuperUglyNumber(int n, vector<int>& primes) {
        
    }
};
```
