---
id: "3442"
slug: "maximum-difference-between-even-and-odd-frequency-i"
difficulty: "Easy"
category: "Algorithms"
tags: ["hash-table","string","counting"]
ac_rate: 64.60716487430646
likes: 13
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-difference-between-even-and-odd-frequency-i/"
leetcode_com_url: "https://leetcode.com/problems/maximum-difference-between-even-and-odd-frequency-i/"
---

# 3442. 奇偶频次间的最大差值 I / Maximum Difference Between Even and Odd Frequency I

## 中文题目

给你一个由小写英文字母组成的字符串 `s`。

请你找出字符串中两个字符 `a1` 和 `a2` 的出现频次之间的 **最大** 差值 `diff = freq(a1) - freq(a2)`，这两个字符需要满足：

- `a1` 在字符串中出现 **奇数次** 。
- `a2` 在字符串中出现 **偶数次** 。

返回 **最大** 差值。

**示例 1：**

**输入：**s = "aaaaabbc"

**输出：**3

**解释：**

- 字符 `'a'` 出现 **奇数次** ，次数为 `5` ；字符 `'b'` 出现 **偶数次** ，次数为 `2` 。
- 最大差值为 `5 - 2 = 3` 。

**示例 2：**

**输入：**s = "abcabcab"

**输出：**1

**解释：**

- 字符 `'a'` 出现 **奇数次** ，次数为 `3` ；字符 `'c'` 出现 **偶数次** ，次数为 2 。
- 最大差值为 `3 - 2 = 1` 。

**提示：**

- `3 <= s.length <= 100`
- `s` 仅由小写英文字母组成。
- `s` 至少由一个出现奇数次的字符和一个出现偶数次的字符组成。

## English Statement

You are given a string `s` consisting of lowercase English letters.

Your task is to find the **maximum** difference `diff = freq(a1) - freq(a2)` between the frequency of characters `a1` and `a2` in the string such that:

- `a1` has an **odd frequency** in the string.
- `a2` has an **even frequency** in the string.

Return this **maximum** difference.

**Example 1:**

**Input:** s = "aaaaabbc"

**Output:** 3

**Explanation:**

- The character `'a'` has an **odd frequency** of `5`, and `'b'` has an **even frequency** of `2`.
- The maximum difference is `5 - 2 = 3`.

**Example 2:**

**Input:** s = "abcabcab"

**Output:** 1

**Explanation:**

- The character `'a'` has an **odd frequency** of `3`, and `'c'` has an **even frequency** of 2.
- The maximum difference is `3 - 2 = 1`.

**Constraints:**

- `3 <= s.length <= 100`
- `s` consists only of lowercase English letters.
- `s` contains at least one character with an odd frequency and one with an even frequency.

## Hints

- Use a frequency map to identify the maximum odd and minimum even frequencies. Then, calculate their difference.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxDifference(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxDifference(string s) {
        
    }
};
```
