---
id: "720"
slug: "longest-word-in-dictionary"
difficulty: "Medium"
category: "Algorithms"
tags: ["trie","array","hash-table","string","sorting"]
ac_rate: 52.94973754819664
likes: 370
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/longest-word-in-dictionary/"
leetcode_com_url: "https://leetcode.com/problems/longest-word-in-dictionary/"
---

# 720. 词典中最长的单词 / Longest Word in Dictionary

## 中文题目

给出一个字符串数组 `words` 组成的一本英语词典。返回能够通过 `words` 中其它单词逐步添加一个字母来构造得到的 `words` 中最长的单词。

若其中有多个可行的答案，则返回答案中字典序最小的单词。若无答案，则返回空字符串。

请注意，单词应该从左到右构建，每个额外的字符都添加到前一个单词的结尾。

**示例 1：**

```
输入：words = ["w","wo","wor","worl", "world"]
输出："world"
解释： 单词"world"可由"w", "wo", "wor", 和 "worl"逐步添加一个字母组成。
```

**示例 2：**

```
输入：words = ["a", "banana", "app", "appl", "ap", "apply", "apple"]
输出："apple"
解释："apply" 和 "apple" 都能由词典中的单词组成。但是 "apple" 的字典序小于 "apply" 
```

**提示：**

- `1 <= words.length <= 1000`
- `1 <= words[i].length <= 30`
- 所有输入的字符串 `words[i]` 都只包含小写字母。

## English Statement

Given an array of strings `words` representing an English Dictionary, return *the longest word in* `words` *that can be built one character at a time by other words in* `words`.

If there is more than one possible answer, return the longest word with the smallest lexicographical order. If there is no answer, return the empty string.

Note that the word should be built from left to right with each additional character being added to the end of a previous word.

**Example 1:**

```
Input: words = ["w","wo","wor","worl","world"]
Output: "world"
Explanation: The word "world" can be built one character at a time by "w", "wo", "wor", and "worl".
```

**Example 2:**

```
Input: words = ["a","banana","app","appl","ap","apply","apple"]
Output: "apple"
Explanation: Both "apply" and "apple" can be built from other words in the dictionary. However, "apple" is lexicographically smaller than "apply".
```

**Constraints:**

- `1 <= words.length <= 1000`
- `1 <= words[i].length <= 30`
- `words[i]` consists of lowercase English letters.

## Hints

- For every word in the input list, we can check whether all prefixes of that word are in the input list by using a Set.

## Similar Questions

- [通过删除字母匹配到字典里最长单词](https://leetcode.cn/problems/longest-word-in-dictionary-through-deleting/) (Medium)
- [实现一个魔法字典](https://leetcode.cn/problems/implement-magic-dictionary/) (Medium)
- [包含所有前缀的最长单词](https://leetcode.cn/problems/longest-word-with-all-prefixes/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def longestWord(self, words: list[str]) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string longestWord(vector<string>& words) {
        
    }
};
```
