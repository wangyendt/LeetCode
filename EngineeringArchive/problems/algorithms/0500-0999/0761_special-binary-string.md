---
id: "761"
slug: "special-binary-string"
difficulty: "Hard"
category: "Algorithms"
tags: ["string","divide-and-conquer","sorting"]
ac_rate: 76.59547579931758
likes: 263
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/special-binary-string/"
leetcode_com_url: "https://leetcode.com/problems/special-binary-string/"
---

# 761. 特殊的二进制字符串 / Special Binary String

## 中文题目

**特殊的二进制字符串** 是具有以下两个性质的二进制序列：

- `0` 的数量与 `1` 的数量相等。
- 二进制序列的每一个前缀码中 `1` 的数量要大于等于 `0` 的数量。

给定一个特殊的二进制字符串 `s`。

一次移动操作包括选择字符串 `s` 中的两个连续的、非空的、特殊子串，并交换它们。两个字符串是连续的，如果第一个字符串的最后一个字符与第二个字符串的第一个字符的索引相差正好为 1。

返回在字符串上应用任意次操作后可能得到的字典序最大的字符串。

**示例 1:**

```
输入: S = "11011000"
输出: "11100100"
解释:
将子串 "10" （在 s[1] 出现） 和 "1100" （在 s[3] 出现）进行交换。
这是在进行若干次操作后按字典序排列最大的结果。
```

**示例 2：**

```
输入：s = "10"
输出："10"
```

**提示：**

- `1 <= s.length <= 50`
- `s[i]` 为 `'0'` 或 `'1'`。
- `s` 是一个特殊的二进制字符串。

## English Statement

**Special binary strings** are binary strings with the following two properties:

- The number of `0`'s is equal to the number of `1`'s.
- Every prefix of the binary string has at least as many `1`'s as `0`'s.

You are given a **special binary** string `s`.

A move consists of choosing two consecutive, non-empty, special substrings of `s`, and swapping them. Two strings are consecutive if the last character of the first string is exactly one index before the first character of the second string.

Return *the lexicographically largest resulting string possible after applying the mentioned operations on the string*.

**Example 1:**

```
Input: s = "11011000"
Output: "11100100"
Explanation: The strings "10" [occuring at s[1]] and "1100" [at s[3]] are swapped.
This is the lexicographically largest string possible after some number of swaps.
```

**Example 2:**

```
Input: s = "10"
Output: "10"
```

**Constraints:**

- `1 <= s.length <= 50`
- `s[i]` is either `'0'` or `'1'`.
- `s` is a special binary string.

## Hints

- Draw a line from (x, y) to (x+1, y+1) if we see a "1", else to (x+1, y-1). A special substring is just a line that starts and ends at the same y-coordinate, and that is the lowest y-coordinate reached. Call a mountain a special substring with no special prefixes - ie. only at the beginning and end is the lowest y-coordinate reached. If F is the answer function, and S has mountain decomposition M1,M2,M3,...,Mk, then the answer is: reverse\_sorted(F(M1), F(M2), ..., F(Mk)). However, you'll also need to deal with the case that S is a mountain, such as 11011000 -> 11100100.

## Similar Questions

- [有效的括号字符串](https://leetcode.cn/problems/valid-parenthesis-string/) (Medium)
- [好二进制字符串的数量](https://leetcode.cn/problems/number-of-good-binary-strings/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def makeLargestSpecial(self, s: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string makeLargestSpecial(string s) {
        
    }
};
```
