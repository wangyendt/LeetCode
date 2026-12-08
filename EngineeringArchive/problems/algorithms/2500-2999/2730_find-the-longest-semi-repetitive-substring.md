---
id: "2730"
slug: "find-the-longest-semi-repetitive-substring"
difficulty: "Medium"
category: "Algorithms"
tags: ["string","sliding-window"]
ac_rate: 51.888931838680584
likes: 71
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/find-the-longest-semi-repetitive-substring/"
leetcode_com_url: "https://leetcode.com/problems/find-the-longest-semi-repetitive-substring/"
---

# 2730. 找到最长的半重复子字符串 / Find the Longest Semi-Repetitive Substring

## 中文题目

给你一个下标从 **0** 开始的字符串 `s` ，这个字符串只包含 `0` 到 `9` 的数字字符。

如果一个字符串 `t` 中至多有一对相邻字符是相等的，那么称这个字符串 `t` 是 **半重复的** 。例如，`"0010"` 、`"002020"` 、`"0123"` 、`"2002"` 和 `"54944"` 是半重复字符串，而 `"00101022"` （相邻的相同数字对是 00 和 22）和 `"1101234883"` （相邻的相同数字对是 11 和 88）不是半重复字符串。

请你返回 `s` 中最长 **半重复** 子字符串 的长度。

**示例 1：**

**输入：**s = "52233"

**输出：**4

**解释：**

最长的半重复子字符串是 "5223"。整个字符串 "52233" 有两个相邻的相同数字对 22 和 33，但最多只能选取一个。

**示例 2：**

**输入：**s = "5494"

**输出：**4

**解释：**

`s` 是一个半重复字符串。

**示例 3：**

**输入：**s = "1111111"

**输出：**2

**解释：**

最长的半重复子字符串是 "11"。子字符串 "111" 有两个相邻的相同数字对，但最多允许选取一个。

**提示：**

- `1 <= s.length <= 50`
- `'0' <= s[i] <= '9'`

## English Statement

You are given a digit string `s` that consists of digits from 0 to 9.

A string is called **semi-repetitive** if there is **at most** one adjacent pair of the same digit. For example, `"0010"`, `"002020"`, `"0123"`, `"2002"`, and `"54944"` are semi-repetitive while the following are not: `"00101022"` (adjacent same digit pairs are 00 and 22), and `"1101234883"` (adjacent same digit pairs are 11 and 88).

Return the length of the **longest semi-repetitive substring** of `s`.

**Example 1:**

**Input:** s = "52233"

**Output:** 4

**Explanation:**

The longest semi-repetitive substring is "5223". Picking the whole string "52233" has two adjacent same digit pairs 22 and 33, but at most one is allowed.

**Example 2:**

**Input:** s = "5494"

**Output:** 4

**Explanation:**

`s` is a semi-repetitive string.

**Example 3:**

**Input:** s = "1111111"

**Output:** 2

**Explanation:**

The longest semi-repetitive substring is "11". Picking the substring "111" has two adjacent same digit pairs, but at most one is allowed.

**Constraints:**

- `1 <= s.length <= 50`
- `'0' <= s[i] <= '9'`

## Hints

- Since n is small, we can just check every substring, and if the substring is semi-repetitive, maximize the answer with its length.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def longestSemiRepetitiveSubstring(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int longestSemiRepetitiveSubstring(string s) {
        
    }
};
```
