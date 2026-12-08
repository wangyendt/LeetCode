---
id: "3136"
slug: "valid-word"
difficulty: "Easy"
category: "Algorithms"
tags: ["string"]
ac_rate: 54.42774357116986
likes: 25
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/valid-word/"
leetcode_com_url: "https://leetcode.com/problems/valid-word/"
---

# 3136. 有效单词 / Valid Word

## 中文题目

**有效单词** 需要满足以下几个条件：

- **至少** 包含 3 个字符。
- 由数字 0-9 和英文大小写字母组成。（不必包含所有这类字符。）
- **至少** 包含一个 **元音字母** 。
- **至少** 包含一个 **辅音字母** 。

给你一个字符串 `word` 。如果 `word` 是一个有效单词，则返回 `true` ，否则返回 `false` 。

**注意：**

- `'a'`、`'e'`、`'i'`、`'o'`、`'u'` 及其大写形式都属于 **元音字母** 。
- 英文中的 **辅音字母** 是指那些除元音字母之外的字母。

**示例 1：**

**输入：**word = "234Adas"

**输出：**true

**解释：**

这个单词满足所有条件。

**示例 2：**

**输入：**word = "b3"

**输出：**false

**解释：**

这个单词的长度少于 3 且没有包含元音字母。

**示例 3：**

**输入：**word = "a3$e"

**输出：**false

**解释：**

这个单词包含了 `'$'` 字符且没有包含辅音字母。

**提示：**

- `1 <= word.length <= 20`
- `word` 由英文大写和小写字母、数字、`'@'`、`'#'` 和 `'$'` 组成。

## English Statement

A word is considered **valid** if:

- It contains a **minimum** of 3 characters.
- It contains only digits (0-9), and English letters (uppercase and lowercase).
- It includes **at least** one **vowel**.
- It includes **at least** one **consonant**.

You are given a string `word`.

Return `true` if `word` is valid, otherwise, return `false`.

**Notes:**

- `'a'`, `'e'`, `'i'`, `'o'`, `'u'`, and their uppercases are **vowels**.
- A **consonant** is an English letter that is not a vowel.

**Example 1:**

**Input:** word = "234Adas"

**Output:** true

**Explanation:**

This word satisfies the conditions.

**Example 2:**

**Input:** word = "b3"

**Output:** false

**Explanation:**

The length of this word is fewer than 3, and does not have a vowel.

**Example 3:**

**Input:** word = "a3$e"

**Output:** false

**Explanation:**

This word contains a `'$'` character and does not have a consonant.

**Constraints:**

- `1 <= word.length <= 20`
- `word` consists of English uppercase and lowercase letters, digits, `'@'`, `'#'`, and `'$'`.

## Hints

- Use if-else to check all the conditions.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def isValid(self, word: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool isValid(string word) {
        
    }
};
```
