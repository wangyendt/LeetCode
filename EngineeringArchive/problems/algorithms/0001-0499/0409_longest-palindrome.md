---
id: "409"
slug: "longest-palindrome"
difficulty: "Easy"
category: "Algorithms"
tags: ["greedy","hash-table","string"]
ac_rate: 55.31731601927881
likes: 664
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/longest-palindrome/"
leetcode_com_url: "https://leetcode.com/problems/longest-palindrome/"
---

# 409. 最长回文串 / Longest Palindrome

## 中文题目

给定一个包含大写字母和小写字母的字符串 `s` ，返回 *通过这些字母构造成的 **最长的 回文串*** 的长度。

在构造过程中，请注意 **区分大小写** 。比如 `"Aa"` 不能当做一个回文字符串。

**示例 1:**

```
输入:s = "abccccdd"
输出:7
解释:
我们可以构造的最长的回文串是"dccaccd", 它的长度是 7。
```

**示例 2:**

```
输入:s = "a"
输出:1
解释：可以构造的最长回文串是"a"，它的长度是 1。
```

**提示:**

- `1 <= s.length <= 2000`
- `s` 只由小写 **和/或** 大写英文字母组成

## English Statement

Given a string `s` which consists of lowercase or uppercase letters, return the length of the **longest palindrome** that can be built with those letters.

Letters are **case sensitive**, for example, `"Aa"` is not considered a palindrome.

**Example 1:**

```
Input: s = "abccccdd"
Output: 7
Explanation: One longest palindrome that can be built is "dccaccd", whose length is 7.
```

**Example 2:**

```
Input: s = "a"
Output: 1
Explanation: The longest palindrome that can be built is "a", whose length is 1.
```

**Constraints:**

- `1 <= s.length <= 2000`
- `s` consists of lowercase **and/or** uppercase English letters only.

## Hints

_No hints available._

## Similar Questions

- [回文排列](https://leetcode.cn/problems/palindrome-permutation/) (Easy)
- [连接两字母单词得到的最长回文串](https://leetcode.cn/problems/longest-palindrome-by-concatenating-two-letter-words/) (Medium)
- [最大回文数字](https://leetcode.cn/problems/largest-palindromic-number/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def longestPalindrome(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int longestPalindrome(string s) {
        
    }
};
```
