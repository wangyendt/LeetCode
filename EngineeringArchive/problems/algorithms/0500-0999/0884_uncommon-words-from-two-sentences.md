---
id: "884"
slug: "uncommon-words-from-two-sentences"
difficulty: "Easy"
category: "Algorithms"
tags: ["hash-table","string","counting"]
ac_rate: 71.7062710911136
likes: 209
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/uncommon-words-from-two-sentences/"
leetcode_com_url: "https://leetcode.com/problems/uncommon-words-from-two-sentences/"
---

# 884. 两句话中的不常见单词 / Uncommon Words from Two Sentences

## 中文题目

**句子** 是一串由空格分隔的单词。每个 **单词** 仅由小写字母组成。

如果某个单词在其中一个句子中恰好出现一次，在另一个句子中却 **没有出现** ，那么这个单词就是 **不常见的** 。

给你两个 **句子** `s1` 和 `s2` ，返回所有 **不常用单词** 的列表。返回列表中单词可以按 **任意顺序** 组织。

**示例 1：**

```
输入：s1 = "this apple is sweet", s2 = "this apple is sour"
输出：["sweet","sour"]
```

**示例 2：**

```
输入：s1 = "apple apple", s2 = "banana"
输出：["banana"]
```

**提示：**

- `1 <= s1.length, s2.length <= 200`
- `s1` 和 `s2` 由小写英文字母和空格组成
- `s1` 和 `s2` 都不含前导或尾随空格
- `s1` 和 `s2` 中的所有单词间均由单个空格分隔

## English Statement

A **sentence** is a string of single-space separated words where each word consists only of lowercase letters.

A word is **uncommon** if it appears exactly once in one of the sentences, and **does not appear** in the other sentence.

Given two **sentences** `s1` and `s2`, return *a list of all the **uncommon words***. You may return the answer in **any order**.

**Example 1:**

**Input:** s1 = "this apple is sweet", s2 = "this apple is sour"

**Output:** \["sweet","sour"\]

**Explanation:**

The word `"sweet"` appears only in `s1`, while the word `"sour"` appears only in `s2`.

**Example 2:**

**Input:** s1 = "apple apple", s2 = "banana"

**Output:** \["banana"\]

**Constraints:**

- `1 <= s1.length, s2.length <= 200`
- `s1` and `s2` consist of lowercase English letters and spaces.
- `s1` and `s2` do not have leading or trailing spaces.
- All the words in `s1` and `s2` are separated by a single space.

## Hints

_No hints available._

## Similar Questions

- [统计出现过一次的公共字符串](https://leetcode.cn/problems/count-common-words-with-one-occurrence/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def uncommonFromSentences(self, s1: str, s2: str) -> list[str]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<string> uncommonFromSentences(string s1, string s2) {
        
    }
};
```
