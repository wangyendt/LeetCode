---
id: "2531"
slug: "make-number-of-distinct-characters-equal"
difficulty: "Medium"
category: "Algorithms"
tags: ["hash-table","string","counting"]
ac_rate: 30.92147538876751
likes: 34
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/make-number-of-distinct-characters-equal/"
leetcode_com_url: "https://leetcode.com/problems/make-number-of-distinct-characters-equal/"
---

# 2531. 使字符串中不同字符的数目相等 / Make Number of Distinct Characters Equal

## 中文题目

给你两个下标从 **0** 开始的字符串 `word1` 和 `word2` 。

一次 **移动** 由以下两个步骤组成：

- 选中两个下标 `i` 和 `j` ，分别满足 `0 <= i < word1.length` 和 `0 <= j < word2.length` ，
- 交换 `word1[i]` 和 `word2[j]` 。

如果可以通过 **恰好一次** 移动，使 `word1` 和 `word2` 中不同字符的数目相等，则返回 `true` ；否则，返回 `false` 。

**示例 1：**

```
输入：word1 = "ac", word2 = "b"
输出：false
解释：交换任何一组下标都会导致第一个字符串中有 2 个不同的字符，而在第二个字符串中只有 1 个不同字符。
```

**示例 2：**

```
输入：word1 = "abcc", word2 = "aab"
输出：true
解释：交换第一个字符串的下标 2 和第二个字符串的下标 0 。之后得到 word1 = "abac" 和 word2 = "cab" ，各有 3 个不同字符。
```

**示例 3：**

```
输入：word1 = "abcde", word2 = "fghij"
输出：true
解释：无论交换哪一组下标，两个字符串中都会有 5 个不同字符。
```

**提示：**

- `1 <= word1.length, word2.length <= 105`
- `word1` 和 `word2` 仅由小写英文字母组成。

## English Statement

You are given two **0-indexed** strings `word1` and `word2`.

A **move** consists of choosing two indices `i` and `j` such that `0 <= i < word1.length` and `0 <= j < word2.length` and swapping `word1[i]` with `word2[j]`.

Return `true` *if it is possible to get the number of distinct characters in* `word1` *and* `word2` *to be equal with **exactly one** move.* Return `false` *otherwise*.

**Example 1:**

```
Input: word1 = "ac", word2 = "b"
Output: false
Explanation: Any pair of swaps would yield two distinct characters in the first string, and one in the second string.
```

**Example 2:**

```
Input: word1 = "abcc", word2 = "aab"
Output: true
Explanation: We swap index 2 of the first string with index 0 of the second string. The resulting strings are word1 = "abac" and word2 = "cab", which both have 3 distinct characters.
```

**Example 3:**

```
Input: word1 = "abcde", word2 = "fghij"
Output: true
Explanation: Both resulting strings will have 5 distinct characters, regardless of which indices we swap.
```

**Constraints:**

- `1 <= word1.length, word2.length <= 105`
- `word1` and `word2` consist of only lowercase English letters.

## Hints

- Create a frequency array of the letters of each string.
- There are 26\*26 possible pairs of letters to swap. Can we try them all?
- Iterate over all possible pairs of letters and check if swapping them will yield two strings that have the same number of distinct characters. Use the frequency array for the check.

## Similar Questions

- [猜数字游戏](https://leetcode.cn/problems/bulls-and-cows/) (Medium)
- [亲密字符串](https://leetcode.cn/problems/buddy-strings/) (Easy)
- [交换字符使得字符串相同](https://leetcode.cn/problems/minimum-swaps-to-make-strings-equal/) (Medium)
- [仅执行一次字符串交换能否使两个字符串相等](https://leetcode.cn/problems/check-if-one-string-swap-can-make-strings-equal/) (Easy)
- [检查是否所有字符出现次数相同](https://leetcode.cn/problems/check-if-all-characters-have-equal-number-of-occurrences/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def isItPossible(self, word1: str, word2: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool isItPossible(string word1, string word2) {
        
    }
};
```
