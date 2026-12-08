---
id: "3556"
slug: "sum-of-largest-prime-substrings"
difficulty: "Medium"
category: "Algorithms"
tags: ["hash-table","math","string","number-theory","sorting"]
ac_rate: 46.51350261991133
likes: 6
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/sum-of-largest-prime-substrings/"
leetcode_com_url: "https://leetcode.com/problems/sum-of-largest-prime-substrings/"
---

# 3556. 最大质数子字符串之和 / Sum of Largest Prime Substrings

## 中文题目

给定一个字符串 `s`，找出可以由其 **子字符串** 组成的 **3个最大的不同质数** 的和。

返回这些质数的 **总和** ，如果少于 3 个不同的质数，则返回 **所有** 不同质数的和。

质数是大于 1 且只有两个因数的自然数：1和它本身。

**子字符串** 是字符串中的一个连续字符序列。

**注意：**每个质数即使出现在 **多个** 子字符串中，也只能计算 **一次** 。此外，将子字符串转换为整数时，忽略任何前导零。

**示例 1：**

**输入：** s = "12234"

**输出：** 1469

**解释：**

- 由 `"12234"` 的子字符串形成的不同质数为 2 ，3 ，23 ，223 和 1223。
- 最大的 3 个质数是 1223、223 和 23。它们的和是 1469。

**示例 2：**

**输入：** s = "111"

**输出：** 11

**解释：**

- 由 `"111"` 的子字符串形成的不同质数是 11。
- 由于只有一个质数，所以结果是 11。

**提示：**

- `1 <= s.length <= 10`
- `s` 仅由数字组成。

## English Statement

Given a string `s`, find the sum of the **3 largest unique prime numbers** that can be formed using any of its **substrings**.

Return the **sum** of the three largest unique prime numbers that can be formed. If fewer than three exist, return the sum of **all** available primes. If no prime numbers can be formed, return 0.

**Note:** Each prime number should be counted only **once**, even if it appears in **multiple** substrings. Additionally, when converting a substring to an integer, any leading zeros are ignored.

**Example 1:**

**Input:** s = "12234"

**Output:** 1469

**Explanation:**

- The unique prime numbers formed from the substrings of `"12234"` are 2, 3, 23, 223, and 1223.
- The 3 largest primes are 1223, 223, and 23. Their sum is 1469.

**Example 2:**

**Input:** s = "111"

**Output:** 11

**Explanation:**

- The unique prime number formed from the substrings of `"111"` is 11.
- Since there is only one prime number, the sum is 11.

**Constraints:**

- `1 <= s.length <= 10`
- `s` consists of only digits.

## Hints

- Iterate over all substrings of `s` to generate candidate numbers.
- Check each candidate for primality in `O(sqrt(n))` time.
- Store unique primes, then sum the three largest (or all if fewer than three).

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def sumOfLargestPrimes(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long sumOfLargestPrimes(string s) {
        
    }
};
```
