---
id: "1143"
slug: "longest-common-subsequence"
difficulty: "Medium"
category: "Algorithms"
tags: ["string","dynamic-programming","longest-common-subsequence"]
ac_rate: 67.94668942604416
likes: 1973
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/longest-common-subsequence/"
leetcode_com_url: "https://leetcode.com/problems/longest-common-subsequence/"
---

# 1143. 最长公共子序列 / Longest Common Subsequence

## 中文题目

给定两个字符串 `text1` 和 `text2`，返回这两个字符串的最长 **公共子序列** 的长度。如果不存在 **公共子序列** ，返回 `0` 。

一个字符串的 **子序列** 是指这样一个新的字符串：它是由原字符串在不改变字符的相对顺序的情况下删除某些字符（也可以不删除任何字符）后组成的新字符串。

- 例如，`"ace"` 是 `"abcde"` 的子序列，但 `"aec"` 不是 `"abcde"` 的子序列。

两个字符串的 **公共子序列** 是这两个字符串所共同拥有的子序列。

**示例 1：**

```
输入：text1 = "abcde", text2 = "ace" 
输出：3  
解释：最长公共子序列是 "ace" ，它的长度为 3 。
```

**示例 2：**

```
输入：text1 = "abc", text2 = "abc"
输出：3
解释：最长公共子序列是 "abc" ，它的长度为 3 。
```

**示例 3：**

```
输入：text1 = "abc", text2 = "def"
输出：0
解释：两个字符串没有公共子序列，返回 0 。
```

**提示：**

- `1 <= text1.length, text2.length <= 1000`
- `text1` 和 `text2` 仅由小写英文字符组成。

## English Statement

Given two strings `text1` and `text2`, return *the length of their longest **common subsequence**.* If there is no **common subsequence**, return `0`.

A **subsequence** of a string is a new string generated from the original string with some characters (can be none) deleted without changing the relative order of the remaining characters.

- For example, `"ace"` is a subsequence of `"abcde"`.

A **common subsequence** of two strings is a subsequence that is common to both strings.

**Example 1:**

```
Input: text1 = "abcde", text2 = "ace" 
Output: 3  
Explanation: The longest common subsequence is "ace" and its length is 3.
```

**Example 2:**

```
Input: text1 = "abc", text2 = "abc"
Output: 3
Explanation: The longest common subsequence is "abc" and its length is 3.
```

**Example 3:**

```
Input: text1 = "abc", text2 = "def"
Output: 0
Explanation: There is no such common subsequence, so the result is 0.
```

**Constraints:**

- `1 <= text1.length, text2.length <= 1000`
- `text1` and `text2` consist of only lowercase English characters.

## Hints

- Try dynamic programming. DP\[i\]\[j\] represents the longest common subsequence of text1\[0 ... i\] & text2\[0 ... j\].
- DP\[i\]\[j\] = DP\[i - 1\]\[j - 1\] + 1 , if text1\[i\] == text2\[j\] DP\[i\]\[j\] = max(DP\[i - 1\]\[j\], DP\[i\]\[j - 1\]) , otherwise

## Similar Questions

- [最长回文子序列](https://leetcode.cn/problems/longest-palindromic-subsequence/) (Medium)
- [两个字符串的删除操作](https://leetcode.cn/problems/delete-operation-for-two-strings/) (Medium)
- [最短公共超序列](https://leetcode.cn/problems/shortest-common-supersequence/) (Hard)
- [字符串中最多数目的子序列](https://leetcode.cn/problems/maximize-number-of-subsequences-in-a-string/) (Medium)
- [最少得分子序列](https://leetcode.cn/problems/subsequence-with-the-minimum-score/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int longestCommonSubsequence(string text1, string text2) {
        
    }
};
```
