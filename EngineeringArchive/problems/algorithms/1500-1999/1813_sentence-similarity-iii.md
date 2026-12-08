---
id: "1813"
slug: "sentence-similarity-iii"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","two-pointers","string"]
ac_rate: 41.764232457139386
likes: 116
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/sentence-similarity-iii/"
leetcode_com_url: "https://leetcode.com/problems/sentence-similarity-iii/"
---

# 1813. 句子相似性 III / Sentence Similarity III

## 中文题目

给定两个字符串 `sentence1` 和 `sentence2`，每个表示由一些单词组成的一个句子。句子是一系列由 **单个** 空格分隔的 **单词**，且开头和结尾没有多余空格。每个单词都只包含大写和小写英文字母。

如果两个句子 `s1` 和 `s2` ，可以通过往其中一个句子插入一个任意的句子（可以是空句子）而得到另一个句子，那么我们称这两个句子是 **相似的** 。**注意**，插入的句子必须与现有单词用空白隔开。

比方说，

- `s1 = "Hello Jane"` 与 `s2 = "Hello my name is Jane"`，我们可以往 `s1` 中 `"Hello"` 和 `"Jane"` 之间插入 `"my name is"` 得到 `s2` 。
- `s1 = "Frog cool"` 与 `s2 = "Frogs are cool"` 不是相似的，因为尽管往 `s1` 中插入 `"s are"`，它没有与 `"Frog"` 用空格隔开。

给你两个句子 `sentence1` 和 `sentence2` ，如果 `sentence1` 和 `sentence2` 是 **相似** 的，请你返回 `true` ，否则返回 `false` 。

**示例 1：**

**输入：**sentence1 = "My name is Haley", sentence2 = "My Haley"

**输出：**true

**解释：**可以往 `sentence2` 中 "My" 和 "Haley" 之间插入 "name is" ，得到 `sentence1` 。

**示例 2：**

**输入：**sentence1 = "of", sentence2 = "A lot of words"

**输出：**false

**解释：**没法往这两个句子中的一个句子只插入一个句子就得到另一个句子。

**示例 3：**

**输入：**sentence1 = "Eating right now", sentence2 = "Eating"

**输出：**true

**解释：**可以往 `sentence2` 的结尾插入 "right now" 得到 `sentence1` 。

**提示：**

- `1 <= sentence1.length, sentence2.length <= 100`
- `sentence1` 和 `sentence2` 都只包含大小写英文字母和空格。
- `sentence1` 和 `sentence2` 中的单词都只由单个空格隔开。

## English Statement

You are given two strings `sentence1` and `sentence2`, each representing a **sentence** composed of words. A sentence is a list of **words** that are separated by a **single** space with no leading or trailing spaces. Each word consists of only uppercase and lowercase English characters.

Two sentences `s1` and `s2` are considered **similar** if it is possible to insert an arbitrary sentence (*possibly empty*) inside one of these sentences such that the two sentences become equal. **Note** that the inserted sentence must be separated from existing words by spaces.

For example,

- `s1 = "Hello Jane"` and `s2 = "Hello my name is Jane"` can be made equal by inserting `"my name is"` between `"Hello"` and `"Jane"` in s1.
- `s1 = "Frog cool"` and `s2 = "Frogs are cool"` are **not** similar, since although there is a sentence `"s are"` inserted into `s1`, it is not separated from `"Frog"` by a space.

Given two sentences `sentence1` and `sentence2`, return **true** if `sentence1` and `sentence2` are **similar**. Otherwise, return **false**.

**Example 1:**

**Input:** sentence1 = "My name is Haley", sentence2 = "My Haley"

**Output:** true

**Explanation:**

`sentence2` can be turned to `sentence1` by inserting "name is" between "My" and "Haley".

**Example 2:**

**Input:** sentence1 = "of", sentence2 = "A lot of words"

**Output:** false

**Explanation:**

No single sentence can be inserted inside one of the sentences to make it equal to the other.

**Example 3:**

**Input:** sentence1 = "Eating right now", sentence2 = "Eating"

**Output:** true

**Explanation:**

`sentence2` can be turned to `sentence1` by inserting "right now" at the end of the sentence.

**Constraints:**

- `1 <= sentence1.length, sentence2.length <= 100`
- `sentence1` and `sentence2` consist of lowercase and uppercase English letters and spaces.
- The words in `sentence1` and `sentence2` are separated by a single space.

## Hints

- One way to look at it is to find one sentence as a concatenation of a prefix and suffix from the other sentence.
- Get the longest common prefix between them and the longest common suffix.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def areSentencesSimilar(self, sentence1: str, sentence2: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool areSentencesSimilar(string sentence1, string sentence2) {
        
    }
};
```
