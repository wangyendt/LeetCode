---
id: "3856"
slug: "trim-trailing-vowels"
difficulty: "Easy"
category: "Algorithms"
tags: ["string"]
ac_rate: 79.96223743214539
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/trim-trailing-vowels/"
leetcode_com_url: "https://leetcode.com/problems/trim-trailing-vowels/"
---

# 3856. 移除尾部元音字母 / Trim Trailing Vowels

## 中文题目

给定一个由小写英文字母组成的字符串 `s`。

返回移除字符串 `s` 尾部 **所有****元音字母** 后得到的字符串。

元音字母包括字符 `'a'`、`'e'`、`'i'`、`'o'` 和 `'u'`。

**示例 1：**

**输入：** s = "idea"

**输出：** "id"

**解释：**

移除 `"idea"` 后，得到字符串 `"id"`。

**示例 2：**

**输入：** s = "day"

**输出：** "day"

**解释：**

字符串 `"day"` 尾部没有元音字母。

**示例 3：**

**输入：** s = "aeiou"

**输出：** ""

**解释：**

移除 `"aeiou"` 后，得到字符串 `""`。

**提示：**

- `1 <= s.length <= 100`
- `s` 仅由小写英文字母组成。

## English Statement

You are given a string `s` that consists of lowercase English letters.

Return the string obtained by removing **all** trailing **vowels** from `s`.

The **vowels** consist of the characters `'a'`, `'e'`, `'i'`, `'o'`, and `'u'`.

**Example 1:**

**Input:** s = "idea"

**Output:** "id"

**Explanation:**

Removing `"idea"`, we obtain the string `"id"`.

**Example 2:**

**Input:** s = "day"

**Output:** "day"

**Explanation:**

There are no trailing vowels in the string `"day"`.

**Example 3:**

**Input:** s = "aeiou"

**Output:** ""

**Explanation:**

Removing `"aeiou"`, we obtain the string `""`.

**Constraints:**

- `1 <= s.length <= 100`
- `s` consists of only lowercase English letters.

## Hints

- Simulate; pop the last character as long as it is a vowel.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def trimTrailingVowels(self, s: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string trimTrailingVowels(string s) {
        
    }
};
```
