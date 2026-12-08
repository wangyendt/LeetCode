---
id: "1016"
slug: "binary-string-with-substrings-representing-1-to-n"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","hash-table","string","sliding-window"]
ac_rate: 63.31931638439875
likes: 150
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/binary-string-with-substrings-representing-1-to-n/"
leetcode_com_url: "https://leetcode.com/problems/binary-string-with-substrings-representing-1-to-n/"
---

# 1016. 子串能表示从 1 到 N 数字的二进制串 / Binary String With Substrings Representing 1 To N

## 中文题目

给定一个二进制字符串 `s` 和一个正整数 `n`，如果对于 `[1, n]` 范围内的每个整数，*其二进制表示都是 `s` 的 **子字符串** ，就返回 `true`，否则返回 `false`* 。

**子字符串** 是字符串中连续的字符序列。

**示例 1：**

```
输入：s = "0110", n = 3
输出：true
```

**示例 2：**

```
输入：s = "0110", n = 4
输出：false
```

**提示：**

- `1 <= s.length <= 1000`
- `s[i]` 不是 `'0'` 就是 `'1'`
- `1 <= n <= 109`

## English Statement

Given a binary string `s` and a positive integer `n`, return `true` *if the binary representation of all the integers in the range* `[1, n]` *are **substrings** of* `s`*, or* `false` *otherwise*.

A **substring** is a contiguous sequence of characters within a string.

**Example 1:**

```
Input: s = "0110", n = 3
Output: true
```

**Example 2:**

```
Input: s = "0110", n = 4
Output: false
```

**Constraints:**

- `1 <= s.length <= 1000`
- `s[i]` is either `'0'` or `'1'`.
- `1 <= n <= 109`

## Hints

- We only need to check substrings of length at most 30, because 10^9 has 30 bits.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def queryString(self, s: str, n: int) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool queryString(string s, int n) {
        
    }
};
```
