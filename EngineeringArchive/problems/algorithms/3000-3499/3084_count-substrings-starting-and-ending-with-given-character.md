---
id: "3084"
slug: "count-substrings-starting-and-ending-with-given-character"
difficulty: "Medium"
category: "Algorithms"
tags: ["math","string","counting"]
ac_rate: 54.10800325386396
likes: 10
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-substrings-starting-and-ending-with-given-character/"
leetcode_com_url: "https://leetcode.com/problems/count-substrings-starting-and-ending-with-given-character/"
---

# 3084. 统计以给定字符开头和结尾的子字符串总数 / Count Substrings Starting and Ending with Given Character

## 中文题目

给你一个字符串 `s` 和一个字符 ` c  `。返回在字符串 `s` 中并且以 `c` 字符开头和结尾的非空子字符串的总数。

**示例 1：**

**输入：**s = "abada", c = "a"

**输出：**6

**解释：**以 `"a"` 开头和结尾的子字符串有： `"abada"`、`"abada"`、`"abada"`、`"abada"`、`"abada"`、`"abada"`。

**示例 2：**

**输入：**s = "zzz", c = "z"

**输出：**6

**解释：**字符串 `s` 中总共有 `6` 个子字符串，并且它们都以 `"z"` 开头和结尾。

**提示：**

- `1 <= s.length <= 105`
- `s` 和 `c` 均由小写英文字母组成。

## English Statement

You are given a string `s` and a character `c`. Return *the total number of substrings of* `s` *that start and end with* `c`*.*

**Example 1:**

**Input:** s = "abada", c = "a"

**Output:** 6

**Explanation:** Substrings starting and ending with `"a"` are: `"abada"`, `"abada"`, `"abada"`, `"abada"`, `"abada"`, `"abada"`.

**Example 2:**

**Input:** s = "zzz", c = "z"

**Output:** 6

**Explanation:** There are a total of `6` substrings in `s` and all start and end with `"z"`.

**Constraints:**

- `1 <= s.length <= 105`
- `s` and `c` consist only of lowercase English letters.

## Hints

- Count the number of characters `'c'` in string `s`, let’s call it `m`.
- We can select `2` numbers `i` and `j` such that `i <= j` are the start and end indices of substring. Note that `i` and `j` can be the same.
- The answer is `m * (m + 1) / 2`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countSubstrings(self, s: str, c: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long countSubstrings(string s, char c) {
        
    }
};
```
