---
id: "3345"
slug: "smallest-divisible-digit-product-i"
difficulty: "Easy"
category: "Algorithms"
tags: ["math","enumeration"]
ac_rate: 69.204719248416
likes: 11
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/smallest-divisible-digit-product-i/"
leetcode_com_url: "https://leetcode.com/problems/smallest-divisible-digit-product-i/"
---

# 3345. 最小可整除数位乘积 I / Smallest Divisible Digit Product I

## 中文题目

给你两个整数 `n` 和 `t` 。请你返回大于等于 `n` 的 **最小** 整数，且该整数的 **各数位之积** 能被 `t` 整除。

**示例 1：**

**输入：**n = 10, t = 2

**输出：**10

**解释：**

10 的数位乘积为 0 ，可以被 2 整除，所以它是大于等于 10 且满足题目要求的最小整数。

**示例 2：**

**输入：**n = 15, t = 3

**输出：**16

**解释：**

16 的数位乘积为 6 ，可以被 3 整除，所以它是大于等于 15 且满足题目要求的最小整数。

**提示：**

- `1 <= n <= 100`
- `1 <= t <= 10`

## English Statement

You are given two integers `n` and `t`. Return the **smallest** number greater than or equal to `n` such that the **product of its digits** is divisible by `t`.

**Example 1:**

**Input:** n = 10, t = 2

**Output:** 10

**Explanation:**

The digit product of 10 is 0, which is divisible by 2, making it the smallest number greater than or equal to 10 that satisfies the condition.

**Example 2:**

**Input:** n = 15, t = 3

**Output:** 16

**Explanation:**

The digit product of 16 is 6, which is divisible by 3, making it the smallest number greater than or equal to 15 that satisfies the condition.

**Constraints:**

- `1 <= n <= 100`
- `1 <= t <= 10`

## Hints

- You have to check at most 10 numbers.
- Apply a brute-force approach by checking each possible number.

## Similar Questions

- [给定数字乘积的最小数字](https://leetcode.cn/problems/smallest-number-with-given-digit-product/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def smallestNumber(self, n: int, t: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int smallestNumber(int n, int t) {
        
    }
};
```
