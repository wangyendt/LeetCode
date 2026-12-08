---
id: "2514"
slug: "count-anagrams"
difficulty: "Hard"
category: "Algorithms"
tags: ["hash-table","math","string","combinatorics","counting","fermats-little-theorem"]
ac_rate: 49.57469749610639
likes: 22
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/count-anagrams/"
leetcode_com_url: "https://leetcode.com/problems/count-anagrams/"
---

# 2514. 统计同位异构字符串数目 / Count Anagrams

## 中文题目

给你一个字符串 `s` ，它包含一个或者多个单词。单词之间用单个空格 `' '` 隔开。

如果字符串 `t` 中第 `i` 个单词是 `s` 中第 `i` 个单词的一个 **排列** ，那么我们称字符串 `t` 是字符串 `s` 的同位异构字符串。

- 比方说，`"acb dfe"` 是 `"abc def"` 的同位异构字符串，但是 `"def cab"` 和 `"adc bef"` 不是。

请你返回 `s` 的同位异构字符串的数目，由于答案可能很大，请你将它对 `109 + 7` **取余** 后返回。

**示例 1：**

```
输入：s = "too hot"
输出：18
解释：输入字符串的一些同位异构字符串为 "too hot" ，"oot hot" ，"oto toh" ，"too toh" 以及 "too oht" 。
```

**示例 2：**

```
输入：s = "aa"
输出：1
解释：输入字符串只有一个同位异构字符串。
```

**提示：**

- `1 <= s.length <= 105`
- `s` 只包含小写英文字母和空格 `' '` 。
- 相邻单词之间由单个空格隔开。

## English Statement

You are given a string `s` containing one or more words. Every consecutive pair of words is separated by a single space `' '`.

A string `t` is an **anagram** of string `s` if the `ith` word of `t` is a **permutation** of the `ith` word of `s`.

- For example, `"acb dfe"` is an anagram of `"abc def"`, but `"def cab"` and `"adc bef"` are not.

Return *the number of **distinct anagrams** of* `s`. Since the answer may be very large, return it **modulo** `109 + 7`.

**Example 1:**

```
Input: s = "too hot"
Output: 18
Explanation: Some of the anagrams of the given string are "too hot", "oot hot", "oto toh", "too toh", and "too oht".
```

**Example 2:**

```
Input: s = "aa"
Output: 1
Explanation: There is only one anagram possible for the given string.
```

**Constraints:**

- `1 <= s.length <= 105`
- `s` consists of lowercase English letters and spaces `' '`.
- There is single space between consecutive words.

## Hints

- For each word, can you count the number of permutations possible if all characters are distinct?
- How to reduce overcounting when letters are repeated?
- The product of the counts of distinct permutations of all words will give the final answer.

## Similar Questions

- [字母异位词分组](https://leetcode.cn/problems/group-anagrams/) (Medium)
- [统计为蚁群构筑房间的不同顺序](https://leetcode.cn/problems/count-ways-to-build-rooms-in-an-ant-colony/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def countAnagrams(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countAnagrams(string s) {
        
    }
};
```
