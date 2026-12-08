---
id: "2030"
slug: "smallest-k-length-subsequence-with-occurrences-of-a-letter"
difficulty: "Hard"
category: "Algorithms"
tags: ["stack","greedy","string","monotonic-stack"]
ac_rate: 38.895163774514835
likes: 45
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/smallest-k-length-subsequence-with-occurrences-of-a-letter/"
leetcode_com_url: "https://leetcode.com/problems/smallest-k-length-subsequence-with-occurrences-of-a-letter/"
---

# 2030. 含特定字母的最小子序列 / Smallest K-Length Subsequence With Occurrences of a Letter

## 中文题目

给你一个字符串 `s` ，一个整数 `k` ，一个字母 `letter` 以及另一个整数 `repetition` 。

返回 `s` 中长度为 `k` 且 **字典序最小** 的子序列，该子序列同时应满足字母 `letter` 出现 **至少** `repetition` 次。生成的测试用例满足 `letter` 在 `s` 中出现 **至少** `repetition` 次。

**子序列** 是由原字符串删除一些（或不删除）字符且不改变剩余字符顺序得到的剩余字符串。

字符串 `a` 字典序比字符串 `b` 小的定义为：在 `a` 和 `b` 出现不同字符的第一个位置上，字符串 `a` 的字符在字母表中的顺序早于字符串 `b` 的字符。

**示例 1：**

```
输入：s = "leet", k = 3, letter = "e", repetition = 1
输出："eet"
解释：存在 4 个长度为 3 ，且满足字母 'e' 出现至少 1 次的子序列：
- "lee"（"leet"）
- "let"（"leet"）
- "let"（"leet"）
- "eet"（"leet"）
其中字典序最小的子序列是 "eet" 。
```

**示例 2：**

![example-2](https://assets.leetcode.com/uploads/2021/09/13/smallest-k-length-subsequence.png)

```
输入：s = "leetcode", k = 4, letter = "e", repetition = 2
输出："ecde"
解释："ecde" 是长度为 4 且满足字母 "e" 出现至少 2 次的字典序最小的子序列。
```

**示例 3：**

```
输入：s = "bb", k = 2, letter = "b", repetition = 2
输出："bb"
解释："bb" 是唯一一个长度为 2 且满足字母 "b" 出现至少 2 次的子序列。
```

**提示：**

- `1 <= repetition <= k <= s.length <= 5 * 104`
- `s` 由小写英文字母组成
- `letter` 是一个小写英文字母，在 `s` 中至少出现 `repetition` 次

## English Statement

You are given a string `s`, an integer `k`, a letter `letter`, and an integer `repetition`.

Return *the **lexicographically smallest** subsequence of* `s` *of length* `k` *that has the letter* `letter` *appear **at least*** `repetition` *times*. The test cases are generated so that the `letter` appears in `s` **at least** `repetition` times.

A **subsequence** is a string that can be derived from another string by deleting some or no characters without changing the order of the remaining characters.

A string `a` is **lexicographically smaller** than a string `b` if in the first position where `a` and `b` differ, string `a` has a letter that appears earlier in the alphabet than the corresponding letter in `b`.

**Example 1:**

```
Input: s = "leet", k = 3, letter = "e", repetition = 1
Output: "eet"
Explanation: There are four subsequences of length 3 that have the letter 'e' appear at least 1 time:
- "lee" (from "leet")
- "let" (from "leet")
- "let" (from "leet")
- "eet" (from "leet")
The lexicographically smallest subsequence among them is "eet".
```

**Example 2:**

![example-2](https://assets.leetcode.com/uploads/2021/09/13/smallest-k-length-subsequence.png)

```
Input: s = "leetcode", k = 4, letter = "e", repetition = 2
Output: "ecde"
Explanation: "ecde" is the lexicographically smallest subsequence of length 4 that has the letter "e" appear at least 2 times.
```

**Example 3:**

```
Input: s = "bb", k = 2, letter = "b", repetition = 2
Output: "bb"
Explanation: "bb" is the only subsequence of length 2 that has the letter "b" appear at least 2 times.
```

**Constraints:**

- `1 <= repetition <= k <= s.length <= 5 * 104`
- `s` consists of lowercase English letters.
- `letter` is a lowercase English letter, and appears in `s` at least `repetition` times.

## Hints

- Use stack. For every character to be appended, decide how many character(s) from the stack needs to get popped based on the stack length and the count of the required character.
- Pop the extra characters out from the stack and return the characters in the stack (reversed).

## Similar Questions

- [去除重复字母](https://leetcode.cn/problems/remove-duplicate-letters/) (Medium)
- [元素值大于变化阈值的子数组](https://leetcode.cn/problems/subarray-with-elements-greater-than-varying-threshold/) (Hard)
- [字典序最小的合法序列](https://leetcode.cn/problems/find-the-lexicographically-smallest-valid-sequence/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def smallestSubsequence(self, s: str, k: int, letter: str, repetition: int) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string smallestSubsequence(string s, int k, char letter, int repetition) {
        
    }
};
```
