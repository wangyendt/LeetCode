---
id: "290"
slug: "word-pattern"
difficulty: "Easy"
category: "Algorithms"
tags: ["hash-table","string"]
ac_rate: 45.800805730356885
likes: 755
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/word-pattern/"
leetcode_com_url: "https://leetcode.com/problems/word-pattern/"
---

# 290. 单词规律 / Word Pattern

## 中文题目

给定一种规律 `pattern` 和一个字符串 `s` ，判断 `s` 是否遵循相同的规律。

这里的 **遵循** 指完全匹配，例如， `pattern` 里的每个字母和字符串 `s` 中的每个非空单词之间存在着双向连接的对应规律。具体来说：

- `pattern` 中的每个字母都 **恰好** 映射到 `s` 中的一个唯一单词。
- `s` 中的每个唯一单词都 **恰好** 映射到 `pattern` 中的一个字母。
- 没有两个字母映射到同一个单词，也没有两个单词映射到同一个字母。

**示例1:**

```
输入: pattern = "abba", s = "dog cat cat dog"
输出: true
```

**示例 2:**

```
输入:pattern = "abba", s = "dog cat cat fish"
输出: false
```

**示例 3:**

```
输入: pattern = "aaaa", s = "dog cat cat dog"
输出: false
```

**提示:**

- `1 <= pattern.length <= 300`
- `pattern` 只包含小写英文字母
- `1 <= s.length <= 3000`
- `s` 只包含小写英文字母和 `' '`
- `s` **不包含** 任何前导或尾随对空格
- `s` 中每个单词都被 **单个空格** 分隔

## English Statement

Given a `pattern` and a string `s`, find if `s` follows the same pattern.

Here **follow** means a full match, such that there is a bijection between a letter in `pattern` and a **non-empty** word in `s`. Specifically:

- Each letter in `pattern` maps to **exactly** one unique word in `s`.
- Each unique word in `s` maps to **exactly** one letter in `pattern`.
- No two letters map to the same word, and no two words map to the same letter.

**Example 1:**

**Input:** pattern = "abba", s = "dog cat cat dog"

**Output:** true

**Explanation:**

The bijection can be established as:

- `'a'` maps to `"dog"`.
- `'b'` maps to `"cat"`.

**Example 2:**

**Input:** pattern = "abba", s = "dog cat cat fish"

**Output:** false

**Example 3:**

**Input:** pattern = "aaaa", s = "dog cat cat dog"

**Output:** false

**Constraints:**

- `1 <= pattern.length <= 300`
- `pattern` contains only lower-case English letters.
- `1 <= s.length <= 3000`
- `s` contains only lowercase English letters and spaces `' '`.
- `s` **does not contain** any leading or trailing spaces.
- All the words in `s` are separated by a **single space**.

## Hints

_No hints available._

## Similar Questions

- [同构字符串](https://leetcode.cn/problems/isomorphic-strings/) (Easy)
- [单词规律 II](https://leetcode.cn/problems/word-pattern-ii/) (Medium)
- [查找和替换模式](https://leetcode.cn/problems/find-and-replace-pattern/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool wordPattern(string pattern, string s) {
        
    }
};
```
