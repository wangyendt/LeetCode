---
id: "32"
slug: "longest-valid-parentheses"
difficulty: "Hard"
category: "Algorithms"
tags: ["stack","string","dynamic-programming","bracket-sequences"]
ac_rate: 43.159795783697426
likes: 2961
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/longest-valid-parentheses/"
leetcode_com_url: "https://leetcode.com/problems/longest-valid-parentheses/"
---

# 32. 最长有效括号 / Longest Valid Parentheses

## 中文题目

给你一个只包含 `'('` 和 `')'` 的字符串，找出最长有效（格式正确且连续）括号 子串 的长度。

左右括号匹配，即每个左括号都有对应的右括号将其闭合的字符串是格式正确的，比如 `"(()())"`。

**示例 1：**

```
输入：s = "(()"
输出：2
解释：最长有效括号子串是 "()"
```

**示例 2：**

```
输入：s = ")()())"
输出：4
解释：最长有效括号子串是 "()()"
```

**示例 3：**

```
输入：s = ""
输出：0
```

**提示：**

- `0 <= s.length <= 3 * 104`
- `s[i]` 为 `'('` 或 `')'`

## English Statement

Given a string containing just the characters `'('` and `')'`, return *the length of the longest valid (well-formed) parentheses* *substring*.

**Example 1:**

```
Input: s = "(()"
Output: 2
Explanation: The longest valid parentheses substring is "()".
```

**Example 2:**

```
Input: s = ")()())"
Output: 4
Explanation: The longest valid parentheses substring is "()()".
```

**Example 3:**

```
Input: s = ""
Output: 0
```

**Constraints:**

- `0 <= s.length <= 3 * 104`
- `s[i]` is `'('`, or `')'`.

## Hints

_No hints available._

## Similar Questions

- [有效的括号](https://leetcode.cn/problems/valid-parentheses/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def longestValidParentheses(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int longestValidParentheses(string s) {
        
    }
};
```
