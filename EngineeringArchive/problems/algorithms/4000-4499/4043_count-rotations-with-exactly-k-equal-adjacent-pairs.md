---
id: "4043"
slug: "count-rotations-with-exactly-k-equal-adjacent-pairs"
difficulty: "Easy"
category: "Algorithms"
tags: ["string","enumeration","sliding-window"]
ac_rate: 71.60883280757098
likes: 5
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-rotations-with-exactly-k-equal-adjacent-pairs/"
leetcode_com_url: "https://leetcode.com/problems/count-rotations-with-exactly-k-equal-adjacent-pairs/"
---

# 4043. 恰好有 K 对相等相邻字符的循环移位数量 / Count Rotations With Exactly K Equal Adjacent Pairs

## 中文题目

给你一个长度为 `n` 的字符串 `s` 和一个整数 `k`。

`s` 的一次 **循环移位** 可以通过以下方式得到：选择 `s` 的一个长度在 0 到 `n - 1`（包含两端）之间的 **前缀** ，并将其移动到字符串末尾，同时保持所有字符的相对顺序不变。

对于 `s` 的 **每一种** 循环移位，定义其 **得分** 为满足以下条件的下标 `i` 的数量：`0 <= i < n - 1`，且位置 `i` 和 `i + 1` 处的字符相同。

返回得分等于 `k` 的循环移位数量。

字符串的 **前缀** 是指从字符串开头开始，并延伸到字符串中某个位置的子串。

**子串** 是字符串中一段连续的字符序列，可以为空。

**示例 1：**

**输入：** s = "aab", k = 1

**输出：** 2

**解释：**

`s` 的所有循环移位为：

- `"aab"`：位置 0 和 1 处的字符相同，因此 `score = 1`。
- `"aba"`：不存在两个相邻且相同的字符，因此 `score = 0`。
- `"baa"`：位置 1 和 2 处的字符相同，因此 `score = 1`。

共有 2 种 `s` 的循环移位，其 `score` 等于 `k`，因此答案为 2。

**示例 2：**

**输入：** s = "abca", k = 0

**输出：** 1

**解释：**

`s` 的所有循环移位为：

- `"abca"`：不存在两个相邻且相同的字符，因此 `score = 0`。
- `"bcaa"`：位置 2 和 3 处的字符相同，因此 `score = 1`。
- `"caab"`：位置 1 和 2 处的字符相同，因此 `score = 1`。
- `"aabc"`：位置 0 和 1 处的字符相同，因此 `score = 1`。

只有 1 种 `s` 的循环移位，其 `score` 等于 `k`，因此答案为 1。

**提示：**

- `2 <= n == s.length <= 100`
- `s` 仅由小写英文字母组成。
- `0 <= k <= n - 1`

## English Statement

You are given a string `s` of length `n` and an integer `k`.

A **cyclic rotation** of `s` is obtained by choosing a prefix of `s` whose length is between 0 and `n - 1` (inclusive), and moving it to the end of the string while preserving the order of all characters.

For **every** cyclic rotation of `s`, let its **score** be the number of indices `i` such that `0 <= i < n - 1` and the characters at positions `i` and `i + 1` are equal.

Return the number of cyclic rotations of `s` whose score equals `k`.

**Example 1:**

**Input:** s = "aab", k = 1

**Output:** 2

**Explanation:**

The cyclic rotations of `s` are:

- `"aab"`: The characters at positions 0 and 1 are equal, so `score = 1`.
- `"aba"`: No two adjacent characters are equal, so `score = 0`.
- `"baa"`: The characters at positions 1 and 2 are equal, so `score = 1`.

Since `score` equals `k` for 2 cyclic rotations of `s`, the answer is 2.

**Example 2:**

**Input:** s = "abca", k = 0

**Output:** 1

**Explanation:**

The cyclic rotations of `s` are:

- `"abca"`: No two adjacent characters are equal, so `score = 0`.
- `"bcaa"`: The characters at positions 2 and 3 are equal, so `score = 1`.
- `"caab"`: The characters at positions 1 and 2 are equal, so `score = 1`.
- `"aabc"`: The characters at positions 0 and 1 are equal, so `score = 1`.

Since `score` equals `k` for only 1 cyclic rotation of `s`, the answer is 1.

**Constraints:**

- `2 <= n == s.length <= 100`
- `s` only consists of lowercase English letters.
- `0 <= k <= n - 1`

## Hints

- **1a (Simulation).** Construct the rotation for each possible prefix length and count its equal adjacent pairs.
- **2a (Counting).** Let `total` be the number of equal adjacent pairs when the string is treated as circular, including the pair formed by its last and first characters.
- **2b (Counting).** Each rotation excludes exactly one circular adjacent pair. Its score is `total - 1` if the excluded pair has equal characters, and `total` otherwise.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countRotations(self, s: str, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countRotations(string s, int k) {
        
    }
};
```
