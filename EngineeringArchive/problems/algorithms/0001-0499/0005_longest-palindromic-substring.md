---
id: "5"
slug: "longest-palindromic-substring"
difficulty: "Medium"
category: "Algorithms"
tags: ["two-pointers","string","dynamic-programming","manacher"]
ac_rate: 41.381342948665804
likes: 8220
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/longest-palindromic-substring/"
leetcode_com_url: "https://leetcode.com/problems/longest-palindromic-substring/"
---

# 5. 最长回文子串 / Longest Palindromic Substring

## 中文题目

给你一个字符串 `s`，找到 `s` 中最长的 回文 子串。

**示例 1：**

```
输入：s = "babad"
输出："bab"
解释："aba" 同样是符合题意的答案。
```

**示例 2：**

```
输入：s = "cbbd"
输出："bb"
```

**提示：**

- `1 <= s.length <= 1000`
- `s` 仅由数字和英文字母组成

## English Statement

Given a string `s`, return *the longest* *palindromic* *substring* in `s`.

**Example 1:**

```
Input: s = "babad"
Output: "bab"
Explanation: "aba" is also a valid answer.
```

**Example 2:**

```
Input: s = "cbbd"
Output: "bb"
```

**Constraints:**

- `1 <= s.length <= 1000`
- `s` consist of only digits and English letters.

## Hints

- How can we reuse a previously computed palindrome to compute a larger palindrome?
- If “aba” is a palindrome, is “xabax” a palindrome? Similarly is “xabay” a palindrome?
- Complexity based hint: If we use brute-force and check whether for every start and end position a substring is a palindrome we have O(n^2) start - end pairs and O(n) palindromic checks. Can we reduce the time for palindromic checks to O(1) by reusing some previous computation.

## Similar Questions

- [最短回文串](https://leetcode.cn/problems/shortest-palindrome/) (Hard)
- [回文排列](https://leetcode.cn/problems/palindrome-permutation/) (Easy)
- [回文对](https://leetcode.cn/problems/palindrome-pairs/) (Hard)
- [最长回文子序列](https://leetcode.cn/problems/longest-palindromic-subsequence/) (Medium)
- [回文子串](https://leetcode.cn/problems/palindromic-substrings/) (Medium)
- [不重叠回文子字符串的最大数目](https://leetcode.cn/problems/maximum-number-of-non-overlapping-palindrome-substrings/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def longestPalindrome(self, s: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string longestPalindrome(string s) {
        
    }
};
```
