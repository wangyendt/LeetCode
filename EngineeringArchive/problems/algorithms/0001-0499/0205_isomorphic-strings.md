---
id: "205"
slug: "isomorphic-strings"
difficulty: "Easy"
category: "Algorithms"
tags: ["hash-table","string"]
ac_rate: 50.624636532836355
likes: 843
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/isomorphic-strings/"
leetcode_com_url: "https://leetcode.com/problems/isomorphic-strings/"
---

# 205. 同构字符串 / Isomorphic Strings

## 中文题目

给定两个字符串 `s` 和 `t` ，判断它们是否是同构的。

如果 `s` 中的字符可以按某种映射关系替换得到 `t` ，那么这两个字符串是同构的。

每个出现的字符都应当映射到另一个字符，同时不改变字符的顺序。不同字符不能映射到同一个字符上，相同字符只能映射到同一个字符上，字符可以映射到自己本身。

**示例 1：**

**输入：**s = "egg", t = "add"

**输出：**true

**解释：**

字符串 `s` 和 `t` 可以通过以下方式变得相同：

- 将 `'e'` 映射为 `'a'`。
- 将 `'g'` 映射为 `'d'`。

**示例 2：**

**输入：**s = "f11", t = "b23"

**输出：**false

**解释：**

字符串 `s` 和 `t` 无法变得相同，因为 `'1'` 需要同时映射到 `'2'` 和 `'3'`。

**示例 3：**

**输入：**s = "paper", t = "title"

**输出：**true

**提示：**

- `1 <= s.length <= 5 * 104`
- `t.length == s.length`
- `s` 和 `t` 由任意有效的 ASCII 字符组成

## English Statement

Given two strings `s` and `t`, *determine if they are isomorphic*.

Two strings `s` and `t` are isomorphic if the characters in `s` can be replaced to get `t`.

All occurrences of a character must be replaced with another character while preserving the order of characters. No two characters may map to the same character, but a character may map to itself.

**Example 1:**

**Input:** s = "egg", t = "add"

**Output:** true

**Explanation:**

The strings `s` and `t` can be made identical by:

- Mapping `'e'` to `'a'`.
- Mapping `'g'` to `'d'`.

**Example 2:**

**Input:** s = "f11", t = "b23"

**Output:** false

**Explanation:**

The strings `s` and `t` can not be made identical as `'1'` needs to be mapped to both `'2'` and `'3'`.

**Example 3:**

**Input:** s = "paper", t = "title"

**Output:** true

**Constraints:**

- `1 <= s.length <= 5 * 104`
- `t.length == s.length`
- `s` and `t` consist of any valid ascii character.

## Hints

_No hints available._

## Similar Questions

- [单词规律](https://leetcode.cn/problems/word-pattern/) (Easy)
- [查找和替换模式](https://leetcode.cn/problems/find-and-replace-pattern/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool isIsomorphic(string s, string t) {
        
    }
};
```
