---
id: "28"
slug: "find-the-index-of-the-first-occurrence-in-a-string"
difficulty: "Easy"
category: "Algorithms"
tags: ["two-pointers","string","string-matching","knuth-morris-pratt-algorithm","boyer-moore-string-search-algorithm","z-algorithm"]
ac_rate: 45.58196653885773
likes: 2633
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/find-the-index-of-the-first-occurrence-in-a-string/"
leetcode_com_url: "https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/"
---

# 28. 找出字符串中第一个匹配项的下标 / Find the Index of the First Occurrence in a String

## 中文题目

给你两个字符串 `haystack` 和 `needle` ，请你在 `haystack` 字符串中找出 `needle` 字符串的第一个匹配项的下标（下标从 0 开始）。如果 `needle` 不是 `haystack` 的一部分，则返回 `-1` 。

**示例 1：**

```
输入：haystack = "sadbutsad", needle = "sad"
输出：0
解释："sad" 在下标 0 和 6 处匹配。
第一个匹配项的下标是 0 ，所以返回 0 。
```

**示例 2：**

```
输入：haystack = "leetcode", needle = "leeto"
输出：-1
解释："leeto" 没有在 "leetcode" 中出现，所以返回 -1 。
```

**提示：**

- `1 <= haystack.length, needle.length <= 104`
- `haystack` 和 `needle` 仅由小写英文字符组成

## English Statement

Given two strings `needle` and `haystack`, return the index of the first occurrence of `needle` in `haystack`, or `-1` if `needle` is not part of `haystack`.

**Example 1:**

```
Input: haystack = "sadbutsad", needle = "sad"
Output: 0
Explanation: "sad" occurs at index 0 and 6.
The first occurrence is at index 0, so we return 0.
```

**Example 2:**

```
Input: haystack = "leetcode", needle = "leeto"
Output: -1
Explanation: "leeto" did not occur in "leetcode", so we return -1.
```

**Constraints:**

- `1 <= haystack.length, needle.length <= 104`
- `haystack` and `needle` consist of only lowercase English characters.

## Hints

_No hints available._

## Similar Questions

- [最短回文串](https://leetcode.cn/problems/shortest-palindrome/) (Hard)
- [重复的子字符串](https://leetcode.cn/problems/repeated-substring-pattern/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int strStr(string haystack, string needle) {
        
    }
};
```
