---
id: "647"
slug: "palindromic-substrings"
difficulty: "Medium"
category: "Algorithms"
tags: ["two-pointers","string","dynamic-programming"]
ac_rate: 68.33809328511241
likes: 1535
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/palindromic-substrings/"
leetcode_com_url: "https://leetcode.com/problems/palindromic-substrings/"
---

# 647. 回文子串 / Palindromic Substrings

## 中文题目

给你一个字符串 `s` ，请你统计并返回这个字符串中 **回文子串** 的数目。

**回文字符串** 是正着读和倒过来读一样的字符串。

**子字符串** 是字符串中的由连续字符组成的一个序列。

**示例 1：**

```
输入：s = "abc"
输出：3
解释：三个回文子串: "a", "b", "c"
```

**示例 2：**

```
输入：s = "aaa"
输出：6
解释：6个回文子串: "a", "a", "a", "aa", "aa", "aaa"
```

**提示：**

- `1 <= s.length <= 1000`
- `s` 由小写英文字母组成

## English Statement

Given a string `s`, return *the number of **palindromic substrings** in it*.

A string is a **palindrome** when it reads the same backward as forward.

A **substring** is a contiguous sequence of characters within the string.

**Example 1:**

```
Input: s = "abc"
Output: 3
Explanation: Three palindromic strings: "a", "b", "c".
```

**Example 2:**

```
Input: s = "aaa"
Output: 6
Explanation: Six palindromic strings: "a", "a", "a", "aa", "aa", "aaa".
```

**Constraints:**

- `1 <= s.length <= 1000`
- `s` consists of lowercase English letters.

## Hints

- How can we reuse a previously computed palindrome to compute a larger palindrome?
- If “aba” is a palindrome, is “xabax” a palindrome? Similarly is “xabay” a palindrome?
- Complexity based hint: If we use brute force and check whether for every start and end position a substring is a palindrome we have O(n^2) start - end pairs and O(n) palindromic checks. Can we reduce the time for palindromic checks to O(1) by reusing some previous computation?

## Similar Questions

- [最长回文子串](https://leetcode.cn/problems/longest-palindromic-substring/) (Medium)
- [最长回文子序列](https://leetcode.cn/problems/longest-palindromic-subsequence/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def countSubstrings(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countSubstrings(string s) {
        
    }
};
```
