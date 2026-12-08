---
id: "1930"
slug: "unique-length-3-palindromic-subsequences"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","hash-table","string","prefix-sum"]
ac_rate: 66.235807174007
likes: 115
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/unique-length-3-palindromic-subsequences/"
leetcode_com_url: "https://leetcode.com/problems/unique-length-3-palindromic-subsequences/"
---

# 1930. 长度为 3 的不同回文子序列 / Unique Length-3 Palindromic Subsequences

## 中文题目

给你一个字符串 `s` ，返回 `s` 中 **长度为 3** 的**不同回文子序列** 的个数。

即便存在多种方法来构建相同的子序列，但相同的子序列只计数一次。

**回文** 是正着读和反着读一样的字符串。

**子序列** 是由原字符串删除其中部分字符（也可以不删除）且不改变剩余字符之间相对顺序形成的一个新字符串。

- 例如，`"ace"` 是 `"abcde"` 的一个子序列。

**示例 1：**

```
输入：s = "aabca"
输出：3
解释：长度为 3 的 3 个回文子序列分别是：
- "aba" ("aabca" 的子序列)
- "aaa" ("aabca" 的子序列)
- "aca" ("aabca" 的子序列)
```

**示例 2：**

```
输入：s = "adc"
输出：0
解释："adc" 不存在长度为 3 的回文子序列。
```

**示例 3：**

```
输入：s = "bbcbaba"
输出：4
解释：长度为 3 的 4 个回文子序列分别是：
- "bbb" ("bbcbaba" 的子序列)
- "bcb" ("bbcbaba" 的子序列)
- "bab" ("bbcbaba" 的子序列)
- "aba" ("bbcbaba" 的子序列)
```

**提示：**

- `3 <= s.length <= 105`
- `s` 仅由小写英文字母组成

## English Statement

Given a string `s`, return *the number of **unique palindromes of length three** that are a **subsequence** of* `s`.

Note that even if there are multiple ways to obtain the same subsequence, it is still only counted **once**.

A **palindrome** is a string that reads the same forwards and backwards.

A **subsequence** of a string is a new string generated from the original string with some characters (can be none) deleted without changing the relative order of the remaining characters.

- For example, `"ace"` is a subsequence of `"abcde"`.

**Example 1:**

```
Input: s = "aabca"
Output: 3
Explanation: The 3 palindromic subsequences of length 3 are:
- "aba" (subsequence of "aabca")
- "aaa" (subsequence of "aabca")
- "aca" (subsequence of "aabca")
```

**Example 2:**

```
Input: s = "adc"
Output: 0
Explanation: There are no palindromic subsequences of length 3 in "adc".
```

**Example 3:**

```
Input: s = "bbcbaba"
Output: 4
Explanation: The 4 palindromic subsequences of length 3 are:
- "bbb" (subsequence of "bbcbaba")
- "bcb" (subsequence of "bbcbaba")
- "bab" (subsequence of "bbcbaba")
- "aba" (subsequence of "bbcbaba")
```

**Constraints:**

- `3 <= s.length <= 105`
- `s` consists of only lowercase English letters.

## Hints

- What is the maximum number of length-3 palindromic strings?
- How can we keep track of the characters that appeared to the left of a given position?

## Similar Questions

- [统计回文子序列数目](https://leetcode.cn/problems/count-palindromic-subsequences/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def countPalindromicSubsequence(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countPalindromicSubsequence(string s) {
        
    }
};
```
