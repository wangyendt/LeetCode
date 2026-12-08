---
id: "792"
slug: "number-of-matching-subsequences"
difficulty: "Medium"
category: "Algorithms"
tags: ["trie","array","hash-table","string","binary-search","dynamic-programming","sorting"]
ac_rate: 51.1284956388814
likes: 446
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/number-of-matching-subsequences/"
leetcode_com_url: "https://leetcode.com/problems/number-of-matching-subsequences/"
---

# 792. 匹配子序列的单词数 / Number of Matching Subsequences

## 中文题目

给定字符串 `s` 和字符串数组 `words`, 返回 *`words[i]` 中是`s`的子序列的单词个数* 。

字符串的 **子序列** 是从原始字符串中生成的新字符串，可以从中删去一些字符(可以是none)，而不改变其余字符的相对顺序。

- 例如， `“ace”` 是 `“abcde”` 的子序列。

**示例 1:**

```
输入: s = "abcde", words = ["a","bb","acd","ace"]
输出: 3
解释: 有三个是 s 的子序列的单词: "a", "acd", "ace"。
```

**Example 2:**

```
输入: s = "dsahjpjauf", words = ["ahjpjau","ja","ahbwzgqnuk","tnmlanowax"]
输出: 2
```

**提示:**

- `1 <= s.length <= 5 * 104`
- `1 <= words.length <= 5000`
- `1 <= words[i].length <= 50`
- `words[i]`和 s 都只由小写字母组成。

​​​​

## English Statement

Given a string `s` and an array of strings `words`, return *the number of* `words[i]` *that is a subsequence of* `s`.

A **subsequence** of a string is a new string generated from the original string with some characters (can be none) deleted without changing the relative order of the remaining characters.

- For example, `"ace"` is a subsequence of `"abcde"`.

**Example 1:**

```
Input: s = "abcde", words = ["a","bb","acd","ace"]
Output: 3
Explanation: There are three strings in words that are a subsequence of s: "a", "acd", "ace".
```

**Example 2:**

```
Input: s = "dsahjpjauf", words = ["ahjpjau","ja","ahbwzgqnuk","tnmlanowax"]
Output: 2
```

**Constraints:**

- `1 <= s.length <= 5 * 104`
- `1 <= words.length <= 5000`
- `1 <= words[i].length <= 50`
- `s` and `words[i]` consist of only lowercase English letters.

## Hints

_No hints available._

## Similar Questions

- [判断子序列](https://leetcode.cn/problems/is-subsequence/) (Easy)
- [形成字符串的最短路径](https://leetcode.cn/problems/shortest-way-to-form-string/) (Medium)
- [统计字符串中的元音子字符串](https://leetcode.cn/problems/count-vowel-substrings-of-a-string/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def numMatchingSubseq(self, s: str, words: list[str]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numMatchingSubseq(string s, vector<string>& words) {
        
    }
};
```
