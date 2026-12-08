---
id: "1175"
slug: "prime-arrangements"
difficulty: "Easy"
category: "Algorithms"
tags: ["math","primality-test","sieve-theory","prime-number-sieve"]
ac_rate: 57.6528851204322
likes: 133
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/prime-arrangements/"
leetcode_com_url: "https://leetcode.com/problems/prime-arrangements/"
---

# 1175. 质数排列 / Prime Arrangements

## 中文题目

请你帮忙给从 `1` 到 `n` 的数设计排列方案，使得所有的「质数」都应该被放在「质数索引」（索引从 1 开始）上；你需要返回可能的方案总数。

让我们一起来回顾一下「质数」：质数一定是大于 1 的，并且不能用两个小于它的正整数的乘积来表示。

由于答案可能会很大，所以请你返回答案 **模 mod `10^9 + 7`** 之后的结果即可。

**示例 1：**

```
输入：n = 5
输出：12
解释：举个例子，[1,2,5,4,3] 是一个有效的排列，但 [5,2,3,4,1] 不是，因为在第二种情况里质数 5 被错误地放在索引为 1 的位置上。
```

**示例 2：**

```
输入：n = 100
输出：682289015
```

**提示：**

- `1 <= n <= 100`

## English Statement

Return the number of permutations of 1 to `n` so that prime numbers are at prime indices (1-indexed.)

*(Recall that an integer is prime if and only if it is greater than 1, and cannot be written as a product of two positive integers both smaller than it.)*

Since the answer may be large, return the answer **modulo `10^9 + 7`**.

**Example 1:**

```
Input: n = 5
Output: 12
Explanation: For example [1,2,5,4,3] is a valid permutation, but [5,2,3,4,1] is not because the prime number 5 is at index 1.
```

**Example 2:**

```
Input: n = 100
Output: 682289015
```

**Constraints:**

- `1 <= n <= 100`

## Hints

- Solve the problem for prime numbers and composite numbers separately.
- Multiply the number of permutations of prime numbers over prime indices with the number of permutations of composite numbers over composite indices.
- The number of permutations equals the factorial.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def numPrimeArrangements(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numPrimeArrangements(int n) {
        
    }
};
```
