---
id: "2953"
slug: "count-complete-substrings"
difficulty: "Hard"
category: "Algorithms"
tags: ["hash-table","string","sliding-window"]
ac_rate: 39.21888377023115
likes: 60
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-complete-substrings/"
leetcode_com_url: "https://leetcode.com/problems/count-complete-substrings/"
---

# 2953. 统计完全子字符串 / Count Complete Substrings

## 中文题目

给你一个字符串 `word` 和一个整数 `k` 。

如果 `word` 的一个子字符串 `s` 满足以下条件，我们称它是 **完全字符串：**

- `s` 中每个字符 **恰好** 出现 `k` 次。
- 相邻字符在字母表中的顺序 **至多** 相差 `2` 。也就是说，`s` 中两个相邻字符 `c1` 和 `c2` ，它们在字母表中的位置相差 **至多** 为 `2` 。

请你返回 `word` 中 **完全** 子字符串的数目。

**子字符串** 指的是一个字符串中一段连续 **非空** 的字符序列。

**示例 1：**

```
输入：word = "igigee", k = 2
输出：3
解释：完全子字符串需要满足每个字符恰好出现 2 次，且相邻字符相差至多为 2 ：igigee, igigee, igigee 。
```

**示例 2：**

```
输入：word = "aaabbbccc", k = 3
输出：6
解释：完全子字符串需要满足每个字符恰好出现 3 次，且相邻字符相差至多为 2 ：aaabbbccc, aaabbbccc, aaabbbccc, aaabbbccc, aaabbbccc, aaabbbccc 。
```

**提示：**

- `1 <= word.length <= 105`
- `word` 只包含小写英文字母。
- `1 <= k <= word.length`

## English Statement

You are given a string `word` and an integer `k`.

A substring `s` of `word` is **complete** if:

- Each character in `s` occurs **exactly** `k` times.
- The difference between two adjacent characters is **at most** `2`. That is, for any two adjacent characters `c1` and `c2` in `s`, the absolute difference in their positions in the alphabet is **at most** `2`.

Return *the number of **complete** substrings of* `word`.

A **substring** is a **non-empty** contiguous sequence of characters in a string.

**Example 1:**

```
Input: word = "igigee", k = 2
Output: 3
Explanation: The complete substrings where each character appears exactly twice and the difference between adjacent characters is at most 2 are: igigee, igigee, igigee.
```

**Example 2:**

```
Input: word = "aaabbbccc", k = 3
Output: 6
Explanation: The complete substrings where each character appears exactly three times and the difference between adjacent characters is at most 2 are: aaabbbccc, aaabbbccc, aaabbbccc, aaabbbccc, aaabbbccc, aaabbbccc.
```

**Constraints:**

- `1 <= word.length <= 105`
- `word` consists only of lowercase English letters.
- `1 <= k <= word.length`

## Hints

- There are at most 26 different lengths of the complete substrings: `k *1, k * 2, … k * 26`.\*\*\*\*
- For each length, we can use sliding window to count the frequency of each letter in the window.
- We still need to check for all characters in the window that `abs(word[i] - word[i - 1]) <= 2`. We do this by maintaining the values of `abs(word[i] - word[i - 1])` in the sliding window dynamically in an ordered multiset or priority queue, so that we know the maximum value at each iteration.

## Similar Questions

- [包含所有三种字符的子字符串数目](https://leetcode.cn/problems/number-of-substrings-containing-all-three-characters/) (Medium)
- [计算没有重复字符的子字符串数量](https://leetcode.cn/problems/count-substrings-without-repeating-character/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def countCompleteSubstrings(self, word: str, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countCompleteSubstrings(string word, int k) {
        
    }
};
```
