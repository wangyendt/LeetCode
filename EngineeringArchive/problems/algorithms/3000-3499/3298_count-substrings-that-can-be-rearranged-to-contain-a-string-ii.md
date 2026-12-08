---
id: "3298"
slug: "count-substrings-that-can-be-rearranged-to-contain-a-string-ii"
difficulty: "Hard"
category: "Algorithms"
tags: ["hash-table","string","sliding-window"]
ac_rate: 66.49238282286746
likes: 54
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-substrings-that-can-be-rearranged-to-contain-a-string-ii/"
leetcode_com_url: "https://leetcode.com/problems/count-substrings-that-can-be-rearranged-to-contain-a-string-ii/"
---

# 3298. 统计重新排列后包含另一个字符串的子字符串数目 II / Count Substrings That Can Be Rearranged to Contain a String II

## 中文题目

给你两个字符串 `word1` 和 `word2` 。

如果一个字符串 `x` 重新排列后，`word2` 是重排字符串的 前缀 ，那么我们称字符串 `x` 是 **合法的** 。

请你返回 `word1` 中 **合法** 子字符串 的数目。

**注意** ，这个问题中的内存限制比其他题目要 **小** ，所以你 **必须** 实现一个线性复杂度的解法。

**示例 1：**

**输入：**word1 = "bcca", word2 = "abc"

**输出：**1

**解释：**

唯一合法的子字符串是 `"bcca"` ，可以重新排列得到 `"abcc"` ，`"abc"` 是它的前缀。

**示例 2：**

**输入：**word1 = "abcabc", word2 = "abc"

**输出：**10

**解释：**

除了长度为 1 和 2 的所有子字符串都是合法的。

**示例 3：**

**输入：**word1 = "abcabc", word2 = "aaabc"

**输出：**0

**解释：**

- `1 <= word1.length <= 106`
- `1 <= word2.length <= 104`
- `word1` 和 `word2` 都只包含小写英文字母。

## English Statement

You are given two strings `word1` and `word2`.

A string `x` is called **valid** if `x` can be rearranged to have `word2` as a prefix.

Return the total number of **valid** substrings of `word1`.

**Note** that the memory limits in this problem are **smaller** than usual, so you **must** implement a solution with a *linear* runtime complexity.

**Example 1:**

**Input:** word1 = "bcca", word2 = "abc"

**Output:** 1

**Explanation:**

The only valid substring is `"bcca"` which can be rearranged to `"abcc"` having `"abc"` as a prefix.

**Example 2:**

**Input:** word1 = "abcabc", word2 = "abc"

**Output:** 10

**Explanation:**

All the substrings except substrings of size 1 and size 2 are valid.

**Example 3:**

**Input:** word1 = "abcabc", word2 = "aaabc"

**Output:** 0

**Constraints:**

- `1 <= word1.length <= 106`
- `1 <= word2.length <= 104`
- `word1` and `word2` consist only of lowercase English letters.

## Hints

- Use sliding window along with two-pointer here.
- Use constant space to store the frequency of characters.

## Similar Questions

- [最小覆盖子串](https://leetcode.cn/problems/minimum-window-substring/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def validSubstringCount(self, word1: str, word2: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long validSubstringCount(string word1, string word2) {
        
    }
};
```
