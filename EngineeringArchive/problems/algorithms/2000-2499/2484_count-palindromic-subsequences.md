---
id: "2484"
slug: "count-palindromic-subsequences"
difficulty: "Hard"
category: "Algorithms"
tags: ["string","dynamic-programming"]
ac_rate: 49.36874702239162
likes: 50
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/count-palindromic-subsequences/"
leetcode_com_url: "https://leetcode.com/problems/count-palindromic-subsequences/"
---

# 2484. 统计回文子序列数目 / Count Palindromic Subsequences

## 中文题目

给你数字字符串 `s` ，请你返回 `s` 中长度为 `5` 的 **回文子序列** 数目。由于答案可能很大，请你将答案对 `109 + 7` **取余** 后返回。

**提示：**

- 如果一个字符串从前往后和从后往前读相同，那么它是 **回文字符串** 。
- 子序列是一个字符串中删除若干个字符后，不改变字符顺序，剩余字符构成的字符串。

**示例 1：**

```
输入：s = "103301"
输出：2
解释：
总共有 6 长度为 5 的子序列："10330" ，"10331" ，"10301" ，"10301" ，"13301" ，"03301" 。
它们中有两个（都是 "10301"）是回文的。
```

**示例 2：**

```
输入：s = "0000000"
输出：21
解释：所有 21 个长度为 5 的子序列都是 "00000" ，都是回文的。
```

**示例 3：**

```
输入：s = "9999900000"
输出：2
解释：仅有的两个回文子序列是 "99999" 和 "00000" 。
```

**提示：**

- `1 <= s.length <= 104`
- `s` 只包含数字字符。

## English Statement

Given a string of digits `s`, return *the number of **palindromic subsequences** of* `s` *having length* `5`. Since the answer may be very large, return it **modulo** `109 + 7`.

**Note:**

- A string is **palindromic** if it reads the same forward and backward.
- A **subsequence** is a string that can be derived from another string by deleting some or no characters without changing the order of the remaining characters.

**Example 1:**

```
Input: s = "103301"
Output: 2
Explanation: 
There are 6 possible subsequences of length 5: "10330","10331","10301","10301","13301","03301". 
Two of them (both equal to "10301") are palindromic.
```

**Example 2:**

```
Input: s = "0000000"
Output: 21
Explanation: All 21 subsequences are "00000", which is palindromic.
```

**Example 3:**

```
Input: s = "9999900000"
Output: 2
Explanation: The only two palindromic subsequences are "99999" and "00000".
```

**Constraints:**

- `1 <= s.length <= 104`
- `s` consists of digits.

## Hints

- There are 100 possibilities for the first two characters of the palindrome.
- Iterate over all characters, letting the current character be the center of the palindrome.

## Similar Questions

- [等差数列划分 II - 子序列](https://leetcode.cn/problems/arithmetic-slices-ii-subsequence/) (Hard)
- [统计不同回文子序列](https://leetcode.cn/problems/count-different-palindromic-subsequences/) (Hard)
- [长度为 3 的不同回文子序列](https://leetcode.cn/problems/unique-length-3-palindromic-subsequences/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def countPalindromes(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countPalindromes(string s) {
        
    }
};
```
