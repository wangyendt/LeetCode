---
id: "472"
slug: "concatenated-words"
difficulty: "Hard"
category: "Algorithms"
tags: ["depth-first-search","trie","array","string","dynamic-programming","sorting"]
ac_rate: 52.54108190451496
likes: 351
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/concatenated-words/"
leetcode_com_url: "https://leetcode.com/problems/concatenated-words/"
---

# 472. 连接词 / Concatenated Words

## 中文题目

给你一个 **不含重复** 单词的字符串数组 `words` ，请你找出并返回 `words` 中的所有 **连接词** 。

**连接词** 定义为：一个完全由给定数组中的至少两个较短单词（不一定是不同的两个单词）组成的字符串。

**示例 1：**

```
输入：words = ["cat","cats","catsdogcats","dog","dogcatsdog","hippopotamuses","rat","ratcatdogcat"]
输出：["catsdogcats","dogcatsdog","ratcatdogcat"]
解释："catsdogcats" 由 "cats", "dog" 和 "cats" 组成; 
     "dogcatsdog" 由 "dog", "cats" 和 "dog" 组成; 
     "ratcatdogcat" 由 "rat", "cat", "dog" 和 "cat" 组成。
```

**示例 2：**

```
输入：words = ["cat","dog","catdog"]
输出：["catdog"]
```

**提示：**

- `1 <= words.length <= 104`
- `1 <= words[i].length <= 30`
- `words[i]` 仅由小写英文字母组成。
- `words` 中的所有字符串都是 **唯一** 的。
- `1 <= sum(words[i].length) <= 105`

## English Statement

Given an array of strings `words` (**without duplicates**), return *all the **concatenated words** in the given list of* `words`.

A **concatenated word** is defined as a string that is comprised entirely of at least two shorter words (not necessarily distinct) in the given array.

**Example 1:**

```
Input: words = ["cat","cats","catsdogcats","dog","dogcatsdog","hippopotamuses","rat","ratcatdogcat"]
Output: ["catsdogcats","dogcatsdog","ratcatdogcat"]
Explanation: "catsdogcats" can be concatenated by "cats", "dog" and "cats"; 
"dogcatsdog" can be concatenated by "dog", "cats" and "dog"; 
"ratcatdogcat" can be concatenated by "rat", "cat", "dog" and "cat".
```

**Example 2:**

```
Input: words = ["cat","dog","catdog"]
Output: ["catdog"]
```

**Constraints:**

- `1 <= words.length <= 104`
- `1 <= words[i].length <= 30`
- `words[i]` consists of only lowercase English letters.
- All the strings of `words` are **unique**.
- `1 <= sum(words[i].length) <= 105`

## Hints

_No hints available._

## Similar Questions

- [单词拆分 II](https://leetcode.cn/problems/word-break-ii/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def findAllConcatenatedWordsInADict(self, words: list[str]) -> list[str]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<string> findAllConcatenatedWordsInADict(vector<string>& words) {
        
    }
};
```
