---
id: "2781"
slug: "length-of-the-longest-valid-substring"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","hash-table","string","sliding-window"]
ac_rate: 44.54335641279261
likes: 49
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/length-of-the-longest-valid-substring/"
leetcode_com_url: "https://leetcode.com/problems/length-of-the-longest-valid-substring/"
---

# 2781. 最长合法子字符串的长度 / Length of the Longest Valid Substring

## 中文题目

给你一个字符串 `word` 和一个字符串数组 `forbidden` 。

如果一个字符串不包含 `forbidden` 中的任何字符串，我们称这个字符串是 **合法** 的。

请你返回字符串 `word` 的一个 **最长合法子字符串** 的长度。

**子字符串** 指的是一个字符串中一段连续的字符，它可以为空。

**示例 1：**

```
输入：word = "cbaaaabc", forbidden = ["aaa","cb"]
输出：4
解释：总共有 11 个合法子字符串："c", "b", "a", "ba", "aa", "bc", "baa", "aab", "ab", "abc" 和 "aabc"。最长合法子字符串的长度为 4 。
其他子字符串都要么包含 "aaa" ，要么包含 "cb" 。
```

**示例 2：**

```
输入：word = "leetcode", forbidden = ["de","le","e"]
输出：4
解释：总共有 11 个合法子字符串："l" ，"t" ，"c" ，"o" ，"d" ，"tc" ，"co" ，"od" ，"tco" ，"cod" 和 "tcod" 。最长合法子字符串的长度为 4 。
所有其他子字符串都至少包含 "de" ，"le" 和 "e" 之一。
```

**提示：**

- `1 <= word.length <= 105`
- `word` 只包含小写英文字母。
- `1 <= forbidden.length <= 105`
- `1 <= forbidden[i].length <= 10`
- `forbidden[i]` 只包含小写英文字母。

## English Statement

You are given a string `word` and an array of strings `forbidden`.

A string is called **valid** if none of its substrings are present in `forbidden`.

Return *the length of the **longest valid substring** of the string* `word`.

A **substring** is a contiguous sequence of characters in a string, possibly empty.

**Example 1:**

```
Input: word = "cbaaaabc", forbidden = ["aaa","cb"]
Output: 4
Explanation: There are 11 valid substrings in word: "c", "b", "a", "ba", "aa", "bc", "baa", "aab", "ab", "abc" and "aabc". The length of the longest valid substring is 4. 
It can be shown that all other substrings contain either "aaa" or "cb" as a substring. 
```

**Example 2:**

```
Input: word = "leetcode", forbidden = ["de","le","e"]
Output: 4
Explanation: There are 11 valid substrings in word: "l", "t", "c", "o", "d", "tc", "co", "od", "tco", "cod", and "tcod". The length of the longest valid substring is 4.
It can be shown that all other substrings contain either "de", "le", or "e" as a substring. 
```

**Constraints:**

- `1 <= word.length <= 105`
- `word` consists only of lowercase English letters.
- `1 <= forbidden.length <= 105`
- `1 <= forbidden[i].length <= 10`
- `forbidden[i]` consists only of lowercase English letters.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def longestValidSubstring(self, word: str, forbidden: List[str]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int longestValidSubstring(string word, vector<string>& forbidden) {
        
    }
};
```
