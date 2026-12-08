---
id: "4079"
slug: "prime-subset-selection-i"
difficulty: "Medium"
category: "Algorithms"
tags: []
ac_rate: 49.371170590132216
likes: 0
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/prime-subset-selection-i/"
leetcode_com_url: "https://leetcode.com/problems/prime-subset-selection-i/"
---

# 4079. 选择质数子集 I / Prime Subset Selection I

## 中文题目

给你两个整数 `n` 和 `s`。

考虑所有小于等于 `n` 的 **质数**。从中选择一些质数，并满足以下条件：

- 所选质数的 **总和** 小于等于 `s`。
- 所选质数的数量 **最多** 。
- 每个质数 **最多只能选择一次** 。

返回一个包含所选质数的整数数组，并按 **递增** 顺序排列。如果存在多个最优选择，返回其中 **任意一个** 即可。

如果无法选择任何质数，则返回一个 **空** 数组。

**质数** 是大于 1 且只有 1 和它本身两个因数的自然数。

**示例 1：**

**输入：** n = 7, s = 20

**输出：** \[2,3,5,7\]

**解释：**

- 小于等于 `n = 7` 的质数为 2、3、5 和 7。
- 这些质数的总和为 `2 + 3 + 5 + 7 = 17`，小于等于 `s = 20`。
- 因此，答案为 `[2, 3, 5, 7]`。

**示例 2：**

**输入：** n = 15, s = 15

**输出：** \[3,5,7\]

**解释：**

- 小于等于 `n = 15` 的质数为 2、3、5、7、11 和 13。
- 一种可行的选择是 `[3, 5, 7]`，其总和为 `3 + 5 + 7 = 15`。
- 最小的四个可选质数之和为 `2 + 3 + 5 + 7 = 17`，大于 `s = 15`。因此，不可能选择四个或更多质数，最多只能选择三个质数。
- 所以，`[3, 5, 7]` 是一种可行答案。其他合法答案还包括 `[2, 3, 5]`、`[2, 3, 7]` 和 `[2, 5, 7]`。

**示例 3：**

**输入：** n = 5, s = 1

**输出：** \[\]

**解释：**

- 最小的质数是 2，大于 `s = 1`。
- 因此，无法选择任何质数，答案为空数组。

**提示：**

- `1 <= n <= 106`
- `1 <= s <= 109`

## English Statement

You are given two integers `n` and `s`.

Consider all **prime** numbers less than or equal to `n`. Select some of these primes such that:

- The **sum** of the selected primes is less than or equal to `s`.
- The number of selected primes is **maximized**.
- Each prime can be selected **at most once**.

Return an integer array containing the selected primes in **increasing** order. If multiple optimal selections exist, return **any** of them.

If no prime can be selected, return an **empty** array.

**Example 1:**

**Input:** n = 7, s = 20

**Output:** \[2,3,5,7\]

**Explanation:**

- The prime numbers less than or equal to `n = 7` are 2, 3, 5, and 7.
- The sum of all these primes is `2 + 3 + 5 + 7 = 17`, which is less than or equal to `s = 20`.
- Thus, the answer is `[2, 3, 5, 7]`.

**Example 2:**

**Input:** n = 15, s = 15

**Output:** \[3,5,7\]

**Explanation:**

- The prime numbers less than or equal to `n = 15` are 2, 3, 5, 7, 11, and 13.
- One possible selection is `[3, 5, 7]`, whose sum is `3 + 5 + 7 = 15`.
- The four smallest available primes have sum `2 + 3 + 5 + 7 = 17`, which exceeds `s = 15`. Therefore, selecting four or more primes is impossible, and the maximum number of selected primes is three.
- Thus, `[3, 5, 7]` is one possible answer. Other valid answers include `[2, 3, 5]`, `[2, 3, 7]`, and `[2, 5, 7]`.

**Example 3:**

**Input:** n = 5, s = 1

**Output:** \[\]

**Explanation:**

- The smallest prime number is 2, which is greater than `s = 1`.
- Thus, no prime can be selected, so the answer is an empty array.

**Constraints:**

- `1 <= n <= 106`
- `1 <= s <= 109`

## Hints

- Use the Sieve of Eratosthenes to generate all primes at most `n`.
- Among selections containing the same number of primes, the smallest primes have the smallest total sum.
- Select primes in increasing order until adding the next prime would exceed `s`.

## Similar Questions

- [选择质数子集 II](https://leetcode.cn/problems/prime-subset-selection-ii/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def maxPrimes(self, n: int, s: int) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> maxPrimes(int n, int s) {
        
    }
};
```
