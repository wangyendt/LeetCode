---
id: "面试题 17.15"
slug: "longest-word-lcci"
difficulty: "Medium"
category: "LCCI"
tags: ["trie","array","hash-table","string"]
ac_rate: 41.04724020487222
likes: 66
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/longest-word-lcci/"
leetcode_com_url: "https://leetcode.com/problems/longest-word-lcci/"
---

# 面试题 17.15. 最长单词 / Longest Word LCCI

## 中文题目

给定一组单词`words`，编写一个程序，找出其中的最长单词，且该单词由这组单词中的其他单词组合而成。若有多个长度相同的结果，返回其中字典序最小的一项，若没有符合要求的单词则返回空字符串。

**示例：**

```
输入： ["cat","banana","dog","nana","walk","walker","dogwalker"]
输出： "dogwalker"
解释： "dogwalker"可由"dog"和"walker"组成。
```

**提示：**

- `0 <= len(words) <= 200`
- `1 <= len(words[i]) <= 100`

## English Statement

Given a list of words, write a program to find the longest word made of other words in the list. If there are more than one answer, return the one that has smallest lexicographic order. If no answer, return an empty string.

**Example:**

```
Input:  ["cat","banana","dog","nana","walk","walker","dogwalker"]
Output:  "dogwalker"
Explanation:  "dogwalker" can be made of "dog" and "walker".
```

**Note:**

- `0 <= len(words) <= 200`
- `1 <= len(words[i]) <= 100`

## Hints

- 试着简化这个问题：如果你只需要知道由列表中其他两个单词组成的最长单词会如何？
- 如果只想知道由列表中其他两个单词组成的最长单词，那么可以遍历全部单词，从最长到最短，检查每个单词是否可以由其他两个单词组成。为了检查，我们可以将字符串从所有可能的位置分开。
- 将前面的想法扩展到多个单词的情况。我们能不能把每个单词都拆分为所有可能的形式?
- 当你得到非常低效的递归算法时，试着查找重复发生的子问题。

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def longestWord(self, words: List[str]) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string longestWord(vector<string>& words) {
        
    }
};
```
