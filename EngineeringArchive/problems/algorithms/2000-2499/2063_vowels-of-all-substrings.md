---
id: "2063"
slug: "vowels-of-all-substrings"
difficulty: "Medium"
category: "Algorithms"
tags: ["math","string","dynamic-programming","combinatorics"]
ac_rate: 55.31487513572204
likes: 42
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/vowels-of-all-substrings/"
leetcode_com_url: "https://leetcode.com/problems/vowels-of-all-substrings/"
---

# 2063. 所有子字符串中的元音 / Vowels of All Substrings

## 中文题目

给你一个字符串 `word` ，返回 `word` 的所有子字符串中 **元音的总数** ，元音是指 `'a'`、`'e'`*、*`'i'`*、*`'o'` 和 `'u'` *。*

**子字符串** 是字符串中一个连续（非空）的字符序列。

**注意：**由于对 `word` 长度的限制比较宽松，答案可能超过有符号 32 位整数的范围。计算时需当心。

**示例 1：**

```
输入：word = "aba"
输出：6
解释：
所有子字符串是："a"、"ab"、"aba"、"b"、"ba" 和 "a" 。
- "b" 中有 0 个元音
- "a"、"ab"、"ba" 和 "a" 每个都有 1 个元音
- "aba" 中有 2 个元音
因此，元音总数 = 0 + 1 + 1 + 1 + 1 + 2 = 6 。
```

**示例 2：**

```
输入：word = "abc"
输出：3
解释：
所有子字符串是："a"、"ab"、"abc"、"b"、"bc" 和 "c" 。
- "a"、"ab" 和 "abc" 每个都有 1 个元音
- "b"、"bc" 和 "c" 每个都有 0 个元音
因此，元音总数 = 1 + 1 + 1 + 0 + 0 + 0 = 3 。
```

**示例 3：**

```
输入：word = "ltcd"
输出：0
解释："ltcd" 的子字符串均不含元音。
```

**示例 4：**

```
输入：word = "noosabasboosa"
输出：237
解释：所有子字符串中共有 237 个元音。
```

**提示：**

- `1 <= word.length <= 105`
- `word` 由小写英文字母组成

## English Statement

Given a string `word`, return *the **sum of the number of vowels** (*`'a'`, `'e'`*,* `'i'`*,* `'o'`*, and* `'u'`*)* *in every substring of* `word`.

A **substring** is a contiguous (non-empty) sequence of characters within a string.

**Note:** Due to the large constraints, the answer may not fit in a signed 32-bit integer. Please be careful during the calculations.

**Example 1:**

```
Input: word = "aba"
Output: 6
Explanation: 
All possible substrings are: "a", "ab", "aba", "b", "ba", and "a".
- "b" has 0 vowels in it
- "a", "ab", "ba", and "a" have 1 vowel each
- "aba" has 2 vowels in it
Hence, the total sum of vowels = 0 + 1 + 1 + 1 + 1 + 2 = 6. 
```

**Example 2:**

```
Input: word = "abc"
Output: 3
Explanation: 
All possible substrings are: "a", "ab", "abc", "b", "bc", and "c".
- "a", "ab", and "abc" have 1 vowel each
- "b", "bc", and "c" have 0 vowels each
Hence, the total sum of vowels = 1 + 1 + 1 + 0 + 0 + 0 = 3.
```

**Example 3:**

```
Input: word = "ltcd"
Output: 0
Explanation: There are no vowels in any substring of "ltcd".
```

**Constraints:**

- `1 <= word.length <= 105`
- `word` consists of lowercase English letters.

## Hints

- Since generating substrings is not an option, can we count the number of substrings a vowel appears in?
- How much does each vowel contribute to the total sum?

## Similar Questions

- [包含所有三种字符的子字符串数目](https://leetcode.cn/problems/number-of-substrings-containing-all-three-characters/) (Medium)
- [字符串的总引力](https://leetcode.cn/problems/total-appeal-of-a-string/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def countVowels(self, word: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long countVowels(string word) {
        
    }
};
```
