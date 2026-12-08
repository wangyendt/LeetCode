---
id: "3775"
slug: "reverse-words-with-same-vowel-count"
difficulty: "Medium"
category: "Algorithms"
tags: ["two-pointers","string","simulation"]
ac_rate: 67.6440976591996
likes: 6
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/reverse-words-with-same-vowel-count/"
leetcode_com_url: "https://leetcode.com/problems/reverse-words-with-same-vowel-count/"
---

# 3775. 反转元音数相同的单词 / Reverse Words With Same Vowel Count

## 中文题目

给你一个字符串 `s`，它由小写的英文单词组成，每个单词之间用一个空格隔开。

请确定 **第一个单词** 中的元音字母数。然后，对于每个 **后续单词** ，如果它们的元音字母数与第一个单词相同，则将它们 **反转** 。其余单词保持不变。

返回处理后的结果字符串。

元音字母包括 `'a'`, `'e'`, `'i'`, `'o'` 和 `'u'`。

**示例 1：**

**输入：** s = "cat and mice"

**输出：** "cat dna mice"

**解释：**

- 第一个单词 `"cat"` 包含 1 个元音字母。
- `"and"` 包含 1 个元音字母，因此将其反转为 `"dna"`。
- `"mice"` 包含 2 个元音字母，因此保持不变。
- 最终结果字符串为 `"cat dna mice"`。

**示例 2：**

**输入：** s = "book is nice"

**输出：** "book is ecin"

**解释：**

- 第一个单词 `"book"` 包含 2 个元音字母。
- `"is"` 包含 1 个元音字母，因此保持不变。
- `"nice"` 包含 2 个元音字母，因此将其反转为 `"ecin"`。
- 最终结果字符串为 `"book is ecin"`。

**示例 3：**

**输入：** s = "banana healthy"

**输出：** "banana healthy"

**解释：**

- 第一个单词 `"banana"` 包含 3 个元音字母。
- `"healthy"` 包含 2 个元音字母，因此保持不变。
- 最终结果字符串为 `"banana healthy"`。

**提示：**

- `1 <= s.length <= 105`
- `s` 仅由小写的英文字母和空格组成。
- `s` 中的单词由 **单个空格** 隔开。
- `s` **不**包含前导或尾随空格。

## English Statement

You are given a string `s` consisting of lowercase English words, each separated by a single space.

Determine how many vowels appear in the **first** word. Then, reverse each following word that has the **same vowel count**. Leave all remaining words unchanged.

Return the resulting string.

Vowels are `'a'`, `'e'`, `'i'`, `'o'`, and `'u'`.

**Example 1:**

**Input:** s = "cat and mice"

**Output:** "cat dna mice"

**Explanation:**​​​​​​​

- The first word `"cat"` has 1 vowel.
- `"and"` has 1 vowel, so it is reversed to form `"dna"`.
- `"mice"` has 2 vowels, so it remains unchanged.
- Thus, the resulting string is `"cat dna mice"`.

**Example 2:**

**Input:** s = "book is nice"

**Output:** "book is ecin"

**Explanation:**

- The first word `"book"` has 2 vowels.
- `"is"` has 1 vowel, so it remains unchanged.
- `"nice"` has 2 vowels, so it is reversed to form `"ecin"`.
- Thus, the resulting string is `"book is ecin"`.

**Example 3:**

**Input:** s = "banana healthy"

**Output:** "banana healthy"

**Explanation:**

- The first word `"banana"` has 3 vowels.
- `"healthy"` has 2 vowels, so it remains unchanged.
- Thus, the resulting string is `"banana healthy"`.

**Constraints:**

- `1 <= s.length <= 105`
- `s` consists of lowercase English letters and spaces.
- Words in `s` are separated by a **single** space.
- `s` does **not** contain leading or trailing spaces.

## Hints

- Simulate as described

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def reverseWords(self, s: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string reverseWords(string s) {
        
    }
};
```
