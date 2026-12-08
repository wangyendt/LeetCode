---
id: "3770"
slug: "largest-prime-from-consecutive-prime-sum"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","math","number-theory"]
ac_rate: 41.954787234042556
likes: 9
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/largest-prime-from-consecutive-prime-sum/"
leetcode_com_url: "https://leetcode.com/problems/largest-prime-from-consecutive-prime-sum/"
---

# 3770. 可表示为连续质数和的最大质数 / Largest Prime from Consecutive Prime Sum

## 中文题目

给你一个整数 `n`。

返回小于或等于 `n` 的**最大质数**，该质数可以表示为从 2 开始的一个或多个 **连续质数** 之和。如果不存在这样的质数，则返回 0。

质数是大于 1 的自然数，且只有两个因数：1 和它本身。

**示例 1：**

**输入：** n = 20

**输出：** 17

**解释：**

小于或等于 `n = 20`，且是连续质数和的质数有：

- `2 = 2`
- `5 = 2 + 3`
- `17 = 2 + 3 + 5 + 7`

其中最大的质数是 17，因此答案是 17。

**示例 2：**

**输入：** n = 2

**输出：** 2

**解释：**

唯一小于或等于 2 的连续质数和是 2 本身。

**提示：**

- `1 <= n <= 5 * 105`

## English Statement

You are given an integer `n`.

Return the **largest prime number** less than or equal to `n` that can be expressed as the **sum** of one or more **consecutive prime numbers** starting from 2. If no such number exists, return 0.

**Example 1:**

**Input:** n = 20

**Output:** 17

**Explanation:**

The prime numbers less than or equal to `n = 20` which are consecutive prime sums are:

- `2 = 2`
- `5 = 2 + 3`
- `17 = 2 + 3 + 5 + 7`

The largest is 17, so it is the answer.

**Example 2:**

**Input:** n = 2

**Output:** 2

**Explanation:**

The only consecutive prime sum less than or equal to 2 is 2 itself.

**Constraints:**

- `1 <= n <= 5 * 105`

## Hints

- Generate all prime numbers up to `n` (use sieve or trial division).
- Compute consecutive sums starting from 2 until the sum exceeds `n`.
- Find the largest sum that is also a prime.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def largestPrime(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int largestPrime(int n) {
        
    }
};
```
