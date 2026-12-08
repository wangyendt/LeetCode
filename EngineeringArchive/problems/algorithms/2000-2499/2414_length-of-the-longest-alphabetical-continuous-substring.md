---
id: "2414"
slug: "length-of-the-longest-alphabetical-continuous-substring"
difficulty: "Medium"
category: "Algorithms"
tags: ["string"]
ac_rate: 69.33080952303249
likes: 58
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/length-of-the-longest-alphabetical-continuous-substring/"
leetcode_com_url: "https://leetcode.com/problems/length-of-the-longest-alphabetical-continuous-substring/"
---

# 2414. 最长的字母序连续子字符串的长度 / Length of the Longest Alphabetical Continuous Substring

## 中文题目

**字母序连续字符串** 是由字母表中连续字母组成的字符串。换句话说，字符串 `"abcdefghijklmnopqrstuvwxyz"` 的任意子字符串都是 **字母序连续字符串** 。

- 例如，`"abc"` 是一个字母序连续字符串，而 `"acb"` 和 `"za"` 不是。

给你一个仅由小写英文字母组成的字符串 `s` ，返回其 **最长** 的 字母序连续子字符串 的长度。

**示例 1：**

```
输入：s = "abacaba"
输出：2
解释：共有 4 个不同的字母序连续子字符串 "a"、"b"、"c" 和 "ab" 。
"ab" 是最长的字母序连续子字符串。
```

**示例 2：**

```
输入：s = "abcde"
输出：5
解释："abcde" 是最长的字母序连续子字符串。
```

**提示：**

- `1 <= s.length <= 105`
- `s` 由小写英文字母组成

## English Statement

An **alphabetical continuous string** is a string consisting of consecutive letters in the alphabet. In other words, it is any substring of the string `"abcdefghijklmnopqrstuvwxyz"`.

- For example, `"abc"` is an alphabetical continuous string, while `"acb"` and `"za"` are not.

Given a string `s` consisting of lowercase letters only, return the *length of the **longest** alphabetical continuous substring.*

**Example 1:**

```
Input: s = "abacaba"
Output: 2
Explanation: There are 4 distinct continuous substrings: "a", "b", "c" and "ab".
"ab" is the longest continuous substring.
```

**Example 2:**

```
Input: s = "abcde"
Output: 5
Explanation: "abcde" is the longest continuous substring.
```

**Constraints:**

- `1 <= s.length <= 105`
- `s` consists of only English lowercase letters.

## Hints

- What is the longest possible continuous substring?
- The size of the longest possible continuous substring is at most 26, so we can just brute force the answer.

## Similar Questions

- [最长连续序列](https://leetcode.cn/problems/longest-consecutive-sequence/) (Medium)
- [等差数列划分](https://leetcode.cn/problems/arithmetic-slices/) (Medium)
- [最大连续 1 的个数](https://leetcode.cn/problems/max-consecutive-ones/) (Easy)
- [定长子串中元音的最大数目](https://leetcode.cn/problems/maximum-number-of-vowels-in-a-substring-of-given-length/) (Medium)
- [全 0 子数组的数目](https://leetcode.cn/problems/number-of-zero-filled-subarrays/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def longestContinuousSubstring(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int longestContinuousSubstring(string s) {
        
    }
};
```
