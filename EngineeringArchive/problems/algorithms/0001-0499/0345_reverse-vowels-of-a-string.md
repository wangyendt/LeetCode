---
id: "345"
slug: "reverse-vowels-of-a-string"
difficulty: "Easy"
category: "Algorithms"
tags: ["two-pointers","string"]
ac_rate: 57.18179949413247
likes: 401
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/reverse-vowels-of-a-string/"
leetcode_com_url: "https://leetcode.com/problems/reverse-vowels-of-a-string/"
---

# 345. 反转字符串中的元音字母 / Reverse Vowels of a String

## 中文题目

给你一个字符串 `s` ，仅反转字符串中的所有元音字母，并返回结果字符串。

元音字母包括 `'a'`、`'e'`、`'i'`、`'o'`、`'u'`，且可能以大小写两种形式出现不止一次。

**示例 1：**

**输入：**s = "IceCreAm"

**输出：**"AceCreIm"

**解释：**

`s` 中的元音是 `['I', 'e', 'e', 'A']`。反转这些元音，`s` 变为 `"AceCreIm"`.

**示例 2：**

**输入：**s = "leetcode"

**输出：**"leotcede"

**提示：**

- `1 <= s.length <= 3 * 105`
- `s` 由 **可打印的 ASCII** 字符组成

## English Statement

Given a string `s`, reverse only all the vowels in the string and return it.

The vowels are `'a'`, `'e'`, `'i'`, `'o'`, and `'u'`, and they can appear in both lower and upper cases, more than once.

**Example 1:**

**Input:** s = "IceCreAm"

**Output:** "AceCreIm"

**Explanation:**

The vowels in `s` are `['I', 'e', 'e', 'A']`. On reversing the vowels, s becomes `"AceCreIm"`.

**Example 2:**

**Input:** s = "leetcode"

**Output:** "leotcede"

**Constraints:**

- `1 <= s.length <= 3 * 105`
- `s` consist of **printable ASCII** characters.

## Hints

_No hints available._

## Similar Questions

- [反转字符串](https://leetcode.cn/problems/reverse-string/) (Easy)
- [删去字符串中的元音](https://leetcode.cn/problems/remove-vowels-from-a-string/) (Easy)
- [故障键盘](https://leetcode.cn/problems/faulty-keyboard/) (Easy)
- [将字符串中的元音字母排序](https://leetcode.cn/problems/sort-vowels-in-a-string/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def reverseVowels(self, s: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string reverseVowels(string s) {
        
    }
};
```
