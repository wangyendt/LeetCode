---
id: "1455"
slug: "check-if-a-word-occurs-as-a-prefix-of-any-word-in-a-sentence"
difficulty: "Easy"
category: "Algorithms"
tags: ["two-pointers","string","string-matching"]
ac_rate: 64.24102391027805
likes: 100
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/check-if-a-word-occurs-as-a-prefix-of-any-word-in-a-sentence/"
leetcode_com_url: "https://leetcode.com/problems/check-if-a-word-occurs-as-a-prefix-of-any-word-in-a-sentence/"
---

# 1455. 检查单词是否为句中其他单词的前缀 / Check If a Word Occurs As a Prefix of Any Word in a Sentence

## 中文题目

给你一个字符串 `sentence` 作为句子并指定检索词为 `searchWord` ，其中句子由若干用 **单个空格** 分隔的单词组成。请你检查检索词 `searchWord` 是否为句子 `sentence` 中任意单词的前缀。

如果 `searchWord` 是某一个单词的前缀，则返回句子 `sentence` 中该单词所对应的下标（**下标从 1 开始**）。如果 `searchWord` 是多个单词的前缀，则返回匹配的第一个单词的下标（**最小下标**）。如果 `searchWord` 不是任何单词的前缀，则返回 `-1` 。

字符串 `s` 的 **前缀** 是 `s` 的任何前导连续子字符串。

**示例 1：**

```
输入：sentence = "i love eating burger", searchWord = "burg"
输出：4
解释："burg" 是 "burger" 的前缀，而 "burger" 是句子中第 4 个单词。
```

**示例 2：**

```
输入：sentence = "this problem is an easy problem", searchWord = "pro"
输出：2
解释："pro" 是 "problem" 的前缀，而 "problem" 是句子中第 2 个也是第 6 个单词，但是应该返回最小下标 2 。
```

**示例 3：**

```
输入：sentence = "i am tired", searchWord = "you"
输出：-1
解释："you" 不是句子中任何单词的前缀。

```

**提示：**

- `1 <= sentence.length <= 100`
- `1 <= searchWord.length <= 10`
- `sentence` 由小写英文字母和空格组成。
- `searchWord` 由小写英文字母组成。

## English Statement

Given a `sentence` that consists of some words separated by a **single space**, and a `searchWord`, check if `searchWord` is a prefix of any word in `sentence`.

Return *the index of the word in* `sentence` *(**1-indexed**) where* `searchWord` *is a prefix of this word*. If `searchWord` is a prefix of more than one word, return the index of the first word **(minimum index)**. If there is no such word return `-1`.

A **prefix** of a string `s` is any leading contiguous substring of `s`.

**Example 1:**

```
Input: sentence = "i love eating burger", searchWord = "burg"
Output: 4
Explanation: "burg" is prefix of "burger" which is the 4th word in the sentence.
```

**Example 2:**

```
Input: sentence = "this problem is an easy problem", searchWord = "pro"
Output: 2
Explanation: "pro" is prefix of "problem" which is the 2nd and the 6th word in the sentence, but we return 2 as it's the minimal index.
```

**Example 3:**

```
Input: sentence = "i am tired", searchWord = "you"
Output: -1
Explanation: "you" is not a prefix of any word in the sentence.
```

**Constraints:**

- `1 <= sentence.length <= 100`
- `1 <= searchWord.length <= 10`
- `sentence` consists of lowercase English letters and spaces.
- `searchWord` consists of lowercase English letters.

## Hints

- First extract the words of the sentence.
- Check for each word if searchWord occurs at index 0, if so return the index of this word (1-indexed)
- If searchWord doesn't exist as a prefix of any word return the default value (-1).

## Similar Questions

- [统计包含给定前缀的字符串](https://leetcode.cn/problems/counting-words-with-a-given-prefix/) (Easy)
- [统计是给定字符串前缀的字符串数目](https://leetcode.cn/problems/count-prefixes-of-a-given-string/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def isPrefixOfWord(self, sentence: str, searchWord: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int isPrefixOfWord(string sentence, string searchWord) {
        
    }
};
```
