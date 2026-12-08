---
id: "2697"
slug: "lexicographically-smallest-palindrome"
difficulty: "Easy"
category: "Algorithms"
tags: ["greedy","two-pointers","string"]
ac_rate: 86.4652102380407
likes: 74
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/lexicographically-smallest-palindrome/"
leetcode_com_url: "https://leetcode.com/problems/lexicographically-smallest-palindrome/"
---

# 2697. 字典序最小回文串 / Lexicographically Smallest Palindrome

## 中文题目

给你一个由 **小写英文字母** 组成的字符串 `s` ，你可以对其执行一些操作。在一步操作中，你可以用其他小写英文字母 **替换** `s` 中的一个字符。

请你执行 **尽可能少的操作** ，使 `s` 变成一个 **回文串** 。如果执行 **最少** 操作次数的方案不止一种，则只需选取 **字典序最小** 的方案。

对于两个长度相同的字符串 `a` 和 `b` ，在 `a` 和 `b` 出现不同的第一个位置，如果该位置上 `a` 中对应字母比 `b` 中对应字母在字母表中出现顺序更早，则认为 `a` 的字典序比 `b` 的字典序要小。

返回最终的回文字符串。

**示例 1：**

```
输入：s = "egcfe"
输出："efcfe"
解释：将 "egcfe" 变成回文字符串的最小操作次数为 1 ，修改 1 次得到的字典序最小回文字符串是 "efcfe"，只需将 'g' 改为 'f' 。
```

**示例 2：**

```
输入：s = "abcd"
输出："abba"
解释：将 "abcd" 变成回文字符串的最小操作次数为 2 ，修改 2 次得到的字典序最小回文字符串是 "abba" 。
```

**示例 3：**

```
输入：s = "seven"
输出："neven"
解释：将 "seven" 变成回文字符串的最小操作次数为 1 ，修改 1 次得到的字典序最小回文字符串是 "neven" 。
```

**提示：**

- `1 <= s.length <= 1000`
- `s` 仅由小写英文字母组成

## English Statement

You are given a string `s` consisting of **lowercase English letters**, and you are allowed to perform operations on it. In one operation, you can **replace** a character in `s` with another lowercase English letter.

Your task is to make `s` a **palindrome** with the **minimum** **number** **of operations** possible. If there are **multiple palindromes** that can be made using the **minimum** number of operations, make the **lexicographically smallest** one.

A string `a` is lexicographically smaller than a string `b` (of the same length) if in the first position where `a` and `b` differ, string `a` has a letter that appears earlier in the alphabet than the corresponding letter in `b`.

Return *the resulting palindrome string.*

**Example 1:**

```
Input: s = "egcfe"
Output: "efcfe"
Explanation: The minimum number of operations to make "egcfe" a palindrome is 1, and the lexicographically smallest palindrome string we can get by modifying one character is "efcfe", by changing 'g'.
```

**Example 2:**

```
Input: s = "abcd"
Output: "abba"
Explanation: The minimum number of operations to make "abcd" a palindrome is 2, and the lexicographically smallest palindrome string we can get by modifying two characters is "abba".
```

**Example 3:**

```
Input: s = "seven"
Output: "neven"
Explanation: The minimum number of operations to make "seven" a palindrome is 1, and the lexicographically smallest palindrome string we can get by modifying one character is "neven".
```

**Constraints:**

- `1 <= s.length <= 1000`
- `s` consists of only lowercase English letters**.**

## Hints

- We can make any string a palindrome, by simply making any character at index i equal to the character at index length - i - 1 (using 0-based indexing).
- To make it lexicographically smallest we can change the character with maximum ASCII value to the one with minimum ASCII value.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def makeSmallestPalindrome(self, s: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string makeSmallestPalindrome(string s) {
        
    }
};
```
