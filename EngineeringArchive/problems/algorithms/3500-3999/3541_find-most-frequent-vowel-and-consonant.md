---
id: "3541"
slug: "find-most-frequent-vowel-and-consonant"
difficulty: "Easy"
category: "Algorithms"
tags: ["hash-table","string","counting"]
ac_rate: 87.06905166383531
likes: 19
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-most-frequent-vowel-and-consonant/"
leetcode_com_url: "https://leetcode.com/problems/find-most-frequent-vowel-and-consonant/"
---

# 3541. 找到频率最高的元音和辅音 / Find Most Frequent Vowel and Consonant

## 中文题目

给你一个由小写英文字母（`'a'` 到 `'z'`）组成的字符串 `s`。你的任务是找出出现频率 **最高** 的元音（`'a'`、`'e'`、`'i'`、`'o'`、`'u'` 中的一个）和出现频率**最高**的辅音（除元音以外的所有字母），并返回这两个频数之和。

**注意**：如果有多个元音或辅音具有相同的最高频率，可以任选其中一个。如果字符串中没有元音或没有辅音，则其频率视为 0。

一个字母 `x` 的 **频率** 是它在字符串中出现的次数。

**示例 1：**

**输入:** s = "successes"

**输出:** 6

**解释:**

- 元音有：`'u'` 出现 1 次，`'e'` 出现 2 次。最大元音频率 = 2。
- 辅音有：`'s'` 出现 4 次，`'c'` 出现 2 次。最大辅音频率 = 4。
- 输出为 `2 + 4 = 6`。

**示例 2：**

**输入:** s = "aeiaeia"

**输出:** 3

**解释:**

- 元音有：`'a'` 出现 3 次，`'e'` 出现 2 次，`'i'` 出现 2 次。最大元音频率 = 3。
- `s` 中没有辅音。因此，最大辅音频率 = 0。
- 输出为 `3 + 0 = 3`。

**提示:**

- `1 <= s.length <= 100`
- `s` 只包含小写英文字母

## English Statement

You are given a string `s` consisting of lowercase English letters (`'a'` to `'z'`).

Your task is to:

- Find the vowel (one of `'a'`, `'e'`, `'i'`, `'o'`, or `'u'`) with the **maximum** frequency.
- Find the consonant (all other letters excluding vowels) with the **maximum** frequency.

Return the sum of the two frequencies.

**Note**: If multiple vowels or consonants have the same maximum frequency, you may choose any one of them. If there are no vowels or no consonants in the string, consider their frequency as 0.

The **frequency** of a letter `x` is the number of times it occurs in the string.

**Example 1:**

**Input:** s = "successes"

**Output:** 6

**Explanation:**

- The vowels are: `'u'` (frequency 1), `'e'` (frequency 2). The maximum frequency is 2.
- The consonants are: `'s'` (frequency 4), `'c'` (frequency 2). The maximum frequency is 4.
- The output is `2 + 4 = 6`.

**Example 2:**

**Input:** s = "aeiaeia"

**Output:** 3

**Explanation:**

- The vowels are: `'a'` (frequency 3), `'e'` ( frequency 2), `'i'` (frequency 2). The maximum frequency is 3.
- There are no consonants in `s`. Hence, maximum consonant frequency = 0.
- The output is `3 + 0 = 3`.

**Constraints:**

- `1 <= s.length <= 100`
- `s` consists of lowercase English letters only.

## Hints

- Use a hashmap
- Simulate as described

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxFreqSum(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxFreqSum(string s) {
        
    }
};
```
