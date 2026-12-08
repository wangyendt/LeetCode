---
id: "3455"
slug: "shortest-matching-substring"
difficulty: "Hard"
category: "Algorithms"
tags: ["two-pointers","string","binary-search","string-matching"]
ac_rate: 37.801337877066764
likes: 12
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/shortest-matching-substring/"
leetcode_com_url: "https://leetcode.com/problems/shortest-matching-substring/"
---

# 3455. 最短匹配子字符串 / Shortest Matching Substring

## 中文题目

给你一个字符串 `s` 和一个模式字符串 `p`，其中 `p` **恰好** 包含 **两个** `'*'` 字符。

`p` 中的 `'*'` 匹配零个或多个字符的任何序列。

返回 `s` 中与 `p` 匹配的 **最短** 子字符串的长度。如果没有这样的子字符串，返回 -1。

**子字符串** 是字符串中的一个连续字符序列（空子字符串也被认为是合法字符串）。

**示例 1：**

**输入：** s = "abaacbaecebce", p = "ba\*c\*ce"

**输出：** 8

**解释：**

在 `s` 中，`p` 的最短匹配子字符串是 `"baecebce"`。

**示例 2：**

**输入：** s = "baccbaadbc", p = "cc\*baa\*adb"

**输出：** -1

**解释：**

在 `s` 中没有匹配的子字符串。

**示例 3：**

**输入：** s = "a", p = "\*\*"

**输出：** 0

**解释：**

空子字符串是最短的匹配子字符串。

**示例 4：**

**输入：** s = "madlogic", p = "\*adlogi\*"

**输出：** 6

**解释：**

在 `s` 中，`p` 的最短匹配子字符串是 `"adlogi"`。

**提示：**

- `1 <= s.length <= 105`
- `2 <= p.length <= 105`
- `s` 仅包含小写英文字母。
- `p` 仅包含小写英文字母，并且恰好包含两个 `'*'`。

## English Statement

You are given a string `s` and a pattern string `p`, where `p` contains **exactly two** `'*'` characters.

The `'*'` in `p` matches any sequence of zero or more characters.

Return the length of the **shortest** substring in `s` that matches `p`. If there is no such substring, return -1.

**Note:** The empty substring is considered valid.

**Example 1:**

**Input:** s = "abaacbaecebce", p = "ba\*c\*ce"

**Output:** 8

**Explanation:**

The shortest matching substring of `p` in `s` is `"baecebce"`.

**Example 2:**

**Input:** s = "baccbaadbc", p = "cc\*baa\*adb"

**Output:** -1

**Explanation:**

There is no matching substring in `s`.

**Example 3:**

**Input:** s = "a", p = "\*\*"

**Output:** 0

**Explanation:**

The empty substring is the shortest matching substring.

**Example 4:**

**Input:** s = "madlogic", p = "\*adlogi\*"

**Output:** 6

**Explanation:**

The shortest matching substring of `p` in `s` is `"adlogi"`.

**Constraints:**

- `1 <= s.length <= 105`
- `2 <= p.length <= 105`
- `s` contains only lowercase English letters.
- `p` contains only lowercase English letters and exactly two `'*'`.

## Hints

- The pattern string `p` can be divided into three segments.
- Use the KMP algorithm to locate all occurrences of each segment in `s`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def shortestMatchingSubstring(self, s: str, p: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int shortestMatchingSubstring(string s, string p) {
        
    }
};
```
