---
id: "3813"
slug: "vowel-consonant-score"
difficulty: "Easy"
category: "Algorithms"
tags: ["string","simulation"]
ac_rate: 58.247612049963266
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/vowel-consonant-score/"
leetcode_com_url: "https://leetcode.com/problems/vowel-consonant-score/"
---

# 3813. 元音辅音得分 / Vowel-Consonant Score

## 中文题目

给你一个字符串 `s`，由小写英文字母、空格和数字组成。

令 `v` 表示 `s` 中元音字母的数量，`c` 表示辅音字母的数量。

元音字母是 `'a'`、`'e'`、`'i'`、`'o'` 和 `'u'`，而英文字母表中除元音外的其他字母均视为辅音字母。

字符串 `s` 的 **得分** 定义如下：

- 如果 `c > 0`，则 `score = floor(v / c)`，其中 `floor` 表示 **向下取整** 到最接近的整数。
- 否则，如果 `c = 0`，则 `score = 0`。

返回一个整数，表示字符串的得分。

**示例 1：**

**输入:** s = "cooear"

**输出:** 2

**解释:**

字符串 `s = "cooear"` 包含 `v = 4` 个元音字母 `('o', 'o', 'e', 'a')` 和 `c = 2` 个辅音字母 `('c', 'r')`。

得分为 `floor(v / c) = floor(4 / 2) = 2`。

**示例 2：**

**输入:** s = "axeyizou"

**输出:** 1

**解释:**

字符串 `s = "axeyizou"` 包含 `v = 5` 个元音字母 `('a', 'e', 'i', 'o', 'u')` 和 `c = 3` 个辅音字母 `('x', 'y', 'z')`。

得分为 `floor(v / c) = floor(5 / 3) = 1`。

**示例 3：**

**输入:** s = "au 123"

**输出:** 0

**解释:**

字符串 `s = "au 123"` 不包含辅音字母 `(c = 0)`，因此得分为 0。

**提示：**

- `1 <= s.length <= 100`
- `s` 仅由小写英文字母、空格和数字组成。

## English Statement

You are given a string `s` consisting of lowercase English letters, spaces, and digits.

Let `v` be the number of vowels in `s` and `c` be the number of consonants in `s`.

A vowel is one of the letters `'a'`, `'e'`, `'i'`, `'o'`, or `'u'`, while any other letter in the English alphabet is considered a consonant.

The **score** of the string `s` is defined as follows:

- If `c > 0`, the `score = floor(v / c)` where floor denotes **rounding down** to the nearest integer.
- Otherwise, the `score = 0`.

Return an integer denoting the score of the string.

**Example 1:**

**Input:** s = "cooear"

**Output:** 2

**Explanation:**

The string `s = "cooear"` contains `v = 4` vowels `('o', 'o', 'e', 'a')` and `c = 2` consonants `('c', 'r')`.

The score is `floor(v / c) = floor(4 / 2) = 2`.

**Example 2:**

**Input:** s = "axeyizou"

**Output:** 1

**Explanation:**

The string `s = "axeyizou"` contains `v = 5` vowels `('a', 'e', 'i', 'o', 'u')` and `c = 3` consonants `('x', 'y', 'z')`.

The score is `floor(v / c) = floor(5 / 3) = 1`.

**Example 3:**

**Input:** s = "au 123"

**Output:** 0

**Explanation:**

The string `s = "au 123"` contains no consonants `(c = 0)`, so the score is 0.

**Constraints:**

- `1 <= s.length <= 100`
- `s` consists of lowercase English letters, spaces and digits.

## Hints

- Simulate as described

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def vowelConsonantScore(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int vowelConsonantScore(string s) {
        
    }
};
```
