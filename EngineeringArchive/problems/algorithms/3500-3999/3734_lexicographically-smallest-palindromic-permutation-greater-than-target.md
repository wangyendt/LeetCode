---
id: "3734"
slug: "lexicographically-smallest-palindromic-permutation-greater-than-target"
difficulty: "Hard"
category: "Algorithms"
tags: ["two-pointers","string","enumeration"]
ac_rate: 54.665038053180496
likes: 11
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/lexicographically-smallest-palindromic-permutation-greater-than-target/"
leetcode_com_url: "https://leetcode.com/problems/lexicographically-smallest-palindromic-permutation-greater-than-target/"
---

# 3734. 大于目标字符串的最小字典序回文排列 / Lexicographically Smallest Palindromic Permutation Greater Than Target

## 中文题目

给你两个长度均为 `n` 的字符串 `s` 和目标字符串 `target`，它们都由小写英文字母组成。

返回 **字典序 最小的字符串** ，该字符串 **既** 是 `s` 的一个 **回文 排列** ，**又**是字典序 **严格** 大于 `target` 的。如果不存在这样的排列，则返回一个空字符串。

如果字符串 `a` 和字符串 `b` 长度相同，在它们首次出现不同的位置上，字符串 `a` 处的字母在字母表中的顺序晚于字符串 `b` 处的对应字母，则字符串 `a` 在 **字典序上严格大于** 字符串 `b`。

**排列** 是指对字符串中所有字符的重新排列。

如果一个字符串从前向后读和从后向前读都一样，则该字符串是 **回文** 的。

**示例 1：**

**输入：**s = "baba", target = "abba"

**输出：**"baab"

**解释：**

- `s` 的回文排列（按字典序）是 `"abba"` 和 `"baab"`。
- 字典序最小的、且严格大于 `target` 的排列是 `"baab"`。

**示例 2：**

**输入：**s = "baba", target = "bbaa"

**输出：**""

**解释：**

- `s` 的回文排列（按字典序）是 `"abba"` 和 `"baab"`。
- 它们中没有一个在字典序上严格大于 `target`。因此，答案是 `""`。

**示例 3：**

**输入：**s = "abc", target = "abb"

**输出：**""

**解释：**

`s` 没有回文排列。因此，答案是 `""`。

**示例 4：**

**输入：**s = "aac", target = "abb"

**输出：**"aca"

**解释:**

- `s` 唯一的回文排列是 `"aca"`。
- `"aca"` 在字典序上严格大于 `target`。因此，答案是 `"aca"`。

**提示:**

- `1 <= n == s.length == target.length <= 300`
- `s` 和 `target` 仅由小写英文字母组成。

## English Statement

You are given two strings `s` and `target`, each of length `n`, consisting of lowercase English letters.

Return the **lexicographically smallest string** that is **both** a **palindromic permutation** of `s` and **strictly** greater than `target`. If no such permutation exists, return an empty string.

**Example 1:**

**Input:** s = "baba", target = "abba"

**Output:** "baab"

**Explanation:**

- The palindromic permutations of `s` (in lexicographical order) are `"abba"` and `"baab"`.
- The lexicographically smallest permutation that is strictly greater than `target` is `"baab"`.

**Example 2:**

**Input:** s = "baba", target = "bbaa"

**Output:** ""

**Explanation:**

- The palindromic permutations of `s` (in lexicographical order) are `"abba"` and `"baab"`.
- None of them is lexicographically strictly greater than `target`. Therefore, the answer is `""`.

**Example 3:**

**Input:** s = "abc", target = "abb"

**Output:** ""

**Explanation:**

`s` has no palindromic permutations. Therefore, the answer is `""`.

**Example 4:**

**Input:** s = "aac", target = "abb"

**Output:** "aca"

**Explanation:**

- The only palindromic permutation of `s` is `"aca"`.
- `"aca"` is strictly greater than `target`. Therefore, the answer is `"aca"`.

**Constraints:**

- `1 <= n == s.length == target.length <= 300`
- `s` and `target` consist of only lowercase English letters.

## Hints

- A palindromic permutation exists only if at most one character has an odd count (for odd-length strings) or all counts are even (for even-length strings).
- Focus on constructing the first half of the palindrome. The second half is determined by mirroring.
- To be lexicographically greater than target, the first half must be greater than or equal to target's first half, with careful handling of the middle character for odd-length strings.
- Use a backtracking approach or greedy selection for each position in the first half, trying the smallest available character that can still produce a valid palindrome.
- After building the first half, mirror it (and add the middle character if needed) to form the full palindrome and verify it is strictly greater than target.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def lexPalindromicPermutation(self, s: str, target: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string lexPalindromicPermutation(string s, string target) {
        
    }
};
```
