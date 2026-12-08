---
id: "1808"
slug: "maximize-number-of-nice-divisors"
difficulty: "Hard"
category: "Algorithms"
tags: ["recursion","math","number-theory"]
ac_rate: 31.23818856302933
likes: 49
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximize-number-of-nice-divisors/"
leetcode_com_url: "https://leetcode.com/problems/maximize-number-of-nice-divisors/"
---

# 1808. 好因子的最大数目 / Maximize Number of Nice Divisors

## 中文题目

给你一个正整数 `primeFactors` 。你需要构造一个正整数 `n` ，它满足以下条件：

- `n` 质因数（质因数需要考虑重复的情况）的数目 **不超过** `primeFactors` 个。
- `n` 好因子的数目最大化。如果 `n` 的一个因子可以被 `n` 的每一个质因数整除，我们称这个因子是 **好因子** 。比方说，如果 `n = 12` ，那么它的质因数为 `[2,2,3]` ，那么 `6` 和 `12` 是好因子，但 `3` 和 `4` 不是。

请你返回 `n` 的好因子的数目。由于答案可能会很大，请返回答案对 `109 + 7` **取余** 的结果。

请注意，一个质数的定义是大于 `1` ，且不能被分解为两个小于该数的自然数相乘。一个数 `n` 的质因子是将 `n` 分解为若干个质因子，且它们的乘积为 `n` 。

**示例 1：**

```
输入：primeFactors = 5
输出：6
解释：200 是一个可行的 n 。
它有 5 个质因子：[2,2,2,5,5] ，且有 6 个好因子：[10,20,40,50,100,200] 。
不存在别的 n 有至多 5 个质因子，且同时有更多的好因子。
```

**示例 2：**

```
输入：primeFactors = 8
输出：18
```

**提示：**

- `1 <= primeFactors <= 109`

## English Statement

You are given a positive integer `primeFactors`. You are asked to construct a positive integer `n` that satisfies the following conditions:

- The number of prime factors of `n` (not necessarily distinct) is **at most** `primeFactors`.
- The number of nice divisors of `n` is maximized. Note that a divisor of `n` is **nice** if it is divisible by every prime factor of `n`. For example, if `n = 12`, then its prime factors are `[2,2,3]`, then `6` and `12` are nice divisors, while `3` and `4` are not.

Return *the number of nice divisors of* `n`. Since that number can be too large, return it **modulo** `109 + 7`.

Note that a prime number is a natural number greater than `1` that is not a product of two smaller natural numbers. The prime factors of a number `n` is a list of prime numbers such that their product equals `n`.

**Example 1:**

```
Input: primeFactors = 5
Output: 6
Explanation: 200 is a valid value of n.
It has 5 prime factors: [2,2,2,5,5], and it has 6 nice divisors: [10,20,40,50,100,200].
There is not other value of n that has at most 5 prime factors and more nice divisors.
```

**Example 2:**

```
Input: primeFactors = 8
Output: 18
```

**Constraints:**

- `1 <= primeFactors <= 109`

## Hints

- The number of nice divisors is equal to the product of the count of each prime factor. Then the problem is reduced to: given n, find a sequence of numbers whose sum equals n and whose product is maximized.
- This sequence can have no numbers that are larger than 4. Proof: if it contains a number x that is larger than 4, then you can replace x with floor(x/2) and ceil(x/2), and floor(x/2) \* ceil(x/2) > x. You can also replace 4s with two 2s. Hence, there will always be optimal solutions with only 2s and 3s.
- If there are three 2s, you can replace them with two 3s to get a better product. Hence, you'll never have more than two 2s.
- Keep adding 3s as long as n ≥ 5.

## Similar Questions

- [整数拆分](https://leetcode.cn/problems/integer-break/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maxNiceDivisors(self, primeFactors: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxNiceDivisors(int primeFactors) {
        
    }
};
```
