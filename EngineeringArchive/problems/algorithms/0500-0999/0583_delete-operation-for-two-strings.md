---
id: "583"
slug: "delete-operation-for-two-strings"
difficulty: "Medium"
category: "Algorithms"
tags: ["string","dynamic-programming","longest-common-subsequence"]
ac_rate: 68.84330189436865
likes: 777
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/delete-operation-for-two-strings/"
leetcode_com_url: "https://leetcode.com/problems/delete-operation-for-two-strings/"
---

# 583. 两个字符串的删除操作 / Delete Operation for Two Strings

## 中文题目

给定两个单词 `word1` 和 `word2` ，返回使得 `word1` 和  `word2` **相同**所需的**最小步数**。

**每步** 可以删除任意一个字符串中的一个字符。

**示例 1：**

```
输入: word1 = "sea", word2 = "eat"
输出: 2
解释: 第一步将 "sea" 变为 "ea" ，第二步将 "eat "变为 "ea"
```

**示例 2:**

```
输入：word1 = "leetcode", word2 = "etco"
输出：4
```

**提示：**

- `1 <= word1.length, word2.length <= 500`
- `word1` 和 `word2` 只包含小写英文字母

## English Statement

Given two strings `word1` and `word2`, return *the minimum number of **steps** required to make* `word1` *and* `word2` *the same*.

In one **step**, you can delete exactly one character in either string.

**Example 1:**

```
Input: word1 = "sea", word2 = "eat"
Output: 2
Explanation: You need one step to make "sea" to "ea" and another step to make "eat" to "ea".
```

**Example 2:**

```
Input: word1 = "leetcode", word2 = "etco"
Output: 4
```

**Constraints:**

- `1 <= word1.length, word2.length <= 500`
- `word1` and `word2` consist of only lowercase English letters.

## Hints

_No hints available._

## Similar Questions

- [编辑距离](https://leetcode.cn/problems/edit-distance/) (Medium)
- [两个字符串的最小ASCII删除和](https://leetcode.cn/problems/minimum-ascii-delete-sum-for-two-strings/) (Medium)
- [最长公共子序列](https://leetcode.cn/problems/longest-common-subsequence/) (Medium)
- [使三个字符串相等](https://leetcode.cn/problems/make-three-strings-equal/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minDistance(string word1, string word2) {
        
    }
};
```
