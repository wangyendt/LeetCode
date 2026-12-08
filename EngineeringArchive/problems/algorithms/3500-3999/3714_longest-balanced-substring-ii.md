---
id: "3714"
slug: "longest-balanced-substring-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["hash-table","string","prefix-sum"]
ac_rate: 45.377831010452965
likes: 39
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/longest-balanced-substring-ii/"
leetcode_com_url: "https://leetcode.com/problems/longest-balanced-substring-ii/"
---

# 3714. 最长的平衡子串 II / Longest Balanced Substring II

## 中文题目

给你一个只包含字符 `'a'`、`'b'` 和 `'c'` 的字符串 `s`。

如果一个 **子串** 中所有 **不同** 字符出现的次数都 **相同**，则称该子串为 **平衡** 子串。

请返回 `s` 的 **最长平衡子串** 的 **长度** 。

**子串** 是字符串中连续的、**非空** 的字符序列。

**示例 1：**

**输入：** s = "abbac"

**输出：** 4

**解释：**

最长的平衡子串是 `"abba"`，因为不同字符 `'a'` 和 `'b'` 都恰好出现了 2 次。

**示例 2：**

**输入：** s = "aabcc"

**输出：** 3

**解释：**

最长的平衡子串是 `"abc"`，因为不同字符 `'a'`、`'b'` 和 `'c'` 都恰好出现了 1 次。

**示例 3：**

**输入：** s = "aba"

**输出：** 2

**解释：**

最长的平衡子串之一是 `"ab"`，因为不同字符 `'a'` 和 `'b'` 都恰好出现了 1 次。另一个最长的平衡子串是 `"ba"`。

**提示：**

- `1 <= s.length <= 105`
- `s` 仅包含字符 `'a'`、`'b'` 和 `'c'`。

## English Statement

You are given a string `s` consisting only of the characters `'a'`, `'b'`, and `'c'`.

A **substring** of `s` is called **balanced** if all **distinct** characters in the **substring** appear the **same** number of times.

Return the **length of the longest balanced substring** of `s`.

**Example 1:**

**Input:** s = "abbac"

**Output:** 4

**Explanation:**

The longest balanced substring is `"abba"` because both distinct characters `'a'` and `'b'` each appear exactly 2 times.

**Example 2:**

**Input:** s = "aabcc"

**Output:** 3

**Explanation:**

The longest balanced substring is `"abc"` because all distinct characters `'a'`, `'b'` and `'c'` each appear exactly 1 time.

**Example 3:**

**Input:** s = "aba"

**Output:** 2

**Explanation:**

One of the longest balanced substrings is `"ab"` because both distinct characters `'a'` and `'b'` each appear exactly 1 time. Another longest balanced substring is `"ba"`.

**Constraints:**

- `1 <= s.length <= 105`
- `s` contains only the characters `'a'`, `'b'`, and `'c'`.

## Hints

- Solve for three cases: all-equal characters, exactly two distinct characters, and all three characters present. Treat each case separately and take the maximum length.
- Case 1: single character: the longest balanced substring is the longest run of the same character; report its length.
- Case 2: two distinct characters: reduce to that pair (ignore the third character) and use prefix differences of their counts; equal counts between two indices mean the substring between them is balanced for those two chars.
- Case 3: all three characters: use prefix counts and hash the pair `(count_b - count_a, count_c - count_a)` for each prefix; if the same pair appears at two indices the substring between them has equal counts for a, b, and c. Store earliest index per pair to get maximal length.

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
