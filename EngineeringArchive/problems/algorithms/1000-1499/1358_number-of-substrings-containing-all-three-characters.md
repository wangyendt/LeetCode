---
id: "1358"
slug: "number-of-substrings-containing-all-three-characters"
difficulty: "Medium"
category: "Algorithms"
tags: ["hash-table","string","sliding-window"]
ac_rate: 69.17170677304509
likes: 198
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/number-of-substrings-containing-all-three-characters/"
leetcode_com_url: "https://leetcode.com/problems/number-of-substrings-containing-all-three-characters/"
---

# 1358. 包含所有三种字符的子字符串数目 / Number of Substrings Containing All Three Characters

## 中文题目

给你一个字符串 `s` ，它只包含三种字符 a, b 和 c 。

请你返回 a，b 和 c 都 **至少** 出现过一次的子字符串数目。

**示例 1：**

```
输入：s = "abcabc"
输出：10
解释：包含 a，b 和 c 各至少一次的子字符串为 "abc", "abca", "abcab", "abcabc", "bca", "bcab", "bcabc", "cab", "cabc" 和 "abc" (相同字符串算多次)。
```

**示例 2：**

```
输入：s = "aaacb"
输出：3
解释：包含 a，b 和 c 各至少一次的子字符串为 "aaacb", "aacb" 和 "acb" 。
```

**示例 3：**

```
输入：s = "abc"
输出：1
```

**提示：**

- `3 <= s.length <= 5 x 104`
- `s` 只包含字符 `'a'`，`'b'` 和 `'c'` 。

## English Statement

Given a string `s` consisting only of characters *a*, *b* and *c*.

Return the number of substrings containing **at least** one occurrence of all these characters *a*, *b* and *c*.

**Example 1:**

```
Input: s = "abcabc"
Output: 10
Explanation: The substrings containing at least one occurrence of the characters a, b and c are "abc", "abca", "abcab", "abcabc", "bca", "bcab", "bcabc", "cab", "cabc" and "abc" (again). 
```

**Example 2:**

```
Input: s = "aaacb"
Output: 3
Explanation: The substrings containing at least one occurrence of the characters a, b and c are "aaacb", "aacb" and "acb". 
```

**Example 3:**

```
Input: s = "abc"
Output: 1
```

**Constraints:**

- `3 <= s.length <= 5 x 104`
- `s` only consists of `'a'`, `'b'` or `'c'` characters.

## Hints

- For each position we simply need to find the first occurrence of a/b/c on or after this position.
- So we can pre-compute three link-list of indices of each a, b, and c.

## Similar Questions

- [所有子字符串中的元音](https://leetcode.cn/problems/vowels-of-all-substrings/) (Medium)
- [统计完全子字符串](https://leetcode.cn/problems/count-complete-substrings/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def numberOfSubstrings(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numberOfSubstrings(string s) {
        
    }
};
```
