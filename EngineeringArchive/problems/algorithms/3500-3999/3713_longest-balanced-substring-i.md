---
id: "3713"
slug: "longest-balanced-substring-i"
difficulty: "Medium"
category: "Algorithms"
tags: ["hash-table","string","counting","enumeration"]
ac_rate: 68.1356898517674
likes: 21
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/longest-balanced-substring-i/"
leetcode_com_url: "https://leetcode.com/problems/longest-balanced-substring-i/"
---

# 3713. 最长的平衡子串 I / Longest Balanced Substring I

## 中文题目

给你一个由小写英文字母组成的字符串 `s`。

如果一个 **子串** 中所有 **不同** 字符出现的次数都 **相同** ，则称该子串为 **平衡** 子串。

请返回 `s` 的 **最长平衡子串** 的 **长度** 。

**子串** 是字符串中连续的、**非空** 的字符序列。

**示例 1：**

**输入：** s = "abbac"

**输出：** 4

**解释：**

最长的平衡子串是 `"abba"`，因为不同字符 `'a'` 和 `'b'` 都恰好出现了 2 次。

**示例 2：**

**输入：** s = "zzabccy"

**输出：** 4

**解释：**

最长的平衡子串是 `"zabc"`，因为不同字符 `'z'`、`'a'`、`'b'` 和 `'c'` 都恰好出现了 1 次。

**示例 3：**

**输入：** s = "aba"

**输出：** 2

**解释：**

最长的平衡子串之一是 `"ab"`，因为不同字符 `'a'` 和 `'b'` 都恰好出现了 1 次。另一个最长的平衡子串是 `"ba"`。

**提示：**

- `1 <= s.length <= 1000`
- `s` 仅由小写英文字母组成。

## English Statement

You are given a string `s` consisting of lowercase English letters.

A **substring** of `s` is called **balanced** if all **distinct** characters in the **substring** appear the **same** number of times.

Return the **length** of the **longest balanced substring** of `s`.

**Example 1:**

**Input:** s = "abbac"

**Output:** 4

**Explanation:**

The longest balanced substring is `"abba"` because both distinct characters `'a'` and `'b'` each appear exactly 2 times.

**Example 2:**

**Input:** s = "zzabccy"

**Output:** 4

**Explanation:**

The longest balanced substring is `"zabc"` because the distinct characters `'z'`, `'a'`, `'b'`, and `'c'` each appear exactly 1 time.​​​​​​​

**Example 3:**

**Input:** s = "aba"

**Output:** 2

**Explanation:**

**​​​​​​​**One of the longest balanced substrings is `"ab"` because both distinct characters `'a'` and `'b'` each appear exactly 1 time. Another longest balanced substring is `"ba"`.

**Constraints:**

- `1 <= s.length <= 1000`
- `s` consists of lowercase English letters.

## Hints

- Use bruteforce over all substrings

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def longestBalanced(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int longestBalanced(string s) {
        
    }
};
```
