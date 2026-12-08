---
id: "1960"
slug: "maximum-product-of-the-length-of-two-palindromic-substrings"
difficulty: "Hard"
category: "Algorithms"
tags: ["two-pointers","string","manacher","hash-function","rolling-hash","palindromic-tree"]
ac_rate: 34.917030567685586
likes: 28
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-product-of-the-length-of-two-palindromic-substrings/"
leetcode_com_url: "https://leetcode.com/problems/maximum-product-of-the-length-of-two-palindromic-substrings/"
---

# 1960. 两个回文子字符串长度的最大乘积 / Maximum Product of the Length of Two Palindromic Substrings

## 中文题目

给你一个下标从 **0** 开始的字符串 `s` ，你需要找到两个 **不重叠****的回文** 子字符串，它们的长度都必须为 **奇数** ，使得它们长度的乘积最大。

更正式地，你想要选择四个整数 `i` ，`j` ，`k` ，`l` ，使得 `0 <= i <= j < k <= l < s.length` ，且子字符串 `s[i...j]` 和 `s[k...l]` 都是回文串且长度为奇数。`s[i...j]` 表示下标从 `i` 到 `j` 且 **包含** 两端下标的子字符串。

请你返回两个不重叠回文子字符串长度的 **最大** 乘积。

**回文字符串** 指的是一个从前往后读和从后往前读一模一样的字符串。**子字符串** 指的是一个字符串中一段连续字符。

**示例 1：**

```
输入：s = "ababbb"
输出：9
解释：子字符串 "aba" 和 "bbb" 为奇数长度的回文串。乘积为 3 * 3 = 9 。
```

**示例 2：**

```
输入：s = "zaaaxbbby"
输出：9
解释：子字符串 "aaa" 和 "bbb" 为奇数长度的回文串。乘积为 3 * 3 = 9 。
```

**提示：**

- `2 <= s.length <= 105`
- `s` 只包含小写英文字母。

## English Statement

You are given a **0-indexed** string `s` and are tasked with finding two **non-intersecting palindromic** substrings of **odd** length such that the product of their lengths is maximized.

More formally, you want to choose four integers `i`, `j`, `k`, `l` such that `0 <= i <= j < k <= l < s.length` and both the substrings `s[i...j]` and `s[k...l]` are palindromes and have odd lengths. `s[i...j]` denotes a substring from index `i` to index `j` **inclusive**.

Return *the **maximum** possible product of the lengths of the two non-intersecting palindromic substrings.*

A **palindrome** is a string that is the same forward and backward. A **substring** is a contiguous sequence of characters in a string.

**Example 1:**

```
Input: s = "ababbb"
Output: 9
Explanation: Substrings "aba" and "bbb" are palindromes with odd length. product = 3 * 3 = 9.
```

**Example 2:**

```
Input: s = "zaaaxbbby"
Output: 9
Explanation: Substrings "aaa" and "bbb" are palindromes with odd length. product = 3 * 3 = 9.
```

**Constraints:**

- `2 <= s.length <= 105`
- `s` consists of lowercase English letters.

## Hints

- You can use Manacher's algorithm to get the maximum palindromic substring centered at each index
- After using Manacher's for each center use a line sweep from the center to the left and from the center to the right to find for each index the farthest center to it with distance ≤ palin\[center\]
- After that, find the maximum palindrome size for each prefix in the string and for each suffix and the answer would be max(prefix\[i\] \* suffix\[i + 1\])

## Similar Questions

- [两个回文子序列长度的最大乘积](https://leetcode.cn/problems/maximum-product-of-the-length-of-two-palindromic-subsequences/) (Medium)
- [使数组相等的最小开销](https://leetcode.cn/problems/minimum-cost-to-make-array-equal/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def maxProduct(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maxProduct(string s) {
        
    }
};
```
