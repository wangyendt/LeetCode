---
id: "4091"
slug: "count-magical-substring-pairs-ii"
difficulty: "Hard"
category: "Algorithms"
tags: []
ac_rate: 51.973684210526315
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-magical-substring-pairs-ii/"
leetcode_com_url: "https://leetcode.com/problems/count-magical-substring-pairs-ii/"
---

# 4091. 统计神奇子字符串对 II / Count Magical Substring Pairs II

## 中文题目

给你一个长度为 `n` 且仅由小写英文字母组成的字符串 `s`。

对于满足 `0 <= i <= j < k < n` 的每一个下标三元组 `(i, j, k)`，定义：

- `s1 = s[i..j]`
- `s2 = s[j + 1..k]`

如果 `s1` 中**不同**字符的数量**等于** `s2` 中**不同**字符的数量，则称这对**子字符串** `(s1, s2)` 是**神奇**的。

返回满足 `(s1, s2)` 是**神奇**对的**三元组** `(i, j, k)` 的数量。

**子字符串**是字符串中连续的**非空**字符序列。

**示例 1：**

**输入：** s = "aba"

**输出：** 2

**解释：**

有 2 个有效的三元组：

| 编号 | `(i, j, k)` | `s1` | `s2` | `distinct(s1)` | `distinct(s2)` |
| --- | --- | --- | --- | --- | --- |
| 1 | (0, 0, 1) | "a" | "b" | 1 | 1 |
| 2 | (1, 1, 2) | "b" | "a" | 1 | 1 |

**示例 2：**

**输入：** s = "kkk"

**输出：** 4

**解释：**

有 4 个有效的三元组：

| 编号 | `(i, j, k)` | `s1` | `s2` | `distinct(s1)` | `distinct(s2)` |
| --- | --- | --- | --- | --- | --- |
| 1 | (0, 0, 1) | "k" | "k" | 1 | 1 |
| 2 | (0, 0, 2) | "k" | "kk" | 1 | 1 |
| 3 | (0, 1, 2) | "kk" | "k" | 1 | 1 |
| 4 | (1, 1, 2) | "k" | "k" | 1 | 1 |

**示例 3：**

**输入：** s = "abcac"

**输出：** 7

**解释：**

有 7 个有效的三元组：

| 编号 | `(i, j, k)` | `s1` | `s2` | `distinct(s1)` | `distinct(s2)` |
| --- | --- | --- | --- | --- | --- |
| 1 | (0, 0, 1) | "a" | "b" | 1 | 1 |
| 2 | (1, 1, 2) | "b" | "c" | 1 | 1 |
| 3 | (2, 2, 3) | "c" | "a" | 1 | 1 |
| 4 | (3, 3, 4) | "a" | "c" | 1 | 1 |
| 5 | (0, 1, 3) | "ab" | "ca" | 2 | 2 |
| 6 | (0, 1, 4) | "ab" | "cac" | 2 | 2 |
| 7 | (1, 2, 4) | "bc" | "ac" | 2 | 2 |

**提示：**

- `2 <= s.length <= 105`
- `s` 仅由小写英文字母组成。

## English Statement

You are given a string `s` of length `n` consisting of lowercase English letters.

For every triplet of indices `(i, j, k)` satisfying `0 <= i <= j < k < n`, define:

- `s1 = s[i..j]`
- `s2 = s[j + 1..k]`

A pair of **substrings** `(s1, s2)` is called **magical** if the number of **distinct** characters in `s1` is **equal** to the number of **distinct** characters in `s2`.

Return the number of **triplets** `(i, j, k)` for which `(s1, s2)` is a **magical** pair.

**Example 1:**

**Input:** s = "aba"

**Output:** 2

**Explanation:**

There are 2 valid triplets:

| No. | `(i, j, k)` | `s1` | `s2` | `distinct(s1)` | `distinct(s2)` |
| --- | --- | --- | --- | --- | --- |
| 1 | (0, 0, 1) | "a" | "b" | 1 | 1 |
| 2 | (1, 1, 2) | "b" | "a" | 1 | 1 |

**Example 2:**

**Input:** s = "kkk"

**Output:** 4

**Explanation:**

There are 4 valid triplets:

| No. | `(i, j, k)` | `s1` | `s2` | `distinct(s1)` | `distinct(s2)` |
| --- | --- | --- | --- | --- | --- |
| 1 | (0, 0, 1) | "k" | "k" | 1 | 1 |
| 2 | (0, 0, 2) | "k" | "kk" | 1 | 1 |
| 3 | (0, 1, 2) | "kk" | "k" | 1 | 1 |
| 4 | (1, 1, 2) | "k" | "k" | 1 | 1 |

**Example 3:**

**Input:** s = "abcac"

**Output:** 7

**Explanation:**

There are 7 valid triplets:

| No. | `(i, j, k)` | `s1` | `s2` | `distinct(s1)` | `distinct(s2)` |
| --- | --- | --- | --- | --- | --- |
| 1 | (0, 0, 1) | "a" | "b" | 1 | 1 |
| 2 | (1, 1, 2) | "b" | "c" | 1 | 1 |
| 3 | (2, 2, 3) | "c" | "a" | 1 | 1 |
| 4 | (3, 3, 4) | "a" | "c" | 1 | 1 |
| 5 | (0, 1, 3) | "ab" | "ca" | 2 | 2 |
| 6 | (0, 1, 4) | "ab" | "cac" | 2 | 2 |
| 7 | (1, 2, 4) | "bc" | "ac" | 2 | 2 |

**Constraints:**

- `2 <= s.length <= 105`
- `s` consists of lowercase English letters.

## Hints

- **1a (Occurrence Positions)**: At each split, multiply the number of left substrings and right substrings having exactly `d` distinct characters, then sum over `d`.
- **1b (Occurrence Positions)**: Sort the last-occurrence positions on the left in decreasing order and the first-occurrence positions on the right in increasing order. Consecutive gaps give the counts for each `d`, using -1 and `n` as sentinels.
- **1c (Occurrence Positions)**: When the split advances, only one character's occurrence positions change. Maintain the two ordered lists and evaluate their gaps in `O(26)` time per split.
- **2a (Sliding Windows)**: For each distinct-character count `d`, sliding windows can count substrings ending at every position with exactly `d` distinct characters by subtracting the counts for at most `d - 1` from those for at most `d`.
- **2b (Sliding Windows)**: Store these counts for left substrings. Apply the same technique to the reversed string to obtain the corresponding right-substring counts.
- **2c (Sliding Windows)**: Combine matching counts at every split. There are only 26 possible distinct-character counts, giving `O(26 * n)` time. Accumulate the answer using 64-bit arithmetic.

## Similar Questions

- [统计神奇子字符串对 I](https://leetcode.cn/problems/count-magical-substring-pairs-i/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def countMagicalPairs(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long countMagicalPairs(string s) {
        
    }
};
```
