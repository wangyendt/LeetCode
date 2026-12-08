---
id: "3295"
slug: "report-spam-message"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","string"]
ac_rate: 45.86509512523221
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/report-spam-message/"
leetcode_com_url: "https://leetcode.com/problems/report-spam-message/"
---

# 3295. 举报垃圾信息 / Report Spam Message

## 中文题目

给你一个字符串数组 `message` 和一个字符串数组 `bannedWords`。

如果数组中 **至少** 存在两个单词与 `bannedWords` 中的任一单词 **完全相同**，则该数组被视为 **垃圾信息**。

如果数组 `message` 是垃圾信息，则返回 `true`；否则返回 `false`。

**示例 1：**

**输入：** message = \["hello","world","leetcode"\], bannedWords = \["world","hello"\]

**输出：** true

**解释：**

数组 `message` 中的 `"hello"` 和 `"world"` 都出现在数组 `bannedWords` 中。

**示例 2：**

**输入：** message = \["hello","programming","fun"\], bannedWords = \["world","programming","leetcode"\]

**输出：** false

**解释：**

数组 `message` 中只有一个单词（`"programming"`）出现在数组 `bannedWords` 中。

**提示：**

- `1 <= message.length, bannedWords.length <= 105`
- `1 <= message[i].length, bannedWords[i].length <= 15`
- `message[i]` 和 `bannedWords[i]` 都只由小写英文字母组成。

## English Statement

You are given an array of strings `message` and an array of strings `bannedWords`.

An array of words is considered **spam** if there are **at least** two words in it that **exactly** match any word in `bannedWords`.

Return `true` if the array `message` is spam, and `false` otherwise.

**Example 1:**

**Input:** message = \["hello","world","leetcode"\], bannedWords = \["world","hello"\]

**Output:** true

**Explanation:**

The words `"hello"` and `"world"` from the `message` array both appear in the `bannedWords` array.

**Example 2:**

**Input:** message = \["hello","programming","fun"\], bannedWords = \["world","programming","leetcode"\]

**Output:** false

**Explanation:**

Only one word from the `message` array (`"programming"`) appears in the `bannedWords` array.

**Constraints:**

- `1 <= message.length, bannedWords.length <= 105`
- `1 <= message[i].length, bannedWords[i].length <= 15`
- `message[i]` and `bannedWords[i]` consist only of lowercase English letters.

## Hints

- Use hash set.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def reportSpam(self, message: List[str], bannedWords: List[str]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool reportSpam(vector<string>& message, vector<string>& bannedWords) {
        
    }
};
```
