---
id: "3918"
slug: "sum-of-primes-between-number-and-its-reverse"
difficulty: "Medium"
category: "Algorithms"
tags: ["math","number-theory"]
ac_rate: 81.33418858242463
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/sum-of-primes-between-number-and-its-reverse/"
leetcode_com_url: "https://leetcode.com/problems/sum-of-primes-between-number-and-its-reverse/"
---

# 3918. 数与其逆序数之间的质数和 / Sum of Primes Between Number and Its Reverse

## 中文题目

给你一个整数 `n`。

令 `r` 为将 `n` 的数字反转后得到的整数。

返回从 `min(n, r)` 到 `max(n, r)`（包含两端）之间所有 质数 的 **总和**。

**示例 1：**

**输入：** n = 13

**输出：** 132

**解释：**

- 13 反转后为 31。因此，范围为 `[13, 31]`。
- 该范围内的质数有 13、17、19、23、29 和 31。
- 这些质数的总和为 `13 + 17 + 19 + 23 + 29 + 31 = 132`。

**示例 2：**

**输入：** n = 10

**输出：** 17

**解释：**

- 10 反转后为 1。因此，范围为 `[1, 10]`。
- 该范围内的质数有 2、3、5 和 7。
- 这些质数的总和为 `2 + 3 + 5 + 7 = 17`。

**示例 3：**

**输入：** n = 8

**输出：** 0

**解释：**

- 8 反转后仍为 8。因此，范围为 `[8, 8]`。
- 该范围内没有质数，所以总和为 0。

**提示：**

- `1 <= n <= 1000`

## English Statement

You are given an integer `n`.

Let `r` be the integer formed by reversing the digits of `n`.

Return the **sum** of all prime numbers between `min(n, r)` and `max(n, r)`, inclusive.

**Example 1:**

**Input:** n = 13

**Output:** 132

**Explanation:**

- The reverse of 13 is 31. Thus, the range is `[13, 31]`.
- The prime numbers in this range are 13, 17, 19, 23, 29, and 31.
- The sum of these prime numbers is `13 + 17 + 19 + 23 + 29 + 31 = 132`.

**Example 2:**

**Input:** n = 10

**Output:** 17

**Explanation:**

- The reverse of 10 is 1. Thus, the range is `[1, 10]`.
- The prime numbers in this range are 2, 3, 5, and 7.
- The sum of these prime numbers is `2 + 3 + 5 + 7 = 17`.

**Example 3:**

**Input:** n = 8

**Output:** 0

**Explanation:**

- The reverse of 8 is 8. Thus, the range is `[8, 8]`.
- There are no prime numbers in this range, so the sum is 0.

**Constraints:**

- `1 <= n <= 1000`

## Hints

- Simulate as described

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def sumOfPrimesInRange(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int sumOfPrimesInRange(int n) {
        
    }
};
```
