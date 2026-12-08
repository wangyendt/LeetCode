---
id: "1163"
slug: "last-substring-in-lexicographical-order"
difficulty: "Hard"
category: "Algorithms"
tags: ["two-pointers","string","lyndon-factorization"]
ac_rate: 36.525052699854065
likes: 209
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/last-substring-in-lexicographical-order/"
leetcode_com_url: "https://leetcode.com/problems/last-substring-in-lexicographical-order/"
---

# 1163. 按字典序排在最后的子串 / Last Substring in Lexicographical Order

## 中文题目

给你一个字符串 `s` ，找出它的所有子串并按字典序排列，返回排在最后的那个子串。

**示例 1：**

```
输入：s = "abab"
输出："bab"
解释：我们可以找出 7 个子串 ["a", "ab", "aba", "abab", "b", "ba", "bab"]。按字典序排在最后的子串是 "bab"。
```

**示例 2：**

```
输入：s = "leetcode"
输出："tcode"
```

**提示：**

- `1 <= s.length <= 4 * 105`
- `s` 仅含有小写英文字符。

## English Statement

Given a string `s`, return *the last substring of* `s` *in lexicographical order*.

**Example 1:**

```
Input: s = "abab"
Output: "bab"
Explanation: The substrings are ["a", "ab", "aba", "abab", "b", "ba", "bab"]. The lexicographically maximum substring is "bab".
```

**Example 2:**

```
Input: s = "leetcode"
Output: "tcode"
```

**Constraints:**

- `1 <= s.length <= 4 * 105`
- `s` contains only lowercase English letters.

## Hints

- Assume that the answer is a sub-string from index i to j. If you add the character at index j+1 you get a better answer.
- The answer is always a suffix of the given string.
- Since the limits are high, we need an efficient data structure.
- Use suffix array.

## Similar Questions

- [从盒子中找出字典序最大的字符串 I](https://leetcode.cn/problems/find-the-lexicographically-largest-string-from-the-box-i/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def lastSubstring(self, s: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string lastSubstring(string s) {
        
    }
};
```
