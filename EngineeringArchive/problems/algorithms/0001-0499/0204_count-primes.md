---
id: "204"
slug: "count-primes"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","math","enumeration","number-theory","primality-test","sieve-theory","prime-number-sieve"]
ac_rate: 36.75074934928639
likes: 1262
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/count-primes/"
leetcode_com_url: "https://leetcode.com/problems/count-primes/"
---

# 204. 计数质数 / Count Primes

## 中文题目

给定整数 `n` ，返回 *所有小于非负整数 `n` 的质数的数量* 。

**示例 1：**

```
输入：n = 10
输出：4
解释：小于 10 的质数一共有 4 个, 它们是 2, 3, 5, 7 。
```

**示例 2：**

```
输入：n = 0
输出：0
```

**示例 3：**

```
输入：n = 1
输出：0
```

**提示：**

- `0 <= n <= 5 * 106`

## English Statement

Given an integer `n`, return *the number of prime numbers that are strictly less than* `n`.

**Example 1:**

```
Input: n = 10
Output: 4
Explanation: There are 4 prime numbers less than 10, they are 2, 3, 5, 7.
```

**Example 2:**

```
Input: n = 0
Output: 0
```

**Example 3:**

```
Input: n = 1
Output: 0
```

**Constraints:**

- `0 <= n <= 5 * 106`

## Hints

- Checking all the integers in the range \[1, n - 1\] is not efficient. Think about a better approach.
- Since most of the numbers are not primes, we need a fast approach to exclude the non-prime integers.
- Use Sieve of Eratosthenes.

## Similar Questions

- [丑数](https://leetcode.cn/problems/ugly-number/) (Easy)
- [丑数 II](https://leetcode.cn/problems/ugly-number-ii/) (Medium)
- [完全平方数](https://leetcode.cn/problems/perfect-squares/) (Medium)
- [公因子的数目](https://leetcode.cn/problems/number-of-common-factors/) (Easy)
- [和等于目标值的质数对](https://leetcode.cn/problems/prime-pairs-with-target-sum/) (Medium)
- [统计不是特殊数字的数字数量](https://leetcode.cn/problems/find-the-count-of-numbers-which-are-not-special/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def countPrimes(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countPrimes(int n) {
        
    }
};
```
