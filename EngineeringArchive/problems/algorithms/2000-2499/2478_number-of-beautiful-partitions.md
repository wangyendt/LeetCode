---
id: "2478"
slug: "number-of-beautiful-partitions"
difficulty: "Hard"
category: "Algorithms"
tags: ["string","dynamic-programming","prefix-sum"]
ac_rate: 41.67949146871864
likes: 41
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/number-of-beautiful-partitions/"
leetcode_com_url: "https://leetcode.com/problems/number-of-beautiful-partitions/"
---

# 2478. 完美分割的方案数 / Number of Beautiful Partitions

## 中文题目

给你一个字符串 `s` ，每个字符是数字 `'1'` 到 `'9'` ，再给你两个整数 `k` 和 `minLength` 。

如果对 `s` 的分割满足以下条件，那么我们认为它是一个 **完美** 分割：

- `s` 被分成 `k` 段互不相交的子字符串。
- 每个子字符串长度都 **至少** 为 `minLength` 。
- 每个子字符串的第一个字符都是一个 **质数** 数字，最后一个字符都是一个 **非质数** 数字。质数数字为 `'2'` ，`'3'` ，`'5'` 和 `'7'` ，剩下的都是非质数数字。

请你返回 `s` 的 **完美** 分割数目。由于答案可能很大，请返回答案对 `109 + 7` **取余** 后的结果。

一个 **子字符串** 是字符串中一段连续字符串序列。

**示例 1：**

```
输入：s = "23542185131", k = 3, minLength = 2
输出：3
解释：存在 3 种完美分割方案：
"2354 | 218 | 5131"
"2354 | 21851 | 31"
"2354218 | 51 | 31"
```

**示例 2：**

```
输入：s = "23542185131", k = 3, minLength = 3
输出：1
解释：存在一种完美分割方案："2354 | 218 | 5131" 。
```

**示例 3：**

```
输入：s = "3312958", k = 3, minLength = 1
输出：1
解释：存在一种完美分割方案："331 | 29 | 58" 。
```

**提示：**

- `1 <= k, minLength <= s.length <= 1000`
- `s` 每个字符都为数字 `'1'` 到 `'9'` 之一。

## English Statement

You are given a string `s` that consists of the digits `'1'` to `'9'` and two integers `k` and `minLength`.

A partition of `s` is called **beautiful** if:

- `s` is partitioned into `k` non-intersecting substrings.
- Each substring has a length of **at least** `minLength`.
- Each substring starts with a **prime** digit and ends with a **non-prime** digit. Prime digits are `'2'`, `'3'`, `'5'`, and `'7'`, and the rest of the digits are non-prime.

Return *the number of **beautiful** partitions of* `s`. Since the answer may be very large, return it **modulo** `109 + 7`.

A **substring** is a contiguous sequence of characters within a string.

**Example 1:**

```
Input: s = "23542185131", k = 3, minLength = 2
Output: 3
Explanation: There exists three ways to create a beautiful partition:
"2354 | 218 | 5131"
"2354 | 21851 | 31"
"2354218 | 51 | 31"
```

**Example 2:**

```
Input: s = "23542185131", k = 3, minLength = 3
Output: 1
Explanation: There exists one way to create a beautiful partition: "2354 | 218 | 5131".
```

**Example 3:**

```
Input: s = "3312958", k = 3, minLength = 1
Output: 1
Explanation: There exists one way to create a beautiful partition: "331 | 29 | 58".
```

**Constraints:**

- `1 <= k, minLength <= s.length <= 1000`
- `s` consists of the digits `'1'` to `'9'`.

## Hints

- Try using a greedy approach where you take as many digits as possible from the left of the string for each partition.
- You can also use a dynamic programming approach, let an array dp where dp\[i\] is the solution of the problem for the prefix of the string ending at index i, the answer of the problem will be dp\[n-1\]. What are the transitions of this dp?

## Similar Questions

- [恢复数组](https://leetcode.cn/problems/restore-the-array/) (Hard)
- [划分数字的方案数](https://leetcode.cn/problems/number-of-ways-to-separate-numbers/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def beautifulPartitions(self, s: str, k: int, minLength: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int beautifulPartitions(string s, int k, int minLength) {
        
    }
};
```
