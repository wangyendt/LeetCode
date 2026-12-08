---
id: "916"
slug: "word-subsets"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","string"]
ac_rate: 48.95631256304803
likes: 115
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/word-subsets/"
leetcode_com_url: "https://leetcode.com/problems/word-subsets/"
---

# 916. 单词子集 / Word Subsets

## 中文题目

给你两个字符串数组 `words1` 和 `words2`。

现在，如果 `b` 中的每个字母都出现在 `a` 中，**包括重复出现的字母**，那么称字符串 `b` 是字符串 `a` 的 **子集** 。

- 例如，`"wrr"` 是 `"warrior"` 的子集，但不是 `"world"` 的子集。

如果对 `words2` 中的每一个单词 `b`，`b` 都是 `a` 的子集，那么我们称 `words1` 中的单词 `a` 是 **通用单词** 。

以数组形式返回 `words1` 中所有的 **通用** 单词。你可以按 **任意顺序** 返回答案。

**示例 1：**

**输入：**words1 = \["amazon","apple","facebook","google","leetcode"\], words2 = \["e","o"\]

**输出：**\["facebook","google","leetcode"\]

**示例 2：**

**输入：**words1 = \["amazon","apple","facebook","google","leetcode"\], words2 = \["lc","eo"\]

**输出：**\["leetcode"\]

**示例 3：**

**输入：**words1 = \["acaac","cccbb","aacbb","caacc","bcbbb"\], words2 = \["c","cc","b"\]

**输出：**\["cccbb"\]

**提示：**

- `1 <= words1.length, words2.length <= 104`
- `1 <= words1[i].length, words2[i].length <= 10`
- `words1[i]` 和 `words2[i]` 仅由小写英文字母组成
- `words1` 中的所有字符串 **互不相同**

## English Statement

You are given two string arrays `words1` and `words2`.

A string `b` is a **subset** of string `a` if every letter in `b` occurs in `a` including multiplicity.

- For example, `"wrr"` is a subset of `"warrior"` but is not a subset of `"world"`.

A string `a` from `words1` is **universal** if for every string `b` in `words2`, `b` is a subset of `a`.

Return an array of all the **universal** strings in `words1`. You may return the answer in **any order**.

**Example 1:**

**Input:** words1 = \["amazon","apple","facebook","google","leetcode"\], words2 = \["e","o"\]

**Output:** \["facebook","google","leetcode"\]

**Example 2:**

**Input:** words1 = \["amazon","apple","facebook","google","leetcode"\], words2 = \["lc","eo"\]

**Output:** \["leetcode"\]

**Example 3:**

**Input:** words1 = \["acaac","cccbb","aacbb","caacc","bcbbb"\], words2 = \["c","cc","b"\]

**Output:** \["cccbb"\]

**Constraints:**

- `1 <= words1.length, words2.length <= 104`
- `1 <= words1[i].length, words2[i].length <= 10`
- `words1[i]` and `words2[i]` consist only of lowercase English letters.
- All the strings of `words1` are **unique**.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def wordSubsets(self, words1: list[str], words2: list[str]) -> list[str]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<string> wordSubsets(vector<string>& words1, vector<string>& words2) {
        
    }
};
```
