---
id: "3456"
slug: "find-special-substring-of-length-k"
difficulty: "Easy"
category: "Algorithms"
tags: ["string"]
ac_rate: 43.370397273286024
likes: 6
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-special-substring-of-length-k/"
leetcode_com_url: "https://leetcode.com/problems/find-special-substring-of-length-k/"
---

# 3456. 找出长度为 K 的特殊子字符串 / Find Special Substring of Length K

## 中文题目

给你一个字符串 `s` 和一个整数 `k`。

判断是否存在一个长度 **恰好** 为 `k` 的子字符串，该子字符串需要满足以下条件：

1. 该子字符串 **只包含一个唯一字符**（例如，`"aaa"` 或 `"bbb"`）。
2. 如果该子字符串的 **前面** 有字符，则该字符必须与子字符串中的字符不同。
3. 如果该子字符串的 **后面** 有字符，则该字符也必须与子字符串中的字符不同。

如果存在这样的子串，返回 `true`；否则，返回 `false`。

**子字符串** 是字符串中的连续、非空字符序列。

**示例 1：**

**输入：** s = "aaabaaa", k = 3

**输出：** true

**解释：**

子字符串 `s[4..6] == "aaa"` 满足条件：

- 长度为 3。
- 所有字符相同。
- 子串 `"aaa"` 前的字符是 `'b'`，与 `'a'` 不同。
- 子串 `"aaa"` 后没有字符。

**示例 2：**

**输入：** s = "abc", k = 2

**输出：** false

**解释：**

不存在长度为 2 、仅由一个唯一字符组成且满足所有条件的子字符串。

**提示：**

- `1 <= k <= s.length <= 100`
- `s` 仅由小写英文字母组成。

## English Statement

You are given a string `s` and an integer `k`.

Determine if there exists a substring of length **exactly** `k` in `s` that satisfies the following conditions:

1. The substring consists of **only one distinct character** (e.g., `"aaa"` or `"bbb"`).
2. If there is a character **immediately before** the substring, it must be different from the character in the substring.
3. If there is a character **immediately after** the substring, it must also be different from the character in the substring.

Return `true` if such a substring exists. Otherwise, return `false`.

**Example 1:**

**Input:** s = "aaabaaa", k = 3

**Output:** true

**Explanation:**

The substring `s[4..6] == "aaa"` satisfies the conditions.

- It has a length of 3.
- All characters are the same.
- The character before `"aaa"` is `'b'`, which is different from `'a'`.
- There is no character after `"aaa"`.

**Example 2:**

**Input:** s = "abc", k = 2

**Output:** false

**Explanation:**

There is no substring of length 2 that consists of one distinct character and satisfies the conditions.

**Constraints:**

- `1 <= k <= s.length <= 100`
- `s` consists of lowercase English letters only.

## Hints

- Return `true` if there is a sequence of consecutive characters of length `k`

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def hasSpecialSubstring(self, s: str, k: int) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool hasSpecialSubstring(string s, int k) {
        
    }
};
```
