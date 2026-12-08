---
id: "2311"
slug: "longest-binary-subsequence-less-than-or-equal-to-k"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","memoization","string","dynamic-programming"]
ac_rate: 47.125138325341204
likes: 67
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/longest-binary-subsequence-less-than-or-equal-to-k/"
leetcode_com_url: "https://leetcode.com/problems/longest-binary-subsequence-less-than-or-equal-to-k/"
---

# 2311. 小于等于 K 的最长二进制子序列 / Longest Binary Subsequence Less Than or Equal to K

## 中文题目

给你一个二进制字符串 `s` 和一个正整数 `k` 。

请你返回 `s` 的 **最长** 子序列的长度，且该子序列对应的 **二进制** 数字小于等于 `k` 。

注意：

- 子序列可以有 **前导 0** 。
- 空字符串视为 `0` 。
- **子序列** 是指从一个字符串中删除零个或者多个字符后，不改变顺序得到的剩余字符序列。

**示例 1：**

```
输入：s = "1001010", k = 5
输出：5
解释：s 中小于等于 5 的最长子序列是 "00010" ，对应的十进制数字是 2 。
注意 "00100" 和 "00101" 也是可行的最长子序列，十进制分别对应 4 和 5 。
最长子序列的长度为 5 ，所以返回 5 。
```

**示例 2：**

```
输入：s = "00101001", k = 1
输出：6
解释："000001" 是 s 中小于等于 1 的最长子序列，对应的十进制数字是 1 。
最长子序列的长度为 6 ，所以返回 6 。
```

**提示：**

- `1 <= s.length <= 1000`
- `s[i]` 要么是 `'0'` ，要么是 `'1'` 。
- `1 <= k <= 109`

## English Statement

You are given a binary string `s` and a positive integer `k`.

Return *the length of the **longest** subsequence of* `s` *that makes up a **binary** number less than or equal to* `k`.

Note:

- The subsequence can contain **leading zeroes**.
- The empty string is considered to be equal to `0`.
- A **subsequence** is a string that can be derived from another string by deleting some or no characters without changing the order of the remaining characters.

**Example 1:**

```
Input: s = "1001010", k = 5
Output: 5
Explanation: The longest subsequence of s that makes up a binary number less than or equal to 5 is "00010", as this number is equal to 2 in decimal.
Note that "00100" and "00101" are also possible, which are equal to 4 and 5 in decimal, respectively.
The length of this subsequence is 5, so 5 is returned.
```

**Example 2:**

```
Input: s = "00101001", k = 1
Output: 6
Explanation: "000001" is the longest subsequence of s that makes up a binary number less than or equal to 1, as this number is equal to 1 in decimal.
The length of this subsequence is 6, so 6 is returned.
```

**Constraints:**

- `1 <= s.length <= 1000`
- `s[i]` is either `'0'` or `'1'`.
- `1 <= k <= 109`

## Hints

- Choosing a subsequence from the string is equivalent to deleting all the other digits.
- If you were to remove a digit, which one should you remove to reduce the value of the string?

## Similar Questions

- [修改后的最大二进制字符串](https://leetcode.cn/problems/maximum-binary-string-after-change/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def longestSubsequence(self, s: str, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int longestSubsequence(string s, int k) {
        
    }
};
```
