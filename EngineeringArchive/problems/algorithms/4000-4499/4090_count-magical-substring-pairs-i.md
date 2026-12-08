---
id: "4090"
slug: "count-magical-substring-pairs-i"
difficulty: "Medium"
category: "Algorithms"
tags: []
ac_rate: 58.085277554304106
likes: 0
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-magical-substring-pairs-i/"
leetcode_com_url: "https://leetcode.com/problems/count-magical-substring-pairs-i/"
---

# 4090. 统计神奇子字符串对 I / Count Magical Substring Pairs I

## 中文题目

给你一个长度为 `n` 且仅由小写英文字母组成的字符串 `s`。

对于满足 `0 <= i <= j < k < n` 的每一个下标三元组 `(i, j, k)`，定义：

- `s1 = s[i..j]`
- `s2 = s[j + 1..k]`

如果 `s1` 中 **不同** 字符的数量 **等于** `s2` 中 **不同** 字符的数量，则称这对 **子字符串** `(s1, s2)` 是 **神奇** 的。

返回满足 `(s1, s2)` 是 **神奇** 对的 **三元组** `(i, j, k)` 的数量。

**子字符串** 是字符串中连续的 **非空** 字符序列。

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

- `2 <= s.length <= 2000`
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

- `2 <= s.length <= 2000`
- `s` consists of lowercase English letters.

## Hints

- **1a (Quadratic Enumeration)**: Precompute `right[start][d]`, the number of substrings starting at `start` with exactly `d` distinct characters, by extending each starting position.
- **1b (Quadratic Enumeration)**: Enumerate `s[i..j]` while maintaining its distinct-character count `d`. Add `right[j + 1][d]` whenever the second substring can be non-empty.
- **2a (Occurrence Positions)**: For each split, count substrings ending on its left and starting on its right for every possible distinct-character count. Multiply matching counts.
- **2b (Occurrence Positions)**: These counts come from gaps between sorted last-occurrence positions on the left and sorted first-occurrence positions on the right. Use -1 and `n` as boundary sentinels.

## Similar Questions

- [统计神奇子字符串对 II](https://leetcode.cn/problems/count-magical-substring-pairs-ii/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def countMagicalPairs(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countMagicalPairs(string s) {
        
    }
};
```
