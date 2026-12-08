---
id: "1392"
slug: "longest-happy-prefix"
difficulty: "Hard"
category: "Algorithms"
tags: ["string","string-matching","hash-function","rolling-hash","knuth-morris-pratt-algorithm","z-algorithm"]
ac_rate: 48.423931920805835
likes: 140
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/longest-happy-prefix/"
leetcode_com_url: "https://leetcode.com/problems/longest-happy-prefix/"
---

# 1392. 最长快乐前缀 / Longest Happy Prefix

## 中文题目

**「快乐前缀」** 是在原字符串中既是 **非空** 前缀也是后缀（不包括原字符串自身）的字符串。

给你一个字符串 `s`，请你返回它的 **最长快乐前缀**。如果不存在满足题意的前缀，则返回一个空字符串 `""` 。

**示例 1：**

```
输入：s = "level"
输出："l"
解释：不包括 s 自己，一共有 4 个前缀（"l", "le", "lev", "leve"）和 4 个后缀（"l", "el", "vel", "evel"）。最长的既是前缀也是后缀的字符串是 "l" 。
```

**示例 2：**

```
输入：s = "ababab"
输出："abab"
解释："abab" 是最长的既是前缀也是后缀的字符串。题目允许前后缀在原字符串中重叠。
```

**提示：**

- `1 <= s.length <= 105`
- `s` 只含有小写英文字母

## English Statement

A string is called a **happy prefix** if it is a **non-empty** prefix which is also a suffix (excluding itself).

Given a string `s`, return *the **longest happy prefix** of* `s`. Return an empty string `""` if no such prefix exists.

**Example 1:**

```
Input: s = "level"
Output: "l"
Explanation: s contains 4 prefix excluding itself ("l", "le", "lev", "leve"), and suffix ("l", "el", "vel", "evel"). The largest prefix which is also suffix is given by "l".
```

**Example 2:**

```
Input: s = "ababab"
Output: "abab"
Explanation: "abab" is the largest prefix which is also suffix. They can overlap in the original string.
```

**Constraints:**

- `1 <= s.length <= 105`
- `s` contains only lowercase English letters.

## Hints

- Use Longest Prefix Suffix (KMP-table) or String Hashing.

## Similar Questions

- [构造字符串的总得分和](https://leetcode.cn/problems/sum-of-scores-of-built-strings/) (Hard)
- [对字母串可执行的最大删除数](https://leetcode.cn/problems/maximum-deletions-on-a-string/) (Hard)
- [将单词恢复初始状态所需的最短时间 II](https://leetcode.cn/problems/minimum-time-to-revert-word-to-initial-state-ii/) (Hard)
- [将单词恢复初始状态所需的最短时间 I](https://leetcode.cn/problems/minimum-time-to-revert-word-to-initial-state-i/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def longestPrefix(self, s: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string longestPrefix(string s) {
        
    }
};
```
