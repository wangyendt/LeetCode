---
id: "1092"
slug: "shortest-common-supersequence"
difficulty: "Hard"
category: "Algorithms"
tags: ["string","dynamic-programming","longest-common-subsequence"]
ac_rate: 55.5150469205048
likes: 304
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/shortest-common-supersequence/"
leetcode_com_url: "https://leetcode.com/problems/shortest-common-supersequence/"
---

# 1092. 最短公共超序列 / Shortest Common Supersequence 

## 中文题目

给你两个字符串 `str1` 和 `str2`，返回同时以 `str1` 和 `str2` 作为 **子序列** 的最短字符串。如果答案不止一个，则可以返回满足条件的 **任意一个** 答案。

如果从字符串 `t` 中删除一些字符（也可能不删除），可以得到字符串 `s` ，那么 `s` 就是 t 的一个子序列。

**示例 1：**

```
输入：str1 = "abac", str2 = "cab"
输出："cabac"
解释：
str1 = "abac" 是 "cabac" 的一个子串，因为我们可以删去 "cabac" 的第一个 "c"得到 "abac"。 
str2 = "cab" 是 "cabac" 的一个子串，因为我们可以删去 "cabac" 末尾的 "ac" 得到 "cab"。
最终我们给出的答案是满足上述属性的最短字符串。
```

**示例 2：**

```
输入：str1 = "aaaaaaaa", str2 = "aaaaaaaa"
输出："aaaaaaaa"
```

**提示：**

- `1 <= str1.length, str2.length <= 1000`
- `str1` 和 `str2` 都由小写英文字母组成。

## English Statement

Given two strings `str1` and `str2`, return *the shortest string that has both* `str1` *and* `str2` *as **subsequences***. If there are multiple valid strings, return **any** of them.

A string `s` is a **subsequence** of string `t` if deleting some number of characters from `t` (possibly `0`) results in the string `s`.

**Example 1:**

```
Input: str1 = "abac", str2 = "cab"
Output: "cabac"
Explanation: 
str1 = "abac" is a subsequence of "cabac" because we can delete the first "c".
str2 = "cab" is a subsequence of "cabac" because we can delete the last "ac".
The answer provided is the shortest such string that satisfies these properties.
```

**Example 2:**

```
Input: str1 = "aaaaaaaa", str2 = "aaaaaaaa"
Output: "aaaaaaaa"
```

**Constraints:**

- `1 <= str1.length, str2.length <= 1000`
- `str1` and `str2` consist of lowercase English letters.

## Hints

- We can find the length of the longest common subsequence between str1\[i:\] and str2\[j:\] (for all (i, j)) by using dynamic programming.
- We can use this information to recover the shortest common supersequence.

## Similar Questions

- [最长公共子序列](https://leetcode.cn/problems/longest-common-subsequence/) (Medium)
- [包含三个字符串的最短字符串](https://leetcode.cn/problems/shortest-string-that-contains-three-strings/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def shortestCommonSupersequence(self, str1: str, str2: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string shortestCommonSupersequence(string str1, string str2) {
        
    }
};
```
