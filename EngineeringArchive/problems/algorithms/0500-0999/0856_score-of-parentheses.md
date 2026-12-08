---
id: "856"
slug: "score-of-parentheses"
difficulty: "Medium"
category: "Algorithms"
tags: ["stack","string","bracket-sequences"]
ac_rate: 69.96028151348338
likes: 580
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/score-of-parentheses/"
leetcode_com_url: "https://leetcode.com/problems/score-of-parentheses/"
---

# 856. 括号的分数 / Score of Parentheses

## 中文题目

给定一个平衡括号字符串 `S`，按下述规则计算该字符串的分数：

- `()` 得 1 分。
- `AB` 得 `A + B` 分，其中 A 和 B 是平衡括号字符串。
- `(A)` 得 `2 * A` 分，其中 A 是平衡括号字符串。

**示例 1：**

```
输入： "()"
输出： 1
```

**示例 2：**

```
输入： "(())"
输出： 2
```

**示例 3：**

```
输入： "()()"
输出： 2
```

**示例 4：**

```
输入： "(()(()))"
输出： 6
```

**提示：**

1. `S` 是平衡括号字符串，且只含有 `(` 和 `)` 。
2. `2 <= S.length <= 50`

## English Statement

Given a balanced parentheses string `s`, return *the **score** of the string*.

The **score** of a balanced parentheses string is based on the following rule:

- `"()"` has score `1`.
- `AB` has score `A + B`, where `A` and `B` are balanced parentheses strings.
- `(A)` has score `2 * A`, where `A` is a balanced parentheses string.

**Example 1:**

```
Input: s = "()"
Output: 1
```

**Example 2:**

```
Input: s = "(())"
Output: 2
```

**Example 3:**

```
Input: s = "()()"
Output: 2
```

**Constraints:**

- `2 <= s.length <= 50`
- `s` consists of only `'('` and `')'`.
- `s` is a balanced parentheses string.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def scoreOfParentheses(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int scoreOfParentheses(string s) {
        
    }
};
```
