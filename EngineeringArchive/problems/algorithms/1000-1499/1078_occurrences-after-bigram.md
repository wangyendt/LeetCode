---
id: "1078"
slug: "occurrences-after-bigram"
difficulty: "Easy"
category: "Algorithms"
tags: ["string"]
ac_rate: 65.23921591992374
likes: 83
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/occurrences-after-bigram/"
leetcode_com_url: "https://leetcode.com/problems/occurrences-after-bigram/"
---

# 1078. Bigram 分词 / Occurrences After Bigram

## 中文题目

给出第一个词 `first` 和第二个词 `second`，考虑在某些文本 `text` 中可能以 `"first second third"` 形式出现的情况，其中 `second` 紧随 `first` 出现，`third` 紧随 `second` 出现。

对于每种这样的情况，将第三个词 "`third`" 添加到答案中，并返回答案。

**示例 1：**

```
输入：text = "alice is a good girl she is a good student", first = "a", second = "good"
输出：["girl","student"]
```

**示例 2：**

```
输入：text = "we will we will rock you", first = "we", second = "will"
输出：["we","rock"]
```

**提示：**

- `1 <= text.length <= 1000`
- `text` 由小写英文字母和空格组成
- `text` 中的所有单词之间都由 **单个空格字符** 分隔
- `1 <= first.length, second.length <= 10`
- `first` 和 `second` 由小写英文字母组成
- `text` 不包含任何前缀或尾随空格。

## English Statement

Given two strings `first` and `second`, consider occurrences in some text of the form `"first second third"`, where `second` comes immediately after `first`, and `third` comes immediately after `second`.

Return *an array of all the words* `third` *for each occurrence of* `"first second third"`.

**Example 1:**

```
Input: text = "alice is a good girl she is a good student", first = "a", second = "good"
Output: ["girl","student"]
```

**Example 2:**

```
Input: text = "we will we will rock you", first = "we", second = "will"
Output: ["we","rock"]
```

**Constraints:**

- `1 <= text.length <= 1000`
- `text` consists of lowercase English letters and spaces.
- All the words in `text` are separated by **a single space**.
- `1 <= first.length, second.length <= 10`
- `first` and `second` consist of lowercase English letters.
- `text` will not have any leading or trailing spaces.

## Hints

- Split the string into words, then look at adjacent triples of words.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def findOcurrences(self, text: str, first: str, second: str) -> list[str]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<string> findOcurrences(string text, string first, string second) {
        
    }
};
```
