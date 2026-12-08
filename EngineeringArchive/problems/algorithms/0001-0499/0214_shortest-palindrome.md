---
id: "214"
slug: "shortest-palindrome"
difficulty: "Hard"
category: "Algorithms"
tags: ["string","string-matching","manacher","hash-function","rolling-hash","knuth-morris-pratt-algorithm","z-algorithm"]
ac_rate: 41.37562830429461
likes: 651
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/shortest-palindrome/"
leetcode_com_url: "https://leetcode.com/problems/shortest-palindrome/"
---

# 214. 最短回文串 / Shortest Palindrome

## 中文题目

给定一个字符串 ***s***，你可以通过在字符串前面添加字符将其转换为回文串。找到并返回可以用这种方式转换的最短回文串。

**示例 1：**

```
输入：s = "aacecaaa"
输出："aaacecaaa"
```

**示例 2：**

```
输入：s = "abcd"
输出："dcbabcd"
```

**提示：**

- `0 <= s.length <= 5 * 104`
- `s` 仅由小写英文字母组成

## English Statement

You are given a string `s`. You can convert `s` to a palindrome by adding characters in front of it.

Return *the shortest palindrome you can find by performing this transformation*.

**Example 1:**

```
Input: s = "aacecaaa"
Output: "aaacecaaa"
```

**Example 2:**

```
Input: s = "abcd"
Output: "dcbabcd"
```

**Constraints:**

- `0 <= s.length <= 5 * 104`
- `s` consists of lowercase English letters only.

## Hints

_No hints available._

## Similar Questions

- [最长回文子串](https://leetcode.cn/problems/longest-palindromic-substring/) (Medium)
- [找出字符串中第一个匹配项的下标](https://leetcode.cn/problems/find-the-index-of-the-first-occurrence-in-a-string/) (Easy)
- [回文对](https://leetcode.cn/problems/palindrome-pairs/) (Hard)
- [对字母串可执行的最大删除数](https://leetcode.cn/problems/maximum-deletions-on-a-string/) (Hard)
- [最小回文排列 I](https://leetcode.cn/problems/smallest-palindromic-rearrangement-i/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def shortestPalindrome(self, s: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string shortestPalindrome(string s) {
        
    }
};
```
