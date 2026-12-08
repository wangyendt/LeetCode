---
id: "3658"
slug: "gcd-of-odd-and-even-sums"
difficulty: "Easy"
category: "Algorithms"
tags: ["math","number-theory"]
ac_rate: 87.316868982838
likes: 13
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/gcd-of-odd-and-even-sums/"
leetcode_com_url: "https://leetcode.com/problems/gcd-of-odd-and-even-sums/"
---

# 3658. 奇数和与偶数和的最大公约数 / GCD of Odd and Even Sums

## 中文题目

给你一个整数 `n`。请你计算以下两个值的 **最大公约数**（GCD）：

- `sumOdd`：最小的 `n` 个正奇数的总和。
- `sumEven`：最小的 `n` 个正偶数的总和。

返回 `sumOdd` 和 `sumEven` 的 GCD。

**示例 1：**

**输入：** n = 4

**输出：** 4

**解释：**

- 前 4 个奇数的总和 `sumOdd = 1 + 3 + 5 + 7 = 16`
- 前 4 个偶数的总和 `sumEven = 2 + 4 + 6 + 8 = 20`

因此，`GCD(sumOdd, sumEven) = GCD(16, 20) = 4`。

**示例 2：**

**输入：** n = 5

**输出：** 5

**解释：**

- 前 5 个奇数的总和 `sumOdd = 1 + 3 + 5 + 7 + 9 = 25`
- 前 5 个偶数的总和 `sumEven = 2 + 4 + 6 + 8 + 10 = 30`

因此，`GCD(sumOdd, sumEven) = GCD(25, 30) = 5`。

**提示：**

- `1 <= n <= 1000`

## English Statement

You are given an integer `n`. Your task is to compute the **GCD** (greatest common divisor) of two values:

- `sumOdd`: the sum of the smallest `n` positive odd numbers.
- `sumEven`: the sum of the smallest `n` positive even numbers.

Return the GCD of `sumOdd` and `sumEven`.

**Example 1:**

**Input:** n = 4

**Output:** 4

**Explanation:**

- Sum of the first 4 odd numbers `sumOdd = 1 + 3 + 5 + 7 = 16`
- Sum of the first 4 even numbers `sumEven = 2 + 4 + 6 + 8 = 20`

Hence, `GCD(sumOdd, sumEven) = GCD(16, 20) = 4`.

**Example 2:**

**Input:** n = 5

**Output:** 5

**Explanation:**

- Sum of the first 5 odd numbers `sumOdd = 1 + 3 + 5 + 7 + 9 = 25`
- Sum of the first 5 even numbers `sumEven = 2 + 4 + 6 + 8 + 10 = 30`

Hence, `GCD(sumOdd, sumEven) = GCD(25, 30) = 5`.

**Constraints:**

- `1 <= n <= 10​​​​​​​00`

## Hints

- The first `n` odd numbers sum to `n * n`
- First `n` even numbers sum to `n * (n + 1)`
- `gcd(n, n + 1) = 1`, so the answer is `n`

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def gcdOfOddEvenSums(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int gcdOfOddEvenSums(int n) {
        
    }
};
```
