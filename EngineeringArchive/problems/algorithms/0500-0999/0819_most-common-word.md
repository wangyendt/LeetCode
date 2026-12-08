---
id: "819"
slug: "most-common-word"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","string","counting"]
ac_rate: 46.005798870746226
likes: 255
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/most-common-word/"
leetcode_com_url: "https://leetcode.com/problems/most-common-word/"
---

# 819. 最常见的单词 / Most Common Word

## 中文题目

给你一个字符串 `paragraph` 和一个表示禁用词的字符串数组 `banned` ，返回出现频率最高的非禁用词。题目数据 **保证** 至少存在一个非禁用词，且答案 **唯一** 。

`paragraph` 中的单词 **不区分大小写** ，答案应以 **小写** 形式返回。

**注意** 单词不包含标点符号。

**示例 1：**

```
输入：paragraph = "Bob hit a ball, the hit BALL flew far after it was hit.", banned = ["hit"]
输出："ball"
解释：
"hit" 出现了 3 次，但它是禁用词。
"ball" 出现了两次（没有其他单词出现这么多次），因此它是段落中出现频率最高的非禁用词。
请注意，段落中的单词不区分大小写，
标点符号会被忽略（即使它们紧挨着单词，如 "ball,"），
并且尽管 "hit" 出现的次数更多，但它不能作为答案，因为它是禁用词。
```

**示例 2：**

```
输入：paragraph = "a.", banned = []
输出："a"
```

**提示：**

- `1 <= paragraph.length <= 1000`
- `paragraph` 由英文字母、空格 `' '`、和以下符号组成：`"!?',;."`
- `0 <= banned.length <= 100`
- `1 <= banned[i].length <= 10`
- `banned[i]` 仅由小写英文字母组成

## English Statement

Given a string `paragraph` and a string array of the banned words `banned`, return *the most frequent word that is not banned*. It is **guaranteed** there is **at least one word** that is not banned, and that the answer is **unique**.

The words in `paragraph` are **case-insensitive** and the answer should be returned in **lowercase**.

**Note** that words can not contain punctuation symbols.

**Example 1:**

```
Input: paragraph = "Bob hit a ball, the hit BALL flew far after it was hit.", banned = ["hit"]
Output: "ball"
Explanation: 
"hit" occurs 3 times, but it is a banned word.
"ball" occurs twice (and no other word does), so it is the most frequent non-banned word in the paragraph. 
Note that words in the paragraph are not case sensitive,
that punctuation is ignored (even if adjacent to words, such as "ball,"), 
and that "hit" isn't the answer even though it occurs more because it is banned.
```

**Example 2:**

```
Input: paragraph = "a.", banned = []
Output: "a"
```

**Constraints:**

- `1 <= paragraph.length <= 1000`
- paragraph consists of English letters, space `' '`, or one of the symbols: `"!?',;."`.
- `0 <= banned.length <= 100`
- `1 <= banned[i].length <= 10`
- `banned[i]` consists of only lowercase English letters.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def mostCommonWord(self, paragraph: str, banned: list[str]) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string mostCommonWord(string paragraph, vector<string>& banned) {
        
    }
};
```
