---
id: "438"
slug: "find-all-anagrams-in-a-string"
difficulty: "Medium"
category: "Algorithms"
tags: ["hash-table","string","sliding-window"]
ac_rate: 54.63961343014807
likes: 2069
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/find-all-anagrams-in-a-string/"
leetcode_com_url: "https://leetcode.com/problems/find-all-anagrams-in-a-string/"
---

# 438. 找到字符串中所有字母异位词 / Find All Anagrams in a String

## 中文题目

给定两个字符串 `s` 和 `p`，找到 `s` 中所有 `p` 的 **异位词** 的子串，返回这些子串的起始索引。不考虑答案输出的顺序。

**示例 1:**

```
输入: s = "cbaebabacd", p = "abc"
输出: [0,6]
解释:
起始索引等于 0 的子串是 "cba", 它是 "abc" 的异位词。
起始索引等于 6 的子串是 "bac", 它是 "abc" 的异位词。
```

**示例 2:**

```
输入: s = "abab", p = "ab"
输出: [0,1,2]
解释:
起始索引等于 0 的子串是 "ab", 它是 "ab" 的异位词。
起始索引等于 1 的子串是 "ba", 它是 "ab" 的异位词。
起始索引等于 2 的子串是 "ab", 它是 "ab" 的异位词。
```

**提示:**

- `1 <= s.length, p.length <= 3 * 104`
- `s` 和 `p` 仅包含小写字母

## English Statement

Given two strings `s` and `p`, return an array of all the start indices of `p`'s anagrams in `s`. You may return the answer in **any order**.

**Example 1:**

```
Input: s = "cbaebabacd", p = "abc"
Output: [0,6]
Explanation:
The substring with start index = 0 is "cba", which is an anagram of "abc".
The substring with start index = 6 is "bac", which is an anagram of "abc".
```

**Example 2:**

```
Input: s = "abab", p = "ab"
Output: [0,1,2]
Explanation:
The substring with start index = 0 is "ab", which is an anagram of "ab".
The substring with start index = 1 is "ba", which is an anagram of "ab".
The substring with start index = 2 is "ab", which is an anagram of "ab".
```

**Constraints:**

- `1 <= s.length, p.length <= 3 * 104`
- `s` and `p` consist of lowercase English letters.

## Hints

_No hints available._

## Similar Questions

- [有效的字母异位词](https://leetcode.cn/problems/valid-anagram/) (Easy)
- [字符串的排列](https://leetcode.cn/problems/permutation-in-string/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> findAnagrams(string s, string p) {
        
    }
};
```
