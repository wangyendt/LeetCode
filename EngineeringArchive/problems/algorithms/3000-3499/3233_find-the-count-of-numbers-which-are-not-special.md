---
id: "3233"
slug: "find-the-count-of-numbers-which-are-not-special"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","math","number-theory"]
ac_rate: 41.59466753609013
likes: 53
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-count-of-numbers-which-are-not-special/"
leetcode_com_url: "https://leetcode.com/problems/find-the-count-of-numbers-which-are-not-special/"
---

# 3233. 统计不是特殊数字的数字数量 / Find the Count of Numbers Which Are Not Special

## 中文题目

给你两个 **正整数** `l` 和 `r`。对于任何数字 `x`，`x` 的所有正因数（除了 `x` 本身）被称为 `x` 的 **真因数**。

如果一个数字恰好仅有两个 **真因数**，则称该数字为 **特殊数字**。例如：

- 数字 4 是 **特殊数字**，因为它的真因数为 1 和 2。
- 数字 6 不是 **特殊数字**，因为它的真因数为 1、2 和 3。

返回区间 `[l, r]` 内 **不是 特殊数字** 的数字数量。

**示例 1：**

**输入：** l = 5, r = 7

**输出：** 3

**解释：**

区间 `[5, 7]` 内不存在特殊数字。

**示例 2：**

**输入：** l = 4, r = 16

**输出：** 11

**解释：**

区间 `[4, 16]` 内的特殊数字为 4 和 9。

**提示：**

- `1 <= l <= r <= 109`

## English Statement

You are given 2 **positive** integers `l` and `r`. For any number `x`, all positive divisors of `x` *except* `x` are called the **proper divisors** of `x`.

A number is called **special** if it has exactly 2 **proper divisors**. For example:

- The number 4 is *special* because it has proper divisors 1 and 2.
- The number 6 is *not special* because it has proper divisors 1, 2, and 3.

Return the count of numbers in the range `[l, r]` that are **not** **special**.

**Example 1:**

**Input:** l = 5, r = 7

**Output:** 3

**Explanation:**

There are no special numbers in the range `[5, 7]`.

**Example 2:**

**Input:** l = 4, r = 16

**Output:** 11

**Explanation:**

The special numbers in the range `[4, 16]` are 4 and 9.

**Constraints:**

- `1 <= l <= r <= 109`

## Hints

- A special number must be a square of a prime number.
- We need to find all primes in the range `[sqrt(l), sqrt(r)]`.
- Use sieve to find primes till `sqrt(109)`.

## Similar Questions

- [计数质数](https://leetcode.cn/problems/count-primes/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def nonSpecialCount(self, l: int, r: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int nonSpecialCount(int l, int r) {
        
    }
};
```
