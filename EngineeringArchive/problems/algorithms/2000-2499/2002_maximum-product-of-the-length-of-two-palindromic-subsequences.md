---
id: "2002"
slug: "maximum-product-of-the-length-of-two-palindromic-subsequences"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","string","dynamic-programming","backtracking","bitmask"]
ac_rate: 64.11381757003876
likes: 73
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-product-of-the-length-of-two-palindromic-subsequences/"
leetcode_com_url: "https://leetcode.com/problems/maximum-product-of-the-length-of-two-palindromic-subsequences/"
---

# 2002. 两个回文子序列长度的最大乘积 / Maximum Product of the Length of Two Palindromic Subsequences

## 中文题目

给你一个字符串 `s` ，请你找到 `s` 中两个 **不相交回文子序列** ，使得它们长度的 **乘积最大** 。两个子序列在原字符串中如果没有任何相同下标的字符，则它们是 **不相交** 的。

请你返回两个回文子序列长度可以达到的 **最大乘积** 。

**子序列** 指的是从原字符串中删除若干个字符（可以一个也不删除）后，剩余字符不改变顺序而得到的结果。如果一个字符串从前往后读和从后往前读一模一样，那么这个字符串是一个 **回文字符串** 。

**示例 1：**

![example-1](https://assets.leetcode.com/uploads/2021/08/24/two-palindromic-subsequences.png)

```
输入：s = "leetcodecom"
输出：9
解释：最优方案是选择 "ete" 作为第一个子序列，"cdc" 作为第二个子序列。
它们的乘积为 3 * 3 = 9 。
```

**示例 2：**

```
输入：s = "bb"
输出：1
解释：最优方案为选择 "b" （第一个字符）作为第一个子序列，"b" （第二个字符）作为第二个子序列。
它们的乘积为 1 * 1 = 1 。
```

**示例 3：**

```
输入：s = "accbcaxxcxx"
输出：25
解释：最优方案为选择 "accca" 作为第一个子序列，"xxcxx" 作为第二个子序列。
它们的乘积为 5 * 5 = 25 。
```

**提示：**

- `2 <= s.length <= 12`
- `s` 只含有小写英文字母。

## English Statement

Given a string `s`, find two **disjoint palindromic subsequences** of `s` such that the **product** of their lengths is **maximized**. The two subsequences are **disjoint** if they do not both pick a character at the same index.

Return *the **maximum** possible **product** of the lengths of the two palindromic subsequences*.

A **subsequence** is a string that can be derived from another string by deleting some or no characters without changing the order of the remaining characters. A string is **palindromic** if it reads the same forward and backward.

**Example 1:**

![example-1](https://assets.leetcode.com/uploads/2021/08/24/two-palindromic-subsequences.png)

```
Input: s = "leetcodecom"
Output: 9
Explanation: An optimal solution is to choose "ete" for the 1st subsequence and "cdc" for the 2nd subsequence.
The product of their lengths is: 3 * 3 = 9.
```

**Example 2:**

```
Input: s = "bb"
Output: 1
Explanation: An optimal solution is to choose "b" (the first character) for the 1st subsequence and "b" (the second character) for the 2nd subsequence.
The product of their lengths is: 1 * 1 = 1.
```

**Example 3:**

```
Input: s = "accbcaxxcxx"
Output: 25
Explanation: An optimal solution is to choose "accca" for the 1st subsequence and "xxcxx" for the 2nd subsequence.
The product of their lengths is: 5 * 5 = 25.
```

**Constraints:**

- `2 <= s.length <= 12`
- `s` consists of lowercase English letters only.

## Hints

- Could you generate all possible pairs of disjoint subsequences?
- Could you find the maximum length palindrome in each subsequence for a pair of disjoint subsequences?

## Similar Questions

- [验证回文串](https://leetcode.cn/problems/valid-palindrome/) (Easy)
- [最长回文子序列](https://leetcode.cn/problems/longest-palindromic-subsequence/) (Medium)
- [两个回文子字符串长度的最大乘积](https://leetcode.cn/problems/maximum-product-of-the-length-of-two-palindromic-substrings/) (Hard)
- [射箭比赛中的最大得分](https://leetcode.cn/problems/maximum-points-in-an-archery-competition/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maxProduct(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxProduct(string s) {
        
    }
};
```
