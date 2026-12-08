---
id: "459"
slug: "repeated-substring-pattern"
difficulty: "Easy"
category: "Algorithms"
tags: ["string","string-matching","knuth-morris-pratt-algorithm","z-algorithm"]
ac_rate: 52.56534491672274
likes: 1419
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/repeated-substring-pattern/"
leetcode_com_url: "https://leetcode.com/problems/repeated-substring-pattern/"
---

# 459. 重复的子字符串 / Repeated Substring Pattern

## 中文题目

给定一个非空的字符串 `s` ，检查是否可以通过由它的一个子串重复多次构成。

**示例 1:**

```
输入: s = "abab"
输出: true
解释: 可由子串 "ab" 重复两次构成。
```

**示例 2:**

```
输入: s = "aba"
输出: false
```

**示例 3:**

```
输入: s = "abcabcabcabc"
输出: true
解释: 可由子串 "abc" 重复四次构成。 (或子串 "abcabc" 重复两次构成。)
```

**提示：**

- `1 <= s.length <= 104`
- `s` 由小写英文字母组成

## English Statement

Given a string `s`, check if it can be constructed by taking a substring of it and appending multiple copies of the substring together.

**Example 1:**

```
Input: s = "abab"
Output: true
Explanation: It is the substring "ab" twice.
```

**Example 2:**

```
Input: s = "aba"
Output: false
```

**Example 3:**

```
Input: s = "abcabcabcabc"
Output: true
Explanation: It is the substring "abc" four times or the substring "abcabc" twice.
```

**Constraints:**

- `1 <= s.length <= 104`
- `s` consists of lowercase English letters.

## Hints

_No hints available._

## Similar Questions

- [找出字符串中第一个匹配项的下标](https://leetcode.cn/problems/find-the-index-of-the-first-occurrence-in-a-string/) (Easy)
- [重复叠加字符串匹配](https://leetcode.cn/problems/repeated-string-match/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def repeatedSubstringPattern(self, s: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool repeatedSubstringPattern(string s) {
        
    }
};
```
