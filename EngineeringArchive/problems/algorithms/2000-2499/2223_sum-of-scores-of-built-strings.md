---
id: "2223"
slug: "sum-of-scores-of-built-strings"
difficulty: "Hard"
category: "Algorithms"
tags: ["string","binary-search","string-matching","suffix-array","hash-function","rolling-hash","knuth-morris-pratt-algorithm","z-algorithm"]
ac_rate: 47.384497899961815
likes: 57
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/sum-of-scores-of-built-strings/"
leetcode_com_url: "https://leetcode.com/problems/sum-of-scores-of-built-strings/"
---

# 2223. 构造字符串的总得分和 / Sum of Scores of Built Strings

## 中文题目

你需要从空字符串开始 **构造** 一个长度为 `n` 的字符串 `s` ，构造的过程为每次给当前字符串 **前面** 添加 **一个** 字符。构造过程中得到的所有字符串编号为 `1` 到 `n` ，其中长度为 `i` 的字符串编号为 `si` 。

- 比方说，`s = "abaca"` ，`s1 == "a"` ，`s2 == "ca"` ，`s3 == "aca"` 依次类推。

`si` 的 **得分** 为 `si` 和 `sn` 的 **最长公共前缀** 的长度（注意 `s == sn` ）。

给你最终的字符串 `s` ，请你返回每一个 `si` 的 **得分之和** 。

**示例 1：**

```
输入：s = "babab"
输出：9
解释：
s1 == "b" ，最长公共前缀是 "b" ，得分为 1 。
s2 == "ab" ，没有公共前缀，得分为 0 。
s3 == "bab" ，最长公共前缀为 "bab" ，得分为 3 。
s4 == "abab" ，没有公共前缀，得分为 0 。
s5 == "babab" ，最长公共前缀为 "babab" ，得分为 5 。
得分和为 1 + 0 + 3 + 0 + 5 = 9 ，所以我们返回 9 。
```

**示例 2 ：**

```
输入：s = "azbazbzaz"
输出：14
解释：
s2 == "az" ，最长公共前缀为 "az" ，得分为 2 。
s6 == "azbzaz" ，最长公共前缀为 "azb" ，得分为 3 。
s9 == "azbazbzaz" ，最长公共前缀为 "azbazbzaz" ，得分为 9 。
其他 si 得分均为 0 。
得分和为 2 + 3 + 9 = 14 ，所以我们返回 14 。
```

**提示：**

- `1 <= s.length <= 105`
- `s` 只包含小写英文字母。

## English Statement

You are **building** a string `s` of length `n` **one** character at a time, **prepending** each new character to the **front** of the string. The strings are labeled from `1` to `n`, where the string with length `i` is labeled `si`.

- For example, for `s = "abaca"`, `s1 == "a"`, `s2 == "ca"`, `s3 == "aca"`, etc.

The **score** of `si` is the length of the **longest common prefix** between `si` and `sn` (Note that `s == sn`).

Given the final string `s`, return *the **sum** of the **score** of every* `si`.

**Example 1:**

```
Input: s = "babab"
Output: 9
Explanation:
For s1 == "b", the longest common prefix is "b" which has a score of 1.
For s2 == "ab", there is no common prefix so the score is 0.
For s3 == "bab", the longest common prefix is "bab" which has a score of 3.
For s4 == "abab", there is no common prefix so the score is 0.
For s5 == "babab", the longest common prefix is "babab" which has a score of 5.
The sum of the scores is 1 + 0 + 3 + 0 + 5 = 9, so we return 9.
```

**Example 2:**

```
Input: s = "azbazbzaz"
Output: 14
Explanation: 
For s2 == "az", the longest common prefix is "az" which has a score of 2.
For s6 == "azbzaz", the longest common prefix is "azb" which has a score of 3.
For s9 == "azbazbzaz", the longest common prefix is "azbazbzaz" which has a score of 9.
For all other si, the score is 0.
The sum of the scores is 2 + 3 + 9 = 14, so we return 14.
```

**Constraints:**

- `1 <= s.length <= 105`
- `s` consists of lowercase English letters.

## Hints

- Each s\_i is a suffix of the string s, so consider algorithms that can determine the longest prefix that is also a suffix.
- Could you use the Z array from the Z algorithm to find the score of each s\_i?

## Similar Questions

- [最长快乐前缀](https://leetcode.cn/problems/longest-happy-prefix/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def sumScores(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long sumScores(string s) {
        
    }
};
```
