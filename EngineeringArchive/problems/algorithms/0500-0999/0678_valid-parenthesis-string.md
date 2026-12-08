---
id: "678"
slug: "valid-parenthesis-string"
difficulty: "Medium"
category: "Algorithms"
tags: ["stack","greedy","string","dynamic-programming","bracket-sequences"]
ac_rate: 41.37422304929315
likes: 716
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/valid-parenthesis-string/"
leetcode_com_url: "https://leetcode.com/problems/valid-parenthesis-string/"
---

# 678. 有效的括号字符串 / Valid Parenthesis String

## 中文题目

给你一个只包含三种字符的字符串，支持的字符类型分别是 `'('`、`')'` 和 `'*'`。请你检验这个字符串是否为有效字符串，如果是 **有效** 字符串返回 `true` 。

**有效** 字符串符合如下规则：

- 任何左括号 `'('` 必须有相应的右括号 `')'`。
- 任何右括号 `')'` 必须有相应的左括号 `'('` 。
- 左括号 `'('` 必须在对应的右括号之前 `')'`。
- `'*'` 可以被视为单个右括号 `')'` ，或单个左括号 `'('` ，或一个空字符串 `""`。

**示例 1：**

```
输入：s = "()"
输出：true
```

**示例 2：**

```
输入：s = "(*)"
输出：true
```

**示例 3：**

```
输入：s = "(*))"
输出：true
```

**提示：**

- `1 <= s.length <= 100`
- `s[i]` 为 `'('`、`')'` 或 `'*'`

## English Statement

Given a string `s` containing only three types of characters: `'('`, `')'` and `'*'`, return `true` *if* `s` *is **valid***.

The following rules define a **valid** string:

- Any left parenthesis `'('` must have a corresponding right parenthesis `')'`.
- Any right parenthesis `')'` must have a corresponding left parenthesis `'('`.
- Left parenthesis `'('` must go before the corresponding right parenthesis `')'`.
- `'*'` could be treated as a single right parenthesis `')'` or a single left parenthesis `'('` or an empty string `""`.

**Example 1:**

```
Input: s = "()"
Output: true
```

**Example 2:**

```
Input: s = "(*)"
Output: true
```

**Example 3:**

```
Input: s = "(*))"
Output: true
```

**Example 4:**

```
Input: s = "("
Output: false
```

**Constraints:**

- `1 <= s.length <= 100`
- `s[i]` is `'('`, `')'` or `'*'`.

## Hints

- Use backtracking to explore all possible combinations of treating '\*' as either '(', ')', or an empty string. If any combination leads to a valid string, return true.
- DP\[i\]\[j\] represents whether the substring s\[i:j\] is valid.
- Keep track of the count of open parentheses encountered so far. If you encounter a close parenthesis, it should balance with an open parenthesis. Utilize a stack to handle this effectively.
- How about using 2 stacks instead of 1? Think about it.

## Similar Questions

- [特殊的二进制字符串](https://leetcode.cn/problems/special-binary-string/) (Hard)
- [判断一个括号字符串是否有效](https://leetcode.cn/problems/check-if-a-parentheses-string-can-be-valid/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def checkValidString(self, s: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool checkValidString(string s) {
        
    }
};
```
