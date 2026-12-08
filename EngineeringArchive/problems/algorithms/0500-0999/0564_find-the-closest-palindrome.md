---
id: "564"
slug: "find-the-closest-palindrome"
difficulty: "Hard"
category: "Algorithms"
tags: ["math","string"]
ac_rate: 30.61297607156816
likes: 299
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-closest-palindrome/"
leetcode_com_url: "https://leetcode.com/problems/find-the-closest-palindrome/"
---

# 564. 寻找最近的回文数 / Find the Closest Palindrome

## 中文题目

给定一个表示整数的字符串 `n` ，返回与它最近的回文整数（不包括自身）。如果不止一个，返回较小的那个。

“最近的”定义为两个整数**差的绝对值**最小。

**示例 1:**

```
输入: n = "123"
输出: "121"
```

**示例 2:**

```
输入: n = "1"
输出: "0"
解释: 0 和 2是最近的回文，但我们返回最小的，也就是 0。
```

**提示:**

- `1 <= n.length <= 18`
- `n` 只由数字组成
- `n` 不含前导 0
- `n` 代表在 `[1, 1018 - 1]` 范围内的整数

## English Statement

Given a string `n` representing an integer, return *the closest integer (not including itself), which is a palindrome*. If there is a tie, return ***the smaller one***.

The closest is defined as the absolute difference minimized between two integers.

**Example 1:**

```
Input: n = "123"
Output: "121"
```

**Example 2:**

```
Input: n = "1"
Output: "0"
Explanation: 0 and 2 are the closest palindromes but we return the smallest which is 0.
```

**Constraints:**

- `1 <= n.length <= 18`
- `n` consists of only digits.
- `n` does not have leading zeros.
- `n` is representing an integer in the range `[1, 1018 - 1]`.

## Hints

- Will brute force work for this problem? Think of something else.
- Take some examples like 1234, 999,1000, etc and check their closest palindromes. How many different cases are possible?
- Do we have to consider only left half or right half of the string or both?
- Try to find the closest palindrome of these numbers- 12932, 99800, 12120. Did you observe something?

## Similar Questions

- [找到指定长度的回文数](https://leetcode.cn/problems/find-palindrome-with-fixed-length/) (Medium)
- [下个由相同数字构成的回文串](https://leetcode.cn/problems/next-palindrome-using-same-digits/) (Hard)
- [统计好整数的数目](https://leetcode.cn/problems/find-the-count-of-good-integers/) (Hard)
- [找出最大的 N 位 K 回文数](https://leetcode.cn/problems/find-the-largest-palindrome-divisible-by-k/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def nearestPalindromic(self, n: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string nearestPalindromic(string n) {
        
    }
};
```
