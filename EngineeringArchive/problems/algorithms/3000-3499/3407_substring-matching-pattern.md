---
id: "3407"
slug: "substring-matching-pattern"
difficulty: "Easy"
category: "Algorithms"
tags: ["string","string-matching"]
ac_rate: 33.99095766543362
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/substring-matching-pattern/"
leetcode_com_url: "https://leetcode.com/problems/substring-matching-pattern/"
---

# 3407. 子字符串匹配模式 / Substring Matching Pattern

## 中文题目

给你一个字符串 `s` 和一个模式字符串 `p` ，其中 `p` **恰好** 包含 **一个** `'*'` 符号。

`p` 中的 `'*'` 符号可以被替换为零个或多个字符组成的任意字符序列。

如果 `p` 可以变成 `s` 的 子字符串，那么返回 `true` ，否则返回 `false` 。

**示例 1：**

**输入：**s = "leetcode", p = "ee\*e"

**输出：**true

**解释：**

将 `'*'` 替换为 `"tcod"` ，子字符串 `"eetcode"` 匹配模式串。

**示例 2：**

**输入：**s = "car", p = "c\*v"

**输出：**false

**解释：**

不存在匹配模式串的子字符串。

**示例 3：**

**输入：**s = "luck", p = "u\*"

**输出：**true

**解释：**

子字符串 `"u"` ，`"uc"` 和 `"uck"` 都匹配模式串。

**提示：**

- `1 <= s.length <= 50`
- ` 1 <= p.length <= 50  `
- `s` 只包含小写英文字母。
- `p` 只包含小写英文字母和一个 `'*'` 符号。

## English Statement

You are given a string `s` and a pattern string `p`, where `p` contains **exactly one** `'*'` character.

The `'*'` in `p` can be replaced with any sequence of zero or more characters.

Return `true` if `p` can be made a substring of `s`, and `false` otherwise.

**Example 1:**

**Input:** s = "leetcode", p = "ee\*e"

**Output:** true

**Explanation:**

By replacing the `'*'` with `"tcod"`, the substring `"eetcode"` matches the pattern.

**Example 2:**

**Input:** s = "car", p = "c\*v"

**Output:** false

**Explanation:**

There is no substring matching the pattern.

**Example 3:**

**Input:** s = "luck", p = "u\*"

**Output:** true

**Explanation:**

The substrings `"u"`, `"uc"`, and `"uck"` match the pattern.

**Constraints:**

- `1 <= s.length <= 50`
- ` 1 <= p.length <= 50  `
- `s` contains only lowercase English letters.
- `p` contains only lowercase English letters and exactly one `'*'`

## Hints

- Divide the pattern in two strings and search in the string.

## Similar Questions

- [通配符匹配](https://leetcode.cn/problems/wildcard-matching/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def hasMatch(self, s: str, p: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool hasMatch(string s, string p) {
        
    }
};
```
