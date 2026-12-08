---
id: "2370"
slug: "longest-ideal-subsequence"
difficulty: "Medium"
category: "Algorithms"
tags: ["hash-table","string","dynamic-programming"]
ac_rate: 45.457164463970614
likes: 63
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/longest-ideal-subsequence/"
leetcode_com_url: "https://leetcode.com/problems/longest-ideal-subsequence/"
---

# 2370. 最长理想子序列 / Longest Ideal Subsequence

## 中文题目

给你一个由小写字母组成的字符串 `s` ，和一个整数 `k` 。如果满足下述条件，则可以将字符串 `t` 视作是 **理想字符串** ：

- `t` 是字符串 `s` 的一个子序列。
- `t` 中每两个 **相邻** 字母在字母表中位次的绝对差值小于或等于 `k` 。

返回 **最长** 理想字符串的长度。

字符串的子序列同样是一个字符串，并且子序列还满足：可以经由其他字符串删除某些字符（也可以不删除）但不改变剩余字符的顺序得到。

**注意：**字母表顺序不会循环。例如，`'a'` 和 `'z'` 在字母表中位次的绝对差值是 `25` ，而不是 `1` 。

**示例 1：**

```
输入：s = "acfgbd", k = 2
输出：4
解释：最长理想字符串是 "acbd" 。该字符串长度为 4 ，所以返回 4 。
注意 "acfgbd" 不是理想字符串，因为 'c' 和 'f' 的字母表位次差值为 3 。
```

**示例 2：**

```
输入：s = "abcd", k = 3
输出：4
解释：最长理想字符串是 "abcd" ，该字符串长度为 4 ，所以返回 4 。
```

**提示：**

- `1 <= s.length <= 105`
- `0 <= k <= 25`
- `s` 由小写英文字母组成

## English Statement

You are given a string `s` consisting of lowercase letters and an integer `k`. We call a string `t` **ideal** if the following conditions are satisfied:

- `t` is a **subsequence** of the string `s`.
- The absolute difference in the alphabet order of every two **adjacent** letters in `t` is less than or equal to `k`.

Return *the length of the **longest** ideal string*.

A **subsequence** is a string that can be derived from another string by deleting some or no characters without changing the order of the remaining characters.

**Note** that the alphabet order is not cyclic. For example, the absolute difference in the alphabet order of `'a'` and `'z'` is `25`, not `1`.

**Example 1:**

```
Input: s = "acfgbd", k = 2
Output: 4
Explanation: The longest ideal string is "acbd". The length of this string is 4, so 4 is returned.
Note that "acfgbd" is not ideal because 'c' and 'f' have a difference of 3 in alphabet order.
```

**Example 2:**

```
Input: s = "abcd", k = 3
Output: 4
Explanation: The longest ideal string is "abcd". The length of this string is 4, so 4 is returned.
```

**Constraints:**

- `1 <= s.length <= 105`
- `0 <= k <= 25`
- `s` consists of lowercase English letters.

## Hints

- How can you calculate the longest ideal subsequence that ends at a specific index i?
- Can you calculate it for all positions i? How can you use previously calculated answers to calculate the answer for the next position?

## Similar Questions

- [最长递增子序列](https://leetcode.cn/problems/longest-increasing-subsequence/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def longestIdealString(self, s: str, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int longestIdealString(string s, int k) {
        
    }
};
```
