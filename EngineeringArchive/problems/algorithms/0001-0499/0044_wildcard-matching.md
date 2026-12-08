---
id: "44"
slug: "wildcard-matching"
difficulty: "Hard"
category: "Algorithms"
tags: ["greedy","recursion","string","dynamic-programming"]
ac_rate: 35.018107327727265
likes: 1278
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/wildcard-matching/"
leetcode_com_url: "https://leetcode.com/problems/wildcard-matching/"
---

# 44. 通配符匹配 / Wildcard Matching

## 中文题目

给你一个输入字符串 (`s`) 和一个字符模式 (`p`) ，请你实现一个支持 `'?'` 和 `'*'` 匹配规则的通配符匹配：

- `'?'` 可以匹配任何单个字符。
- `'*'` 可以匹配任意字符序列（包括空字符序列）。

判定匹配成功的充要条件是：字符模式必须能够 **完全匹配** 输入字符串（而不是部分匹配）。

**示例 1：**

```
输入：s = "aa", p = "a"
输出：false
解释："a" 无法匹配 "aa" 整个字符串。
```

**示例 2：**

```
输入：s = "aa", p = "*"
输出：true
解释：'*' 可以匹配任意字符串。
```

**示例 3：**

```
输入：s = "cb", p = "?a"
输出：false
解释：'?' 可以匹配 'c', 但第二个 'a' 无法匹配 'b'。
```

**提示：**

- `0 <= s.length, p.length <= 2000`
- `s` 仅由小写英文字母组成
- `p` 仅由小写英文字母、`'?'` 或 `'*'` 组成

## English Statement

Given an input string (`s`) and a pattern (`p`), implement wildcard pattern matching with support for `'?'` and `'*'` where:

- `'?'` Matches any single character.
- `'*'` Matches any sequence of characters (including the empty sequence).

The matching should cover the **entire** input string (not partial).

**Example 1:**

```
Input: s = "aa", p = "a"
Output: false
Explanation: "a" does not match the entire string "aa".
```

**Example 2:**

```
Input: s = "aa", p = "*"
Output: true
Explanation: '*' matches any sequence.
```

**Example 3:**

```
Input: s = "cb", p = "?a"
Output: false
Explanation: '?' matches 'c', but the second letter is 'a', which does not match 'b'.
```

**Constraints:**

- `0 <= s.length, p.length <= 2000`
- `s` contains only lowercase English letters.
- `p` contains only lowercase English letters, `'?'` or `'*'`.

## Hints

_No hints available._

## Similar Questions

- [正则表达式匹配](https://leetcode.cn/problems/regular-expression-matching/) (Hard)
- [子字符串匹配模式](https://leetcode.cn/problems/substring-matching-pattern/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool isMatch(string s, string p) {
        
    }
};
```
