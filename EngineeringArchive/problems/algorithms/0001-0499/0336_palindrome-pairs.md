---
id: "336"
slug: "palindrome-pairs"
difficulty: "Hard"
category: "Algorithms"
tags: ["trie","array","hash-table","string","hash-function"]
ac_rate: 38.31817277186575
likes: 435
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/palindrome-pairs/"
leetcode_com_url: "https://leetcode.com/problems/palindrome-pairs/"
---

# 336. 回文对 / Palindrome Pairs

## 中文题目

给定一个由唯一字符串构成的 **0 索引** 数组 `words` 。

**回文对** 是一对整数 `(i, j)` ，满足以下条件：

- `0 <= i, j < words.length`，
- `i != j` ，并且
- `words[i] + words[j]`（两个字符串的连接）是一个回文串。

返回一个数组，它包含 `words` 中所有满足 **回文对** 条件的字符串。

你必须设计一个时间复杂度为 `O(sum of words[i].length)` 的算法。

**示例 1：**

```
输入：words = ["abcd","dcba","lls","s","sssll"]
输出：[[0,1],[1,0],[3,2],[2,4]] 
解释：可拼接成的回文串为 ["dcbaabcd","abcddcba","slls","llssssll"]
```

**示例 2：**

```
输入：words = ["bat","tab","cat"]
输出：[[0,1],[1,0]] 
解释：可拼接成的回文串为 ["battab","tabbat"]
```

**示例 3：**

```
输入：words = ["a",""]
输出：[[0,1],[1,0]]
```

**提示：**

- `1 <= words.length <= 5000`
- `0 <= words[i].length <= 300`
- `words[i]` 由小写英文字母组成

## English Statement

You are given a **0-indexed** array of **unique** strings `words`.

A **palindrome pair** is a pair of integers `(i, j)` such that:

- `0 <= i, j < words.length`,
- `i != j`, and
- `words[i] + words[j]` (the concatenation of the two strings) is a palindrome.

Return *an array of all the **palindrome pairs** of* `words`.

You must write an algorithm with `O(sum of words[i].length)` runtime complexity.

**Example 1:**

```
Input: words = ["abcd","dcba","lls","s","sssll"]
Output: [[0,1],[1,0],[3,2],[2,4]]
Explanation: The palindromes are ["abcddcba","dcbaabcd","slls","llssssll"]
```

**Example 2:**

```
Input: words = ["bat","tab","cat"]
Output: [[0,1],[1,0]]
Explanation: The palindromes are ["battab","tabbat"]
```

**Example 3:**

```
Input: words = ["a",""]
Output: [[0,1],[1,0]]
Explanation: The palindromes are ["a","a"]
```

**Constraints:**

- `1 <= words.length <= 5000`
- `0 <= words[i].length <= 300`
- `words[i]` consists of lowercase English letters.

## Hints

- Checking every two pairs will exceed the time limit. It will be O(n^2 \* k). We need a faster way.
- If we hash every string in the array, how can we check if two pairs form a palindrome after the concatenation?
- We can check every string in words and consider it as words\[j\] (i.e., the suffix of the target palindrome). We can check if there is a hash of string that can be the prefix to make it a palindrome.

## Similar Questions

- [最长回文子串](https://leetcode.cn/problems/longest-palindromic-substring/) (Medium)
- [最短回文串](https://leetcode.cn/problems/shortest-palindrome/) (Hard)
- [连接两字母单词得到的最长回文串](https://leetcode.cn/problems/longest-palindrome-by-concatenating-two-letter-words/) (Medium)
- [最大字符串配对数目](https://leetcode.cn/problems/find-maximum-number-of-string-pairs/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def palindromePairs(self, words: list[str]) -> list[list[int]]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<int>> palindromePairs(vector<string>& words) {
        
    }
};
```
