---
id: "1309"
slug: "decrypt-string-from-alphabet-to-integer-mapping"
difficulty: "Easy"
category: "Algorithms"
tags: ["string"]
ac_rate: 77.00996527934346
likes: 90
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/decrypt-string-from-alphabet-to-integer-mapping/"
leetcode_com_url: "https://leetcode.com/problems/decrypt-string-from-alphabet-to-integer-mapping/"
---

# 1309. 解码字母到整数映射 / Decrypt String from Alphabet to Integer Mapping

## 中文题目

给你一个字符串 `s`，它由数字（`'0'` - `'9'`）和 `'#'` 组成。我们希望按下述规则将 `s` 映射为一些小写英文字符：

- 字符（`'a'` - `'i'`）分别用（`'1'` - `'9'`）表示。
- 字符（`'j'` - `'z'`）分别用（`'10#'` - `'26#'`）表示。

返回映射之后形成的新字符串。

题目数据保证映射始终唯一。

**示例 1：**

```
输入：s = "10#11#12"
输出："jkab"
解释："j" -> "10#" , "k" -> "11#" , "a" -> "1" , "b" -> "2".
```

**示例 2：**

```
输入：s = "1326#"
输出："acz"
```

**提示：**

- `1 <= s.length <= 1000`
- `s[i]` 只包含数字（`'0'`-`'9'`）和 `'#'` 字符。
- `s` 是映射始终存在的有效字符串。

## English Statement

You are given a string `s` formed by digits and `'#'`. We want to map `s` to English lowercase characters as follows:

- Characters (`'a'` to `'i'`) are represented by (`'1'` to `'9'`) respectively.
- Characters (`'j'` to `'z'`) are represented by (`'10#'` to `'26#'`) respectively.

Return *the string formed after mapping*.

The test cases are generated so that a unique mapping will always exist.

**Example 1:**

```
Input: s = "10#11#12"
Output: "jkab"
Explanation: "j" -> "10#" , "k" -> "11#" , "a" -> "1" , "b" -> "2".
```

**Example 2:**

```
Input: s = "1326#"
Output: "acz"
```

**Constraints:**

- `1 <= s.length <= 1000`
- `s` consists of digits and the `'#'` letter.
- `s` will be a valid string such that mapping is always possible.

## Hints

- Scan from right to left, in each step of the scanning check whether there is a trailing "#" 2 indexes away.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def freqAlphabets(self, s: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string freqAlphabets(string s) {
        
    }
};
```
