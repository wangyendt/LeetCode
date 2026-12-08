---
id: "131"
slug: "palindrome-partitioning"
difficulty: "Medium"
category: "Algorithms"
tags: ["string","dynamic-programming","backtracking"]
ac_rate: 74.992513061499
likes: 2281
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/palindrome-partitioning/"
leetcode_com_url: "https://leetcode.com/problems/palindrome-partitioning/"
---

# 131. 分割回文串 / Palindrome Partitioning

## 中文题目

给你一个字符串 `s`，请你将 `s` 分割成一些 子串，使每个子串都是 **回文串** 。返回 `s` 所有可能的分割方案。

**示例 1：**

```
输入：s = "aab"
输出：[["a","a","b"],["aa","b"]]
```

**示例 2：**

```
输入：s = "a"
输出：[["a"]]
```

**提示：**

- `1 <= s.length <= 16`
- `s` 仅由小写英文字母组成

## English Statement

Given a string `s`, partition `s` such that every substring of the partition is a **palindrome**. Return *all possible palindrome partitioning of* `s`.

**Example 1:**

```
Input: s = "aab"
Output: [["a","a","b"],["aa","b"]]
```

**Example 2:**

```
Input: s = "a"
Output: [["a"]]
```

**Constraints:**

- `1 <= s.length <= 16`
- `s` contains only lowercase English letters.

## Hints

_No hints available._

## Similar Questions

- [分割回文串 II](https://leetcode.cn/problems/palindrome-partitioning-ii/) (Hard)
- [分割回文串 IV](https://leetcode.cn/problems/palindrome-partitioning-iv/) (Hard)
- [不重叠回文子字符串的最大数目](https://leetcode.cn/problems/maximum-number-of-non-overlapping-palindrome-substrings/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def partition(self, s: str) -> list[list[str]]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<string>> partition(string s) {
        
    }
};
```
