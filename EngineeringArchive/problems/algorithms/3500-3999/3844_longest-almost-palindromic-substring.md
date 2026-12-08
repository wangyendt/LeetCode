---
id: "3844"
slug: "longest-almost-palindromic-substring"
difficulty: "Medium"
category: "Algorithms"
tags: ["two-pointers","string","dynamic-programming"]
ac_rate: 38.19594302977989
likes: 9
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/longest-almost-palindromic-substring/"
leetcode_com_url: "https://leetcode.com/problems/longest-almost-palindromic-substring/"
---

# 3844. 最长的准回文子字符串 / Longest Almost-Palindromic Substring

## 中文题目

给你一个由小写英文字母组成的字符串 `s`。

如果一个子字符串在删除 **恰好** 一个字符后变成回文字符串，那么这个子字符串就是 **准回文串**（**almost-palindromic**）。

返回一个整数，表示字符串 `s` 中最长的 **准回文串** 的长度。

子字符串是字符串中任意连续的、**非空** 字符序列。

回文串是一个 **非空** 字符串，正着读和反着读都相同。

**示例 1：**

**输入：** s = "abca"

**输出：** 4

**解释：**

选择子字符串 `"abca"`。

- 删除 `"abca"` 中的 `c`。
- 字符串变为 `"aba"`，它是一个回文串。
- 因此，`"abca"` 是准回文串。

**示例 2：**

**输入：** s = "abba"

**输出：** 4

**解释：**

选择子字符串 `"abba"`。

- 删除 `"abba"` 中的 `b`。
- 字符串变为 `"aba"`，它是一个回文串。
- 因此，`"abba"` 是准回文串。

**示例 3：**

**输入：** s = "zzabba"

**输出：** 5

**解释：**

选择子字符串 `"zzabba"`。

- 删除 `"zabba"` 中的 `z`。
- 字符串变为 `"abba"`，它是一个回文串。
- 因此，`"zabba"` 是准回文串。

**提示：**

- `2 <= s.length <= 2500`
- `s` 仅由小写英文字母组成。

## English Statement

You are given a string `s` consisting of lowercase English letters.

A substring is **almost-palindromic** if it becomes a palindrome after removing **exactly** one character from it.

Return an integer denoting the length of the **longest** **almost-palindromic** substring in `s`.

**Example 1:**

**Input:** s = "abca"

**Output:** 4

**Explanation:**

Choose the substring `"abca"`.

- Remove `"abca"`.
- The string becomes `"aba"`, which is a palindrome.
- Therefore, `"abca"` is almost-palindromic.

**Example 2:**

**Input:** s = "abba"

**Output:** 4

**Explanation:**

Choose the substring `"abba"`.

- Remove `"abba"`.
- The string becomes `"aba"`, which is a palindrome.
- Therefore, `"abba"` is almost-palindromic.

**Example 3:**

**Input:** s = "zzabba"

**Output:** 5

**Explanation:**

Choose the substring `"zzabba"`.

- Remove `"zabba"`.
- The string becomes `"abba"`, which is a palindrome.
- Therefore, `"zabba"` is almost-palindromic.

**Constraints:**

- `2 <= s.length <= 2500`
- `s` consists of only lowercase English letters.

## Hints

- Solve greedily
- Fix the center (consider both odd and even centers) and expand outwards
- On the first mismatch, try skipping the left character and continue expanding, and also try skipping the right character; take the longer result
- Track the maximum length found across all centers

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def almostPalindromic(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int almostPalindromic(string s) {
        
    }
};
```
