---
id: "2609"
slug: "find-the-longest-balanced-substring-of-a-binary-string"
difficulty: "Easy"
category: "Algorithms"
tags: ["string"]
ac_rate: 57.68493257463559
likes: 93
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/find-the-longest-balanced-substring-of-a-binary-string/"
leetcode_com_url: "https://leetcode.com/problems/find-the-longest-balanced-substring-of-a-binary-string/"
---

# 2609. 最长平衡子字符串 / Find the Longest Balanced Substring of a Binary String

## 中文题目

给你一个仅由 `0` 和 `1` 组成的二进制字符串 `s` 。

如果子字符串中 **所有的** `0` **都在** `1` **之前** 且其中 `0` 的数量等于 `1` 的数量，则认为 `s` 的这个子字符串是平衡子字符串。请注意，空子字符串也视作平衡子字符串。

返回  `s` 中最长的平衡子字符串长度。

子字符串是字符串中的一个连续字符序列。

**示例 1：**

```
输入：s = "01000111"
输出：6
解释：最长的平衡子字符串是 "000111" ，长度为 6 。
```

**示例 2：**

```
输入：s = "00111"
输出：4
解释：最长的平衡子字符串是 "0011" ，长度为  4 。
```

**示例 3：**

```
输入：s = "111"
输出：0
解释：除了空子字符串之外不存在其他平衡子字符串，所以答案为 0 。
```

**提示：**

- `1 <= s.length <= 50`
- `'0' <= s[i] <= '1'`

## English Statement

You are given a binary string `s` consisting only of zeroes and ones.

A substring of `s` is considered balanced if **all zeroes are before ones** and the number of zeroes is equal to the number of ones inside the substring. Notice that the empty substring is considered a balanced substring.

Return *the length of the longest balanced substring of* `s`.

A **substring** is a contiguous sequence of characters within a string.

**Example 1:**

```
Input: s = "01000111"
Output: 6
Explanation: The longest balanced substring is "000111", which has length 6.
```

**Example 2:**

```
Input: s = "00111"
Output: 4
Explanation: The longest balanced substring is "0011", which has length 4. 
```

**Example 3:**

```
Input: s = "111"
Output: 0
Explanation: There is no balanced substring except the empty substring, so the answer is 0.
```

**Constraints:**

- `1 <= s.length <= 50`
- `'0' <= s[i] <= '1'`

## Hints

- Consider iterating over each subarray and checking if it’s balanced or not.
- Among all balanced subarrays, the answer is the longest one of them.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def findTheLongestBalancedSubstring(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int findTheLongestBalancedSubstring(string s) {
        
    }
};
```
