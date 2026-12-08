---
id: "2767"
slug: "partition-string-into-minimum-beautiful-substrings"
difficulty: "Medium"
category: "Algorithms"
tags: ["hash-table","string","dynamic-programming","backtracking"]
ac_rate: 63.012303775986425
likes: 26
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/partition-string-into-minimum-beautiful-substrings/"
leetcode_com_url: "https://leetcode.com/problems/partition-string-into-minimum-beautiful-substrings/"
---

# 2767. 将字符串分割为最少的美丽子字符串 / Partition String Into Minimum Beautiful Substrings

## 中文题目

给你一个二进制字符串 `s` ，你需要将字符串分割成一个或者多个 **子字符串** ，使每个子字符串都是 **美丽** 的。

如果一个字符串满足以下条件，我们称它是 **美丽** 的：

- 它不包含前导 0 。
- 它是 `5` 的幂的 **二进制** 表示。

请你返回分割后的子字符串的 **最少** 数目。如果无法将字符串 `s` 分割成美丽子字符串，请你返回 `-1` 。

子字符串是一个字符串中一段连续的字符序列。

**示例 1：**

```
输入：s = "1011"
输出：2
解释：我们可以将输入字符串分成 ["101", "1"] 。
- 字符串 "101" 不包含前导 0 ，且它是整数 51 = 5 的二进制表示。
- 字符串 "1" 不包含前导 0 ，且它是整数 50 = 1 的二进制表示。
最少可以将 s 分成 2 个美丽子字符串。
```

**示例 2：**

```
输入：s = "111"
输出：3
解释：我们可以将输入字符串分成 ["1", "1", "1"] 。
- 字符串 "1" 不包含前导 0 ，且它是整数 50 = 1 的二进制表示。
最少可以将 s 分成 3 个美丽子字符串。
```

**示例 3：**

```
输入：s = "0"
输出：-1
解释：无法将给定字符串分成任何美丽子字符串。
```

**提示：**

- `1 <= s.length <= 15`
- `s[i]` 要么是 `'0'` 要么是 `'1'` 。

## English Statement

Given a binary string `s`, partition the string into one or more **substrings** such that each substring is **beautiful**.

A string is **beautiful** if:

- It doesn't contain leading zeros.
- It's the **binary** representation of a number that is a power of `5`.

Return *the **minimum** number of substrings in such partition.* If it is impossible to partition the string `s` into beautiful substrings, return `-1`.

A **substring** is a contiguous sequence of characters in a string.

**Example 1:**

```
Input: s = "1011"
Output: 2
Explanation: We can paritition the given string into ["101", "1"].
- The string "101" does not contain leading zeros and is the binary representation of integer 51 = 5.
- The string "1" does not contain leading zeros and is the binary representation of integer 50 = 1.
It can be shown that 2 is the minimum number of beautiful substrings that s can be partitioned into.
```

**Example 2:**

```
Input: s = "111"
Output: 3
Explanation: We can paritition the given string into ["1", "1", "1"].
- The string "1" does not contain leading zeros and is the binary representation of integer 50 = 1.
It can be shown that 3 is the minimum number of beautiful substrings that s can be partitioned into.
```

**Example 3:**

```
Input: s = "0"
Output: -1
Explanation: We can not partition the given string into beautiful substrings.
```

**Constraints:**

- `1 <= s.length <= 15`
- `s[i]` is either `'0'` or `'1'`.

## Hints

- To check if number x is a power of 5 or not, we will divide x by 5 while x > 1 and x mod 5 == 0. After iteration if x == 1, then it was a power of 5.
- Since the constraint of s.length is small, we can use recursion to find all the partitions.

## Similar Questions

- [分隔数组以得到最大和](https://leetcode.cn/problems/partition-array-for-maximum-sum/) (Medium)
- [分割字符频率相等的最少子字符串](https://leetcode.cn/problems/minimum-substring-partition-of-equal-character-frequency/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minimumBeautifulSubstrings(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumBeautifulSubstrings(string s) {
        
    }
};
```
