---
id: "1044"
slug: "longest-duplicate-substring"
difficulty: "Hard"
category: "Algorithms"
tags: ["string","binary-search","suffix-array","suffix-tree","sliding-window","hash-function","rolling-hash","boyer-moore-string-search-algorithm","z-algorithm","suffix-automaton"]
ac_rate: 35.44429181501313
likes: 442
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/longest-duplicate-substring/"
leetcode_com_url: "https://leetcode.com/problems/longest-duplicate-substring/"
---

# 1044. 最长重复子串 / Longest Duplicate Substring

## 中文题目

给你一个字符串 `s` ，考虑其所有 *重复子串* ：即 `s` 的（连续）子串，在 `s` 中出现 2 次或更多次。这些出现之间可能存在重叠。

返回 **任意一个** 可能具有最长长度的重复子串。如果 `s` 不含重复子串，那么答案为 `""` 。

**示例 1：**

```
输入：s = "banana"
输出："ana"
```

**示例 2：**

```
输入：s = "abcd"
输出：""
```

**提示：**

- `2 <= s.length <= 3 * 104`
- `s` 由小写英文字母组成

## English Statement

Given a string `s`, consider all *duplicated substrings*: (contiguous) substrings of s that occur 2 or more times. The occurrences may overlap.

Return **any** duplicated substring that has the longest possible length. If `s` does not have a duplicated substring, the answer is `""`.

**Example 1:**

```
Input: s = "banana"
Output: "ana"
```

**Example 2:**

```
Input: s = "abcd"
Output: ""
```

**Constraints:**

- `2 <= s.length <= 3 * 104`
- `s` consists of lowercase English letters.

## Hints

- Binary search for the length of the answer. (If there's an answer of length 10, then there are answers of length 9, 8, 7, ...)
- To check whether an answer of length K exists, we can use Rabin-Karp 's algorithm.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def longestDupSubstring(self, s: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string longestDupSubstring(string s) {
        
    }
};
```
