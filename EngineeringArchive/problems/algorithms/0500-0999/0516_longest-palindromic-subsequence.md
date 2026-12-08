---
id: "516"
slug: "longest-palindromic-subsequence"
difficulty: "Medium"
category: "Algorithms"
tags: ["string","dynamic-programming"]
ac_rate: 67.55562136748972
likes: 1451
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/longest-palindromic-subsequence/"
leetcode_com_url: "https://leetcode.com/problems/longest-palindromic-subsequence/"
---

# 516. 最长回文子序列 / Longest Palindromic Subsequence

## 中文题目

给你一个字符串 `s` ，找出其中最长的回文子序列，并返回该序列的长度。

子序列定义为：不改变剩余字符顺序的情况下，删除某些字符或者不删除任何字符形成的一个序列。

**示例 1：**

```
输入：s = "bbbab"
输出：4
解释：一个可能的最长回文子序列为 "bbbb" 。
```

**示例 2：**

```
输入：s = "cbbd"
输出：2
解释：一个可能的最长回文子序列为 "bb" 。
```

**提示：**

- `1 <= s.length <= 1000`
- `s` 仅由小写英文字母组成

## English Statement

Given a string `s`, find *the longest palindromic **subsequence**'s length in* `s`.

A **subsequence** is a sequence that can be derived from another sequence by deleting some or no elements without changing the order of the remaining elements.

**Example 1:**

```
Input: s = "bbbab"
Output: 4
Explanation: One possible longest palindromic subsequence is "bbbb".
```

**Example 2:**

```
Input: s = "cbbd"
Output: 2
Explanation: One possible longest palindromic subsequence is "bb".
```

**Constraints:**

- `1 <= s.length <= 1000`
- `s` consists only of lowercase English letters.

## Hints

_No hints available._

## Similar Questions

- [最长回文子串](https://leetcode.cn/problems/longest-palindromic-substring/) (Medium)
- [回文子串](https://leetcode.cn/problems/palindromic-substrings/) (Medium)
- [统计不同回文子序列](https://leetcode.cn/problems/count-different-palindromic-subsequences/) (Hard)
- [最长公共子序列](https://leetcode.cn/problems/longest-common-subsequence/) (Medium)
- [最长回文子序列 II](https://leetcode.cn/problems/longest-palindromic-subsequence-ii/) (Medium)
- [由子序列构造的最长回文串的长度](https://leetcode.cn/problems/maximize-palindrome-length-from-subsequences/) (Hard)
- [两个回文子序列长度的最大乘积](https://leetcode.cn/problems/maximum-product-of-the-length-of-two-palindromic-subsequences/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int longestPalindromeSubseq(string s) {
        
    }
};
```
