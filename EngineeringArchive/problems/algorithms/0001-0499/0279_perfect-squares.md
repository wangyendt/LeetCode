---
id: "279"
slug: "perfect-squares"
difficulty: "Medium"
category: "Algorithms"
tags: ["breadth-first-search","math","dynamic-programming","knapsack-problem","complete-knapsack"]
ac_rate: 68.23712132506027
likes: 2410
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/perfect-squares/"
leetcode_com_url: "https://leetcode.com/problems/perfect-squares/"
---

# 279. 完全平方数 / Perfect Squares

## 中文题目

给你一个整数 `n` ，返回 *和为 `n` 的完全平方数的最少数量* 。

**完全平方数** 是一个整数，其值等于另一个整数的平方；换句话说，其值等于一个整数自乘的积。例如，`1`、`4`、`9` 和 `16` 都是完全平方数，而 `3` 和 `11` 不是。

**示例 1：**

```
输入：n = 12
输出：3 
解释：12 = 4 + 4 + 4
```

**示例 2：**

```
输入：n = 13
输出：2
解释：13 = 4 + 9
```

**提示：**

- `1 <= n <= 104`

## English Statement

Given an integer `n`, return *the least number of perfect square numbers that sum to* `n`.

A **perfect square** is an integer that is the square of an integer; in other words, it is the product of some integer with itself. For example, `1`, `4`, `9`, and `16` are perfect squares while `3` and `11` are not.

**Example 1:**

```
Input: n = 12
Output: 3
Explanation: 12 = 4 + 4 + 4.
```

**Example 2:**

```
Input: n = 13
Output: 2
Explanation: 13 = 4 + 9.
```

**Constraints:**

- `1 <= n <= 104`

## Hints

_No hints available._

## Similar Questions

- [计数质数](https://leetcode.cn/problems/count-primes/) (Medium)
- [丑数 II](https://leetcode.cn/problems/ugly-number-ii/) (Medium)
- [将一个数字表示成幂的和的方案数](https://leetcode.cn/problems/ways-to-express-an-integer-as-sum-of-powers/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def numSquares(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numSquares(int n) {
        
    }
};
```
