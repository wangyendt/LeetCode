---
id: "3083"
slug: "existence-of-a-substring-in-a-string-and-its-reverse"
difficulty: "Easy"
category: "Algorithms"
tags: ["hash-table","string"]
ac_rate: 76.23065724915081
likes: 29
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/existence-of-a-substring-in-a-string-and-its-reverse/"
leetcode_com_url: "https://leetcode.com/problems/existence-of-a-substring-in-a-string-and-its-reverse/"
---

# 3083. 字符串及其反转中是否存在同一子字符串 / Existence of a Substring in a String and Its Reverse

## 中文题目

给你一个字符串 `s` ，请你判断字符串 `s` 是否存在一个长度为 `2` 的子字符串，在 `s` 反转后的字符串中也出现。

如果存在这样的子字符串，返回 `true`；如果不存在，返回 `false` 。

**示例 1：**

**输入：**s = "leetcode"

**输出：**true

**解释：**子字符串 `"ee"` 的长度为 `2`，它也出现在 `reverse(s) == "edocteel"` 中。

**示例 2：**

**输入：**s = "abcba"

**输出：**true

**解释：**所有长度为 `2` 的子字符串 `"ab"`、`"bc"`、`"cb"`、`"ba"` 也都出现在 `reverse(s) == "abcba"` 中。

**示例 3：**

**输入：**s = "abcd"

**输出：**false

**解释：**字符串 `s` 中不存在满足「在其反转后的字符串中也出现」且长度为 `2` 的子字符串。

**提示：**

- `1 <= s.length <= 100`
- 字符串 `s` 仅由小写英文字母组成。

## English Statement

Given a string `s`, find any substring of length `2` which is also present in the reverse of `s`.

Return `true` *if such a substring exists, and* `false` *otherwise.*

**Example 1:**

**Input:** s = "leetcode"

**Output:** true

**Explanation:** Substring `"ee"` is of length `2` which is also present in `reverse(s) == "edocteel"`.

**Example 2:**

**Input:** s = "abcba"

**Output:** true

**Explanation:** All of the substrings of length `2` `"ab"`, `"bc"`, `"cb"`, `"ba"` are also present in `reverse(s) == "abcba"`.

**Example 3:**

**Input:** s = "abcd"

**Output:** false

**Explanation:** There is no substring of length `2` in `s`, which is also present in the reverse of `s`.

**Constraints:**

- `1 <= s.length <= 100`
- `s` consists only of lowercase English letters.

## Hints

- Make a new string by reversing the string `s`.
- For every substring of length `2` in `s`, check if there is a corresponding substring in the reverse of `s`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def isSubstringPresent(self, s: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool isSubstringPresent(string s) {
        
    }
};
```
