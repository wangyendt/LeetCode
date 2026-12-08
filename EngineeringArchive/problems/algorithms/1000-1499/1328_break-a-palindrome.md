---
id: "1328"
slug: "break-a-palindrome"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","string"]
ac_rate: 49.251476207016324
likes: 106
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/break-a-palindrome/"
leetcode_com_url: "https://leetcode.com/problems/break-a-palindrome/"
---

# 1328. 破坏回文串 / Break a Palindrome

## 中文题目

给你一个由小写英文字母组成的回文字符串 `palindrome` ，请你将其中 **一个** 字符用任意小写英文字母替换，使得结果字符串的 **字典序最小** ，且 **不是** 回文串。

请你返回结果字符串。如果无法做到，则返回一个 **空串** 。

如果两个字符串长度相同，那么字符串 `a` 字典序比字符串 `b` 小可以这样定义：在 `a` 和 `b` 出现不同的第一个位置上，字符串 `a` 中的字符严格小于 `b` 中的对应字符。例如，`"abcc”` 字典序比 `"abcd"` 小，因为不同的第一个位置是在第四个字符，显然 `'c'` 比 `'d'` 小。

**示例 1：**

```
输入：palindrome = "abccba"
输出："aaccba"
解释：存在多种方法可以使 "abccba" 不是回文，例如 "zbccba", "aaccba", 和 "abacba" 。
在所有方法中，"aaccba" 的字典序最小。
```

**示例 2：**

```
输入：palindrome = "a"
输出：""
解释：不存在替换一个字符使 "a" 变成非回文的方法，所以返回空字符串。
```

**提示：**

- `1 <= palindrome.length <= 1000`
- `palindrome` 只包含小写英文字母。

## English Statement

Given a palindromic string of lowercase English letters `palindrome`, replace **exactly one** character with any lowercase English letter so that the resulting string is **not** a palindrome and that it is the **lexicographically smallest** one possible.

Return *the resulting string. If there is no way to replace a character to make it not a palindrome, return an **empty string**.*

A string `a` is lexicographically smaller than a string `b` (of the same length) if in the first position where `a` and `b` differ, `a` has a character strictly smaller than the corresponding character in `b`. For example, `"abcc"` is lexicographically smaller than `"abcd"` because the first position they differ is at the fourth character, and `'c'` is smaller than `'d'`.

**Example 1:**

```
Input: palindrome = "abccba"
Output: "aaccba"
Explanation: There are many ways to make "abccba" not a palindrome, such as "zbccba", "aaccba", and "abacba".
Of all the ways, "aaccba" is the lexicographically smallest.
```

**Example 2:**

```
Input: palindrome = "a"
Output: ""
Explanation: There is no way to replace a single character to make "a" not a palindrome, so return an empty string.
```

**Constraints:**

- `1 <= palindrome.length <= 1000`
- `palindrome` consists of only lowercase English letters.

## Hints

- How to detect if there is impossible to perform the replacement? Only when the length = 1.
- Change the first non 'a' character to 'a'.
- What if the string has only 'a'?
- Change the last character to 'b'.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def breakPalindrome(self, palindrome: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string breakPalindrome(string palindrome) {
        
    }
};
```
