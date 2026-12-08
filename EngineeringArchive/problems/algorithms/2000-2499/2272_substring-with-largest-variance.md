---
id: "2272"
slug: "substring-with-largest-variance"
difficulty: "Hard"
category: "Algorithms"
tags: ["hash-table","string","dynamic-programming","enumeration"]
ac_rate: 50.9075379030536
likes: 121
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/substring-with-largest-variance/"
leetcode_com_url: "https://leetcode.com/problems/substring-with-largest-variance/"
---

# 2272. 最大波动的子字符串 / Substring With Largest Variance

## 中文题目

字符串的 **波动** 定义为子字符串中出现次数 **最多** 的字符次数与出现次数 **最少** 的字符次数之差。

给你一个字符串 `s` ，它只包含小写英文字母。请你返回 `s` 里所有 **子字符串的** **最大波动** 值。

**子字符串** 是一个字符串的一段连续字符序列。

**示例 1：**

```
输入：s = "aababbb"
输出：3
解释：
所有可能的波动值和它们对应的子字符串如以下所示：
- 波动值为 0 的子字符串："a" ，"aa" ，"ab" ，"abab" ，"aababb" ，"ba" ，"b" ，"bb" 和 "bbb" 。
- 波动值为 1 的子字符串："aab" ，"aba" ，"abb" ，"aabab" ，"ababb" ，"aababbb" 和 "bab" 。
- 波动值为 2 的子字符串："aaba" ，"ababbb" ，"abbb" 和 "babb" 。
- 波动值为 3 的子字符串 "babbb" 。
所以，最大可能波动值为 3 。
```

**示例 2：**

```
输入：s = "abcde"
输出：0
解释：
s 中没有字母出现超过 1 次，所以 s 中每个子字符串的波动值都是 0 。
```

**提示：**

- `1 <= s.length <= 104`
- `s` 只包含小写英文字母。

## English Statement

The **variance** of a string is defined as the largest difference between the number of occurrences of **any** `2` characters present in the string. Note the two characters may or may not be the same.

Given a string `s` consisting of lowercase English letters only, return *the **largest variance** possible among all **substrings** of* `s`.

A **substring** is a contiguous sequence of characters within a string.

**Example 1:**

```
Input: s = "aababbb"
Output: 3
Explanation:
All possible variances along with their respective substrings are listed below:
- Variance 0 for substrings "a", "aa", "ab", "abab", "aababb", "ba", "b", "bb", and "bbb".
- Variance 1 for substrings "aab", "aba", "abb", "aabab", "ababb", "aababbb", and "bab".
- Variance 2 for substrings "aaba", "ababbb", "abbb", and "babb".
- Variance 3 for substring "babbb".
Since the largest possible variance is 3, we return it.
```

**Example 2:**

```
Input: s = "abcde"
Output: 0
Explanation:
No letter occurs more than once in s, so the variance of every substring is 0.
```

**Constraints:**

- `1 <= s.length <= 104`
- `s` consists of lowercase English letters.

## Hints

- Think about how to solve the problem if the string had only two distinct characters.
- If we replace all occurrences of the first character by +1 and those of the second character by -1, can we efficiently calculate the largest possible variance of a string with only two distinct characters?
- Now, try finding the optimal answer by taking all possible pairs of characters into consideration.

## Similar Questions

- [最大子数组和](https://leetcode.cn/problems/maximum-subarray/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def largestVariance(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int largestVariance(string s) {
        
    }
};
```
