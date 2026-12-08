---
id: "730"
slug: "count-different-palindromic-subsequences"
difficulty: "Hard"
category: "Algorithms"
tags: ["string","dynamic-programming"]
ac_rate: 62.18647245849072
likes: 390
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-different-palindromic-subsequences/"
leetcode_com_url: "https://leetcode.com/problems/count-different-palindromic-subsequences/"
---

# 730. 统计不同回文子序列 / Count Different Palindromic Subsequences

## 中文题目

给你一个字符串 `s` ，返回 `s` 中不同的非空回文子序列个数 。由于答案可能很大，请返回对 `109 + 7` **取余** 的结果。

字符串的子序列可以经由字符串删除 0 个或多个字符获得。

如果一个序列与它反转后的序列一致，那么它是回文序列。

如果存在某个 `i` , 满足 `ai != bi`<sub> </sub>，则两个序列 `a1, a2, ...` 和 `b1, b2, ...` 不同。

**示例 1：**

```
输入：s = 'bccb'
输出：6
解释：6 个不同的非空回文子字符序列分别为：'b', 'c', 'bb', 'cc', 'bcb', 'bccb'。
注意：'bcb' 虽然出现两次但仅计数一次。
```

**示例 2：**

```
输入：s = 'abcdabcdabcdabcdabcdabcdabcdabcddcbadcbadcbadcbadcbadcbadcbadcba'
输出：104860361
解释：共有 3104860382 个不同的非空回文子序列，104860361 是对 109 + 7 取余后的值。
```

**提示：**

- `1 <= s.length <= 1000`
- `s[i]` 仅包含 `'a'`, `'b'`, `'c'` 或 `'d'`

## English Statement

Given a string s, return *the number of different non-empty palindromic subsequences in* `s`. Since the answer may be very large, return it **modulo** `109 + 7`.

A subsequence of a string is obtained by deleting zero or more characters from the string.

A sequence is palindromic if it is equal to the sequence reversed.

Two sequences `a1, a2, ...` and `b1, b2, ...` are different if there is some `i` for which `ai != bi`.

**Example 1:**

```
Input: s = "bccb"
Output: 6
Explanation: The 6 different non-empty palindromic subsequences are 'b', 'c', 'bb', 'cc', 'bcb', 'bccb'.
Note that 'bcb' is counted only once, even though it occurs twice.
```

**Example 2:**

```
Input: s = "abcdabcdabcdabcdabcdabcdabcdabcddcbadcbadcbadcbadcbadcbadcbadcba"
Output: 104860361
Explanation: There are 3104860382 different non-empty palindromic subsequences, which is 104860361 modulo 109 + 7.
```

**Constraints:**

- `1 <= s.length <= 1000`
- `s[i]` is either `'a'`, `'b'`, `'c'`, or `'d'`.

## Hints

- Let dp(i, j) be the answer for the string T = S\[i:j+1\] including the empty sequence. The answer is the number of unique characters in T, plus palindromes of the form "a\_a", "b\_b", "c\_c", and "d\_d", where "\_" represents zero or more characters.

## Similar Questions

- [最长回文子序列](https://leetcode.cn/problems/longest-palindromic-subsequence/) (Medium)
- [统计回文子序列数目](https://leetcode.cn/problems/count-palindromic-subsequences/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def countPalindromicSubsequences(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countPalindromicSubsequences(string s) {
        
    }
};
```
