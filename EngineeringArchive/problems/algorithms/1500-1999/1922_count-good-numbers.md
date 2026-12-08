---
id: "1922"
slug: "count-good-numbers"
difficulty: "Medium"
category: "Algorithms"
tags: ["recursion","math"]
ac_rate: 49.473887233996955
likes: 66
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/count-good-numbers/"
leetcode_com_url: "https://leetcode.com/problems/count-good-numbers/"
---

# 1922. 统计好数字的数目 / Count Good Numbers

## 中文题目

我们称一个数字字符串是 **好数字** 当它满足（下标从 **0** 开始）**偶数** 下标处的数字为 **偶数** 且 **奇数** 下标处的数字为 **质数** （`2`，`3`，`5` 或 `7`）。

- 比方说，`"2582"` 是好数字，因为偶数下标处的数字（`2` 和 `8`）是偶数且奇数下标处的数字（`5` 和 `2`）为质数。但 `"3245"` **不是** 好数字，因为 `3` 在偶数下标处但不是偶数。

给你一个整数 `n` ，请你返回长度为 `n` 且为好数字的数字字符串 **总数** 。由于答案可能会很大，请你将它对 `109 + 7` **取余后返回** 。

一个 **数字字符串** 是每一位都由 `0` 到 `9` 组成的字符串，且可能包含前导 0 。

**示例 1：**

```
输入：n = 1
输出：5
解释：长度为 1 的好数字包括 "0"，"2"，"4"，"6"，"8" 。
```

**示例 2：**

```
输入：n = 4
输出：400
```

**示例 3：**

```
输入：n = 50
输出：564908303
```

**提示：**

- `1 <= n <= 1015`

## English Statement

A digit string is **good** if the digits **(0-indexed)** at **even** indices are **even** and the digits at **odd** indices are **prime** (`2`, `3`, `5`, or `7`).

- For example, `"2582"` is good because the digits (`2` and `8`) at even positions are even and the digits (`5` and `2`) at odd positions are prime. However, `"3245"` is **not** good because `3` is at an even index but is not even.

Given an integer `n`, return *the **total** number of good digit strings of length* `n`. Since the answer may be large, **return it modulo** `109 + 7`.

A **digit string** is a string consisting of digits `0` through `9` that may contain leading zeros.

**Example 1:**

```
Input: n = 1
Output: 5
Explanation: The good numbers of length 1 are "0", "2", "4", "6", "8".
```

**Example 2:**

```
Input: n = 4
Output: 400
```

**Example 3:**

```
Input: n = 50
Output: 564908303
```

**Constraints:**

- `1 <= n <= 1015`

## Hints

- Is there a formula we can use to find the count of all the good numbers?
- Exponentiation can be done very fast if we looked at the binary bits of n.

## Similar Questions

- [统计恰好有 K 个相等相邻元素的数组数目](https://leetcode.cn/problems/count-the-number-of-arrays-with-k-matching-adjacent-elements/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def countGoodNumbers(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countGoodNumbers(long long n) {
        
    }
};
```
