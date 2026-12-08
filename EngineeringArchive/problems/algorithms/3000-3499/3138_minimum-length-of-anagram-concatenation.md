---
id: "3138"
slug: "minimum-length-of-anagram-concatenation"
difficulty: "Medium"
category: "Algorithms"
tags: ["hash-table","string","counting"]
ac_rate: 49.2741981754547
likes: 43
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-length-of-anagram-concatenation/"
leetcode_com_url: "https://leetcode.com/problems/minimum-length-of-anagram-concatenation/"
---

# 3138. 同位字符串连接的最小长度 / Minimum Length of Anagram Concatenation

## 中文题目

给你一个字符串 `s` ，它由某个字符串 `t` 和若干 `t` 的 **同位字符串** 连接而成。

请你返回字符串 `t` 的 **最小** 可能长度。

**同位字符串** 指的是重新排列一个字符串的字母得到的另外一个字符串。例如，"aab"，"aba" 和 "baa" 是 "aab" 的同位字符串。

**示例 1：**

**输入：**s = "abba"

**输出：**2

**解释：**

一个可能的字符串 `t` 为 `"ba"` 。

**示例 2：**

**输入：**s = "cdef"

**输出：**4

**解释：**

一个可能的字符串 `t` 为 `"cdef"` ，注意 `t` 可能等于 `s` 。

**示例** **3：**

**输入：**s = "abcbcacabbaccba"

**输出：**3

**提示：**

- `1 <= s.length <= 105`
- `s` 只包含小写英文字母。

## English Statement

You are given a string `s`, which is known to be a concatenation of **anagrams** of some string `t`.

Return the **minimum** possible length of the string `t`.

An **anagram** is formed by rearranging the letters of a string. For example, "aab", "aba", and, "baa" are anagrams of "aab".

**Example 1:**

**Input:** s = "abba"

**Output:** 2

**Explanation:**

One possible string `t` could be `"ba"`.

**Example 2:**

**Input:** s = "cdef"

**Output:** 4

**Explanation:**

One possible string `t` could be `"cdef"`, notice that `t` can be equal to `s`.

**Example 2:**

**Input:** s = "abcbcacabbaccba"

**Output:** 3

**Constraints:**

- `1 <= s.length <= 105`
- `s` consist only of lowercase English letters.

## Hints

- The answer should be a divisor of `s.length`.
- Check each candidate naively.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minAnagramLength(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minAnagramLength(string s) {
        
    }
};
```
