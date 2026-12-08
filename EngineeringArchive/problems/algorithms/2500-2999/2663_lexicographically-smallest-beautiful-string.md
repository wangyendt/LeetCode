---
id: "2663"
slug: "lexicographically-smallest-beautiful-string"
difficulty: "Hard"
category: "Algorithms"
tags: ["greedy","string"]
ac_rate: 60.814235643030464
likes: 47
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/lexicographically-smallest-beautiful-string/"
leetcode_com_url: "https://leetcode.com/problems/lexicographically-smallest-beautiful-string/"
---

# 2663. 字典序最小的美丽字符串 / Lexicographically Smallest Beautiful String

## 中文题目

如果一个字符串满足以下条件，则称其为 **美丽字符串** ：

- 它由英语小写字母表的前 `k` 个字母组成。
- 它不包含任何长度为 `2` 或更长的回文子字符串。

给你一个长度为 `n` 的美丽字符串 `s` 和一个正整数 `k` 。

请你找出并返回一个长度为 `n` 的美丽字符串，该字符串还满足：在字典序大于 `s` 的所有美丽字符串中字典序最小。如果不存在这样的字符串，则返回一个空字符串。

对于长度相同的两个字符串 `a` 和 `b` ，如果字符串 `a` 在与字符串 `b` 不同的第一个位置上的字符字典序更大，则字符串 `a` 的字典序大于字符串 `b` 。

- 例如，`"abcd"` 的字典序比 `"abcc"` 更大，因为在不同的第一个位置（第四个字符）上 `d` 的字典序大于 `c` 。

**示例 1：**

```
输入：s = "abcz", k = 26
输出："abda"
解释：字符串 "abda" 既是美丽字符串，又满足字典序大于 "abcz" 。
可以证明不存在字符串同时满足字典序大于 "abcz"、美丽字符串、字典序小于 "abda" 这三个条件。
```

**示例 2：**

```
输入：s = "dc", k = 4
输出：""
解释：可以证明，不存在既是美丽字符串，又字典序大于 "dc" 的字符串。
```

**提示：**

- `1 <= n == s.length <= 105`
- `4 <= k <= 26`
- `s` 是一个美丽字符串

## English Statement

A string is **beautiful** if:

- It consists of the first `k` letters of the English lowercase alphabet.
- It does not contain any substring of length `2` or more which is a palindrome.

You are given a beautiful string `s` of length `n` and a positive integer `k`.

Return *the lexicographically smallest string of length* `n`*, which is larger than* `s` *and is **beautiful***. If there is no such string, return an empty string.

A string `a` is lexicographically larger than a string `b` (of the same length) if in the first position where `a` and `b` differ, `a` has a character strictly larger than the corresponding character in `b`.

- For example, `"abcd"` is lexicographically larger than `"abcc"` because the first position they differ is at the fourth character, and `d` is greater than `c`.

**Example 1:**

```
Input: s = "abcz", k = 26
Output: "abda"
Explanation: The string "abda" is beautiful and lexicographically larger than the string "abcz".
It can be proven that there is no string that is lexicographically larger than the string "abcz", beautiful, and lexicographically smaller than the string "abda".
```

**Example 2:**

```
Input: s = "dc", k = 4
Output: ""
Explanation: It can be proven that there is no string that is lexicographically larger than the string "dc" and is beautiful.
```

**Constraints:**

- `1 <= n == s.length <= 105`
- `4 <= k <= 26`
- `s` is a beautiful string.

## Hints

- If the string does not contain any palindromic substrings of lengths 2 and 3, then the string does not contain any palindromic substrings at all.
- Iterate from right to left and if it is possible to increase character at index i without creating any palindromic substrings of lengths 2 and 3, then increase it.
- After increasing the character at index i, set every character after index i equal to character a. With this, we will ensure that we have created a lexicographically larger string than s, which does not contain any palindromes before index i and is lexicographically the smallest.
- Finally, we are just left with a case to fix palindromic substrings, which come after index i. This can be done with a similar method mentioned in the second hint.

## Similar Questions

- [交换字符串中的元素](https://leetcode.cn/problems/smallest-string-with-swaps/) (Medium)
- [找到指定长度的回文数](https://leetcode.cn/problems/find-palindrome-with-fixed-length/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def smallestBeautifulString(self, s: str, k: int) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string smallestBeautifulString(string s, int k) {
        
    }
};
```
