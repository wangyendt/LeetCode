---
id: "3325"
slug: "count-substrings-with-k-frequency-characters-i"
difficulty: "Medium"
category: "Algorithms"
tags: ["hash-table","string","sliding-window"]
ac_rate: 74.34312210200927
likes: 23
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-substrings-with-k-frequency-characters-i/"
leetcode_com_url: "https://leetcode.com/problems/count-substrings-with-k-frequency-characters-i/"
---

# 3325. 字符至少出现 K 次的子字符串 I / Count Substrings With K-Frequency Characters I

## 中文题目

给你一个字符串 `s` 和一个整数 `k`，在 `s` 的所有子字符串中，请你统计并返回 **至少有一个** 字符 **至少出现** `k` 次的子字符串总数。

**子字符串** 是字符串中的一个连续、 **非空** 的字符序列。

**示例 1：**

**输入：** s = "abacb", k = 2

**输出：** 4

**解释：**

符合条件的子字符串如下：

- `"aba"`（字符 `'a'` 出现 2 次）。
- `"abac"`（字符 `'a'` 出现 2 次）。
- `"abacb"`（字符 `'a'` 出现 2 次）。
- `"bacb"`（字符 `'b'` 出现 2 次）。

**示例 2：**

**输入：** s = "abcde", k = 1

**输出：** 15

**解释：**

所有子字符串都有效，因为每个字符至少出现一次。

**提示：**

- `1 <= s.length <= 3000`
- `1 <= k <= s.length`
- `s` 仅由小写英文字母组成。

## English Statement

Given a string `s` and an integer `k`, return the total number of substrings of `s` where **at least one** character appears **at least** `k` times.

**Example 1:**

**Input:** s = "abacb", k = 2

**Output:** 4

**Explanation:**

The valid substrings are:

- `"aba"` (character `'a'` appears 2 times).
- `"abac"` (character `'a'` appears 2 times).
- `"abacb"` (character `'a'` appears 2 times).
- `"bacb"` (character `'b'` appears 2 times).

**Example 2:**

**Input:** s = "abcde", k = 1

**Output:** 15

**Explanation:**

All substrings are valid because every character appears at least once.

**Constraints:**

- `1 <= s.length <= 3000`
- `1 <= k <= s.length`
- `s` consists only of lowercase English letters.

## Hints

- Fix the `left` index of the substring.
- For the fixed `left` index, find the first `right` index for which substring `s[left..right]` satisfies the condition.
- Every substring that starts at `left` and ends after `right` satisfies the condition.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def numberOfSubstrings(self, s: str, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numberOfSubstrings(string s, int k) {
        
    }
};
```
