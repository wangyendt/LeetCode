---
id: "2062"
slug: "count-vowel-substrings-of-a-string"
difficulty: "Easy"
category: "Algorithms"
tags: ["hash-table","string"]
ac_rate: 65.49917613756391
likes: 54
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/count-vowel-substrings-of-a-string/"
leetcode_com_url: "https://leetcode.com/problems/count-vowel-substrings-of-a-string/"
---

# 2062. 统计字符串中的元音子字符串 / Count Vowel Substrings of a String

## 中文题目

**子字符串** 是字符串中的一个连续（非空）的字符序列。

**元音子字符串** 是 **仅** 由元音（`'a'`、`'e'`、`'i'`、`'o'` 和 `'u'`）组成的一个子字符串，且必须包含 **全部五种** 元音。

给你一个字符串 `word` ，统计并返回 `word` 中 **元音子字符串的数目** 。

**示例 1：**

```
输入：word = "aeiouu"
输出：2
解释：下面列出 word 中的元音子字符串（斜体加粗部分）：
- "aeiouu"
- "aeiouu"
```

**示例 2：**

```
输入：word = "unicornarihan"
输出：0
解释：word 中不含 5 种元音，所以也不会存在元音子字符串。
```

**示例 3：**

```
输入：word = "cuaieuouac"
输出：7
解释：下面列出 word 中的元音子字符串（斜体加粗部分）：
- "cuaieuouac"
- "cuaieuouac"
- "cuaieuouac"
- "cuaieuouac"
- "cuaieuouac"
- "cuaieuouac"
- "cuaieuouac"
```

**示例 4：**

```
输入：word = "bbaeixoubb"
输出：0
解释：所有包含全部五种元音的子字符串都含有辅音，所以不存在元音子字符串。
```

**提示：**

- `1 <= word.length <= 100`
- `word` 仅由小写英文字母组成

## English Statement

A **substring** is a contiguous (non-empty) sequence of characters within a string.

A **vowel substring** is a substring that **only** consists of vowels (`'a'`, `'e'`, `'i'`, `'o'`, and `'u'`) and has **all five** vowels present in it.

Given a string `word`, return *the number of **vowel substrings** in* `word`.

**Example 1:**

```
Input: word = "aeiouu"
Output: 2
Explanation: The vowel substrings of word are as follows (underlined):
- "aeiouu"
- "aeiouu"
```

**Example 2:**

```
Input: word = "unicornarihan"
Output: 0
Explanation: Not all 5 vowels are present, so there are no vowel substrings.
```

**Example 3:**

```
Input: word = "cuaieuouac"
Output: 7
Explanation: The vowel substrings of word are as follows (underlined):
- "cuaieuouac"
- "cuaieuouac"
- "cuaieuouac"
- "cuaieuouac"
- "cuaieuouac"
- "cuaieuouac"
- "cuaieuouac"
```

**Constraints:**

- `1 <= word.length <= 100`
- `word` consists of lowercase English letters only.

## Hints

- While generating substrings starting at any index, do you need to continue generating larger substrings if you encounter a consonant?
- Can you store the count of characters to avoid generating substrings altogether?

## Similar Questions

- [匹配子序列的单词数](https://leetcode.cn/problems/number-of-matching-subsequences/) (Medium)
- [K 个不同整数的子数组](https://leetcode.cn/problems/subarrays-with-k-different-integers/) (Hard)
- [仅含 1 的子串数](https://leetcode.cn/problems/number-of-substrings-with-only-1s/) (Medium)
- [所有元音按顺序排布的最长子字符串](https://leetcode.cn/problems/longest-substring-of-all-vowels-in-order/) (Medium)
- [字符串的总引力](https://leetcode.cn/problems/total-appeal-of-a-string/) (Hard)
- [元音辅音字符串计数 II](https://leetcode.cn/problems/count-of-substrings-containing-every-vowel-and-k-consonants-ii/) (Medium)
- [元音辅音字符串计数 I](https://leetcode.cn/problems/count-of-substrings-containing-every-vowel-and-k-consonants-i/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def countVowelSubstrings(self, word: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countVowelSubstrings(string word) {
        
    }
};
```
