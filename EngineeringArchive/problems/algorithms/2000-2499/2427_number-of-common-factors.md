---
id: "2427"
slug: "number-of-common-factors"
difficulty: "Easy"
category: "Algorithms"
tags: ["math","enumeration","greatest-common-divisor","number-theory","euclidean-algorithm"]
ac_rate: 78.76137725520681
likes: 76
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/number-of-common-factors/"
leetcode_com_url: "https://leetcode.com/problems/number-of-common-factors/"
---

# 2427. 公因子的数目 / Number of Common Factors

## 中文题目

给你两个正整数 `a` 和 `b` ，返回 `a` 和 `b` 的 **公** 因子的数目。

如果 `x` 可以同时整除 `a` 和 `b` ，则认为 `x` 是 `a` 和 `b` 的一个 **公因子** 。

**示例 1：**

```
输入：a = 12, b = 6
输出：4
解释：12 和 6 的公因子是 1、2、3、6 。
```

**示例 2：**

```
输入：a = 25, b = 30
输出：2
解释：25 和 30 的公因子是 1、5 。
```

**提示：**

- `1 <= a, b <= 1000`

## English Statement

Given two positive integers `a` and `b`, return *the number of **common** factors of* `a` *and* `b`.

An integer `x` is a **common factor** of `a` and `b` if `x` divides both `a` and `b`.

**Example 1:**

```
Input: a = 12, b = 6
Output: 4
Explanation: The common factors of 12 and 6 are 1, 2, 3, 6.
```

**Example 2:**

```
Input: a = 25, b = 30
Output: 2
Explanation: The common factors of 25 and 30 are 1, 5.
```

**Constraints:**

- `1 <= a, b <= 1000`

## Hints

- For each integer in range \[1,1000\], check if it’s divisible by both A and B.

## Similar Questions

- [计数质数](https://leetcode.cn/problems/count-primes/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def commonFactors(self, a: int, b: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int commonFactors(int a, int b) {
        
    }
};
```
