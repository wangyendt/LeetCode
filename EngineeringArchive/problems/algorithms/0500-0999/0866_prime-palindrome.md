---
id: "866"
slug: "prime-palindrome"
difficulty: "Medium"
category: "Algorithms"
tags: ["math","number-theory","primality-test"]
ac_rate: 26.406099543797062
likes: 122
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/prime-palindrome/"
leetcode_com_url: "https://leetcode.com/problems/prime-palindrome/"
---

# 866. 回文质数 / Prime Palindrome

## 中文题目

给你一个整数 `n` ，返回大于或等于 `n` 的最小 **回文质数**。

一个整数如果恰好有两个除数：`1` 和它本身，那么它是 **质数** 。注意，`1` 不是质数。

- 例如，`2`、`3`、`5`、`7`、`11` 和 `13` 都是质数。

一个整数如果从左向右读和从右向左读是相同的，那么它是 **回文数** 。

- 例如，`101` 和 `12321` 都是回文数。

测试用例保证答案总是存在，并且在 `[2, 2 * 108]` 范围内。

**示例 1：**

```
输入：n = 6
输出：7
```

**示例 2：**

```
输入：n = 8
输出：11
```

**示例 3：**

```
输入：n = 13
输出：101
```

**提示：**

- `1 <= n <= 108`

## English Statement

Given an integer n, return *the smallest **prime palindrome** greater than or equal to* `n`.

An integer is **prime** if it has exactly two divisors: `1` and itself. Note that `1` is not a prime number.

- For example, `2`, `3`, `5`, `7`, `11`, and `13` are all primes.

An integer is a **palindrome** if it reads the same from left to right as it does from right to left.

- For example, `101` and `12321` are palindromes.

The test cases are generated so that the answer always exists and is in the range `[2, 2 * 108]`.

**Example 1:**

```
Input: n = 6
Output: 7
```

**Example 2:**

```
Input: n = 8
Output: 11
```

**Example 3:**

```
Input: n = 13
Output: 101
```

**Constraints:**

- `1 <= n <= 108`

## Hints

_No hints available._

## Similar Questions

- [k 镜像数字的和](https://leetcode.cn/problems/sum-of-k-mirror-numbers/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def primePalindrome(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int primePalindrome(int n) {
        
    }
};
```
