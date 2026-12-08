---
id: "2507"
slug: "smallest-value-after-replacing-with-sum-of-prime-factors"
difficulty: "Medium"
category: "Algorithms"
tags: ["math","number-theory","primality-test","sieve-theory","simulation","prime-number-sieve","prime-factorization"]
ac_rate: 52.984952120383035
likes: 29
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/smallest-value-after-replacing-with-sum-of-prime-factors/"
leetcode_com_url: "https://leetcode.com/problems/smallest-value-after-replacing-with-sum-of-prime-factors/"
---

# 2507. 使用质因数之和替换后可以取到的最小值 / Smallest Value After Replacing With Sum of Prime Factors

## 中文题目

给你一个正整数 `n` 。

请你将 `n` 的值替换为 `n` 的 **质因数** 之和，重复这一过程。

- 注意，如果 `n` 能够被某个质因数多次整除，则在求和时，应当包含这个质因数同样次数。

返回 `n` 可以取到的最小值。

**示例 1：**

```
输入：n = 15
输出：5
解释：最开始，n = 15 。
15 = 3 * 5 ，所以 n 替换为 3 + 5 = 8 。
8 = 2 * 2 * 2 ，所以 n 替换为 2 + 2 + 2 = 6 。
6 = 2 * 3 ，所以 n 替换为 2 + 3 = 5 。
5 是 n 可以取到的最小值。
```

**示例 2：**

```
输入：n = 3
输出：3
解释：最开始，n = 3 。
3 是 n 可以取到的最小值。
```

**提示：**

- `2 <= n <= 105`

## English Statement

You are given a positive integer `n`.

Continuously replace `n` with the sum of its **prime factors**.

- Note that if a prime factor divides `n` multiple times, it should be included in the sum as many times as it divides `n`.

Return *the smallest value* `n` *will take on.*

**Example 1:**

```
Input: n = 15
Output: 5
Explanation: Initially, n = 15.
15 = 3 * 5, so replace n with 3 + 5 = 8.
8 = 2 * 2 * 2, so replace n with 2 + 2 + 2 = 6.
6 = 2 * 3, so replace n with 2 + 3 = 5.
5 is the smallest value n will take on.
```

**Example 2:**

```
Input: n = 3
Output: 3
Explanation: Initially, n = 3.
3 is the smallest value n will take on.
```

**Constraints:**

- `2 <= n <= 105`

## Hints

- Every time you replace n, it will become smaller until it is a prime number, where it will keep the same value each time you replace it.
- n decreases logarithmically, allowing you to simulate the process.
- To find the prime factors, iterate through all numbers less than n from least to greatest and find the maximum number of times each number divides n.

## Similar Questions

- [快乐数](https://leetcode.cn/problems/happy-number/) (Easy)
- [两个键的键盘](https://leetcode.cn/problems/2-keys-keyboard/) (Medium)
- [生成乘积数组的方案数](https://leetcode.cn/problems/count-ways-to-make-array-with-product/) (Hard)
- [数组乘积中的不同质因数数目](https://leetcode.cn/problems/distinct-prime-factors-of-product-of-array/) (Medium)
- [使数组非递减的最少除法操作次数](https://leetcode.cn/problems/minimum-division-operations-to-make-array-non-decreasing/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def smallestValue(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int smallestValue(int n) {
        
    }
};
```
