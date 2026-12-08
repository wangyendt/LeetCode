---
id: "3306"
slug: "count-of-substrings-containing-every-vowel-and-k-consonants-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["hash-table","string","sliding-window"]
ac_rate: 53.190224299831875
likes: 51
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-of-substrings-containing-every-vowel-and-k-consonants-ii/"
leetcode_com_url: "https://leetcode.com/problems/count-of-substrings-containing-every-vowel-and-k-consonants-ii/"
---

# 3306. 元音辅音字符串计数 II / Count of Substrings Containing Every Vowel and K Consonants II

## 中文题目

给你一个字符串 `word` 和一个 **非负** 整数 `k`。

返回 `word` 的 子字符串 中，每个元音字母（`'a'`、`'e'`、`'i'`、`'o'`、`'u'`）**至少** 出现一次，并且 **恰好** 包含 `k` 个辅音字母的子字符串的总数。

**示例 1：**

**输入：**word = "aeioqq", k = 1

**输出：**0

**解释：**

不存在包含所有元音字母的子字符串。

**示例 2：**

**输入：**word = "aeiou", k = 0

**输出：**1

**解释：**

唯一一个包含所有元音字母且不含辅音字母的子字符串是 `word[0..4]`，即 `"aeiou"`。

**示例 3：**

**输入：**word = "ieaouqqieaouqq", k = 1

**输出：**3

**解释：**

包含所有元音字母并且恰好含有一个辅音字母的子字符串有：

- `word[0..5]`，即 `"ieaouq"`。
- `word[6..11]`，即 `"qieaou"`。
- `word[7..12]`，即 `"ieaouq"`。

**提示：**

- `5 <= word.length <= 2 * 105`
- `word` 仅由小写英文字母组成。
- `0 <= k <= word.length - 5`

## English Statement

You are given a string `word` and a **non-negative** integer `k`.

Return the total number of substrings of `word` that contain every vowel (`'a'`, `'e'`, `'i'`, `'o'`, and `'u'`) **at least** once and **exactly** `k` consonants.

**Example 1:**

**Input:** word = "aeioqq", k = 1

**Output:** 0

**Explanation:**

There is no substring with every vowel.

**Example 2:**

**Input:** word = "aeiou", k = 0

**Output:** 1

**Explanation:**

The only substring with every vowel and zero consonants is `word[0..4]`, which is `"aeiou"`.

**Example 3:**

**Input:** word = "ieaouqqieaouqq", k = 1

**Output:** 3

**Explanation:**

The substrings with every vowel and one consonant are:

- `word[0..5]`, which is `"ieaouq"`.
- `word[6..11]`, which is `"qieaou"`.
- `word[7..12]`, which is `"ieaouq"`.

**Constraints:**

- `5 <= word.length <= 2 * 105`
- `word` consists only of lowercase English letters.
- `0 <= k <= word.length - 5`

## Hints

- We can use sliding window and binary search.
- For each index `r`, find the maximum `l` such that both conditions are satisfied using binary search.

## Similar Questions

- [所有元音按顺序排布的最长子字符串](https://leetcode.cn/problems/longest-substring-of-all-vowels-in-order/) (Medium)
- [统计字符串中的元音子字符串](https://leetcode.cn/problems/count-vowel-substrings-of-a-string/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def countOfSubstrings(self, word: str, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long countOfSubstrings(string word, int k) {
        
    }
};
```
