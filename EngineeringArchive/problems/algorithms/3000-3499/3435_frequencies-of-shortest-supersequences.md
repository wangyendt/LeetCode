---
id: "3435"
slug: "frequencies-of-shortest-supersequences"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","graph","topological-sort","array","string","enumeration"]
ac_rate: 40.20579268292683
likes: 10
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/frequencies-of-shortest-supersequences/"
leetcode_com_url: "https://leetcode.com/problems/frequencies-of-shortest-supersequences/"
---

# 3435. 最短公共超序列的字母出现频率 / Frequencies of Shortest Supersequences

## 中文题目

给你一个字符串数组 `words` 。请你找到 `words` 所有 **最短公共超序列** ，且确保它们互相之间无法通过排列得到。

**最短公共超序列** 指的是一个字符串，`words` 中所有字符串都是它的子序列，且它的长度 **最短** 。

请你返回一个二维整数数组 `freqs` ，表示所有的最短公共超序列，其中 `freqs[i]` 是一个长度为 26 的数组，它依次表示一个最短公共超序列的所有小写英文字母的出现频率。你可以以任意顺序返回这个频率数组。

**排列** 指的是一个字符串中所有字母重新安排顺序以后得到的字符串。

一个 **子序列** 是从一个字符串中删除一些（也可以不删除）字符后，剩余字符不改变顺序连接得到的 **非空** 字符串。

**示例 1：**

**输入：**words = \["ab","ba"\]

**输出：**\[\[1,2,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0\],\[2,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0\]\]

**解释：**

两个最短公共超序列分别是 `"aba"` 和 `"bab"` 。输出分别是两者的字母出现频率。

**示例 2：**

**输入：**words = \["aa","ac"\]

**输出：**\[\[2,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0\]\]

**解释：**

两个最短公共超序列分别是 `"aac"` 和 `"aca"` 。由于它们互为排列，所以只保留 `"aac"` 。

**示例 3：**

**输入：**words = \["aa","bb","cc"\]

**输出：**\[\[2,2,2,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0\]\]

**解释：**

`"aabbcc"` 和它所有的排列都是最短公共超序列。

**提示：**

- `1 <= words.length <= 256`
- `words[i].length == 2`
- `words` 中所有字符串由不超过 16 个互不相同的小写英文字母组成。
- `words` 中的字符串互不相同。

## English Statement

You are given an array of strings `words`. Find all **shortest common supersequences (SCS)** of `words` that are not permutations of each other.

A **shortest common supersequence** is a string of **minimum** length that contains each string in `words` as a subsequence.

Return a 2D array of integers `freqs` that represent all the SCSs. Each `freqs[i]` is an array of size 26, representing the frequency of each letter in the lowercase English alphabet for a single SCS. You may return the frequency arrays in any order.

**Example 1:**

**Input:** words = \["ab","ba"\]

**Output:** \[\[1,2,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0\],\[2,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0\]\]

**Explanation:**

The two SCSs are `"aba"` and `"bab"`. The output is the letter frequencies for each one.

**Example 2:**

**Input:** words = \["aa","ac"\]

**Output:** \[\[2,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0\]\]

**Explanation:**

The two SCSs are `"aac"` and `"aca"`. Since they are permutations of each other, keep only `"aac"`.

**Example 3:**

**Input:** words = \["aa","bb","cc"\]

**Output:** \[\[2,2,2,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0\]\]

**Explanation:**

`"aabbcc"` and all its permutations are SCSs.

**Constraints:**

- `1 <= words.length <= 256`
- `words[i].length == 2`
- All strings in `words` will altogether be composed of no more than 16 unique lowercase letters.
- All strings in `words` are unique.

## Hints

- Each SCS contains at most 2 occurrences of each character. Why?
- Construct every subset of possible characters (1 or 2).
- Check if a supersequence could be constructed using Topological Sort.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def supersequences(self, words: List[str]) -> List[List[int]]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<int>> supersequences(vector<string>& words) {
        
    }
};
```
