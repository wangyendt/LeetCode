---
id: "4078"
slug: "three-fibonacci-sum"
difficulty: "Easy"
category: "Algorithms"
tags: []
ac_rate: 69.03811252268602
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/three-fibonacci-sum/"
leetcode_com_url: "https://leetcode.com/problems/three-fibonacci-sum/"
---

# 4078. 连续三项斐波那契数之和 / Three Fibonacci Sum

## 中文题目

给你一个整数 `n`。

**斐波那契数列** 以 0 和 1 开始，之后的每个数都是前两个数之和。它的前几项为 `0, 1, 1, 2, 3, 5, 8, 13, ...`。

如果 `n` 可以表示为斐波那契数列中 **连续三项之和**，则返回 `true`；否则返回 `false`。

**示例 1：**

**输入：** n = 16

**输出：** true

**解释：**

连续三项 3、5 和 8 的和为 `3 + 5 + 8 = 16`。

**示例 2：**

**输入：** n = 8

**输出：** false

**解释：**

虽然 `1 + 2 + 5 = 8`，但这三项在斐波那契数列中并不连续。不存在连续三项的和等于 8。

**示例 3：**

**输入：** n = 2

**输出：** true

**解释：**

斐波那契数列的前三项之和为 `0 + 1 + 1 = 2`。

**提示：**

- `1 <= n <= 109`

## English Statement

You are given an integer `n`.

The **Fibonacci sequence** starts with 0 and 1, and each subsequent number is the sum of the previous two numbers. Its first few terms are `0, 1, 1, 2, 3, 5, 8, 13, ...`.

Return `true` if `n` can be expressed as the sum of **three consecutive terms** in the Fibonacci sequence, and `false` otherwise.

**Example 1:**

**Input:** n = 16

**Output:** true

**Explanation:**

The three consecutive terms 3, 5, and 8 have a sum of `3 + 5 + 8 = 16`.

**Example 2:**

**Input:** n = 8

**Output:** false

**Explanation:**

Although `1 + 2 + 5 = 8`, these terms are not consecutive in the Fibonacci sequence. No three consecutive terms have a sum of 8.

**Example 3:**

**Input:** n = 2

**Output:** true

**Explanation:**

The first three terms have a sum of `0 + 1 + 1 = 2`.

**Constraints:**

- `1 <= n <= 109`

## Hints

- **1a (Sequence Generation)**: Generate consecutive Fibonacci triples and compare their sums with `n`. Stop when the sum exceeds `n`.
- **2a (Fibonacci Identity)**: For consecutive Fibonacci terms `a`, `b`, and `c`, we have `a + b == c`, so their sum is `2 * c`.
- **2b (Fibonacci Identity)**: Thus, `n` must be even and `n / 2` must be a positive Fibonacci number.
- **2c (Fibonacci Identity)**: A positive integer `x` is Fibonacci exactly when `5 * x * x + 4` or `5 * x * x - 4` is a perfect square.

## Similar Questions

- [斐波那契数](https://leetcode.cn/problems/fibonacci-number/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def threeFibonacciSum(self, n: int) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool threeFibonacciSum(int n) {
        
    }
};
```
