---
id: "3441"
slug: "minimum-cost-good-caption"
difficulty: "Hard"
category: "Algorithms"
tags: ["string","dynamic-programming"]
ac_rate: 40.01390176088971
likes: 9
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-cost-good-caption/"
leetcode_com_url: "https://leetcode.com/problems/minimum-cost-good-caption/"
---

# 3441. 变成好标题的最少代价 / Minimum Cost Good Caption

## 中文题目

给你一个长度为 `n` 的字符串 `caption` 。如果字符串中 **每一个** 字符都位于连续出现 **至少 3 次** 的组中，那么我们称这个字符串是 **好** 标题。

比方说：

- `"aaabbb"` 和 `"aaaaccc"` 都是 **好** 标题。
- `"aabbb"` 和 `"ccccd"` 都 **不是** 好标题。

你可以对字符串执行以下操作 **任意** 次：

选择一个下标 `i`（其中 `0 <= i < n` ）然后将该下标处的字符变为：

- 该字符在字母表中 **前** 一个字母（前提是 `caption[i] != 'a'` ）
- 该字符在字母表中 **后** 一个字母（`caption[i] != 'z'` ）

你的任务是用 **最少** 操作次数将 `caption` 变为 **好** 标题。如果存在 **多种** 好标题，请返回它们中 **字典序最小** 的一个。如果 **无法** 得到好标题，请你返回一个空字符串 `""` 。

在字符串 `a` 和 `b` 中，如果两个字符串第一个不同的字符处，字符串 `a` 的字母比 `b` 的字母在字母表里出现的顺序更早，那么我们称字符串 `a` 的 **字典序** 比 `b` **小** 。如果两个字符串前 `min(a.length, b.length)` 个字符都相同，那么较短的一个字符串字典序比另一个字符串小。

**示例 1：**

**输入：**caption = "cdcd"

**输出：**"cccc"

**解释：**

无法用少于 2 个操作将字符串变为好标题。2 次操作得到好标题的方案包括：

- `"dddd"` ：将 `caption[0]` 和 `caption[2]` 变为它们后一个字符 `'d'` 。
- `"cccc"` ：将 `caption[1]` 和 `caption[3]` 变为它们前一个字符 `'c'` 。

由于 `"cccc"` 字典序比 `"dddd"` 小，所以返回 `"cccc"` 。

**示例 2：**

**输入：**caption = "aca"

**输出：**"aaa"

**解释：**

无法用少于 2 个操作将字符串变为好标题。2 次操作得到好标题的方案包括：

- 操作 1：将 `caption[1]` 变为 `'b'` ，`caption = "aba"` 。
- 操作 2：将 `caption[1]` 变为 `'a'` ，`caption = "aaa"` 。

所以返回 `"aaa"` 。

**示例 3：**

**输入：**caption = "bc"

**输出：**""

**解释：**

由于字符串的长度小于 3 ，无法将字符串变为好标题。

**提示：**

- `1 <= caption.length <= 5 * 104`
- `caption` 只包含小写英文字母。

## English Statement

You are given a string `caption` of length `n`. A **good** caption is a string where **every** character appears in groups of **at least 3** consecutive occurrences.

For example:

- `"aaabbb"` and `"aaaaccc"` are **good** captions.
- `"aabbb"` and `"ccccd"` are **not** good captions.

You can perform the following operation **any** number of times:

Choose an index `i` (where `0 <= i < n`) and change the character at that index to either:

- The character immediately **before** it in the alphabet (if `caption[i] != 'a'`).
- The character immediately **after** it in the alphabet (if `caption[i] != 'z'`).

Your task is to convert the given `caption` into a **good** caption using the **minimum** number of operations, and return it. If there are **multiple** possible good captions, return the **lexicographically smallest** one among them. If it is **impossible** to create a good caption, return an empty string `""`.

**Example 1:**

**Input:** caption = "cdcd"

**Output:** "cccc"

**Explanation:**

It can be shown that the given caption cannot be transformed into a good caption with fewer than 2 operations. The possible good captions that can be created using exactly 2 operations are:

- `"dddd"`: Change `caption[0]` and `caption[2]` to their next character `'d'`.
- `"cccc"`: Change `caption[1]` and `caption[3]` to their previous character `'c'`.

Since `"cccc"` is lexicographically smaller than `"dddd"`, return `"cccc"`.

**Example 2:**

**Input:** caption = "aca"

**Output:** "aaa"

**Explanation:**

It can be proven that the given caption requires at least 2 operations to be transformed into a good caption. The only good caption that can be obtained with exactly 2 operations is as follows:

- Operation 1: Change `caption[1]` to `'b'`. `caption = "aba"`.
- Operation 2: Change `caption[1]` to `'a'`. `caption = "aaa"`.

Thus, return `"aaa"`.

**Example 3:**

**Input:** caption = "bc"

**Output:** ""

**Explanation:**

It can be shown that the given caption cannot be converted to a good caption by using any number of operations.

**Constraints:**

- `1 <= caption.length <= 5 * 104`
- `caption` consists only of lowercase English letters.

## Hints

- Construct a DP table and try all possible characters at every index.
- Choose characters greedily to get the lexicographically smallest caption.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minCostGoodCaption(self, caption: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string minCostGoodCaption(string caption) {
        
    }
};
```
