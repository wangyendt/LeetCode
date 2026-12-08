---
id: "69"
slug: "sqrtx"
difficulty: "Easy"
category: "Algorithms"
tags: ["math","binary-search","newtons-method"]
ac_rate: 38.97133017070807
likes: 1800
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/sqrtx/"
leetcode_com_url: "https://leetcode.com/problems/sqrtx/"
---

# 69. x 的平方根  / Sqrt(x)

## 中文题目

给你一个非负整数 `x` ，计算并返回 `x` 的 **算术平方根** 。

由于返回类型是整数，结果只保留 **整数部分** ，小数部分将被 **舍去 。**

**注意：**不允许使用任何内置指数函数和算符，例如 `pow(x, 0.5)` 或者 `x ** 0.5` 。

**示例 1：**

```
输入：x = 4
输出：2
```

**示例 2：**

```
输入：x = 8
输出：2
解释：8 的算术平方根是 2.82842..., 由于返回类型是整数，小数部分将被舍去。
```

**提示：**

- `0 <= x <= 231 - 1`

## English Statement

Given a non-negative integer `x`, return *the square root of* `x` *rounded down to the nearest integer*. The returned integer should be **non-negative** as well.

You **must not use** any built-in exponent function or operator.

- For example, do not use `pow(x, 0.5)` in c++ or `x ** 0.5` in python.

**Example 1:**

```
Input: x = 4
Output: 2
Explanation: The square root of 4 is 2, so we return 2.
```

**Example 2:**

```
Input: x = 8
Output: 2
Explanation: The square root of 8 is 2.82842..., and since we round it down to the nearest integer, 2 is returned.
```

**Constraints:**

- `0 <= x <= 231 - 1`

## Hints

- Try exploring all integers. (Credits: @annujoshi)
- Use the sorted property of integers to reduced the search space. (Credits: @annujoshi)

## Similar Questions

- [Pow(x, n)](https://leetcode.cn/problems/powx-n/) (Medium)
- [有效的完全平方数](https://leetcode.cn/problems/valid-perfect-square/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def mySqrt(self, x: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int mySqrt(int x) {
        
    }
};
```
