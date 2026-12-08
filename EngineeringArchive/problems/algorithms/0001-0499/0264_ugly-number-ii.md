---
id: "264"
slug: "ugly-number-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["hash-table","math","dynamic-programming","heap-priority-queue"]
ac_rate: 58.17404287478572
likes: 1318
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/ugly-number-ii/"
leetcode_com_url: "https://leetcode.com/problems/ugly-number-ii/"
---

# 264. 丑数 II / Ugly Number II

## 中文题目

给你一个整数 `n` ，请你找出并返回第 `n` 个 **丑数** 。

**丑数** 就是质因子只包含 `2`、`3` 和 `5` 的正整数。

**示例 1：**

```
输入：n = 10
输出：12
解释：[1, 2, 3, 4, 5, 6, 8, 9, 10, 12] 是由前 10 个丑数组成的序列。
```

**示例 2：**

```
输入：n = 1
输出：1
解释：1 通常被视为丑数。
```

**提示：**

- `1 <= n <= 1690`

## English Statement

An **ugly number** is a positive integer whose prime factors are limited to `2`, `3`, and `5`.

Given an integer `n`, return *the* `nth` ***ugly number***.

**Example 1:**

```
Input: n = 10
Output: 12
Explanation: [1, 2, 3, 4, 5, 6, 8, 9, 10, 12] is the sequence of the first 10 ugly numbers.
```

**Example 2:**

```
Input: n = 1
Output: 1
Explanation: 1 has no prime factors, therefore all of its prime factors are limited to 2, 3, and 5.
```

**Constraints:**

- `1 <= n <= 1690`

## Hints

- The naive approach is to call `isUgly` for every number until you reach the n<sup>th</sup> one. Most numbers are *not* ugly. Try to focus your effort on generating only the ugly ones.
- An ugly number must be multiplied by either 2, 3, or 5 from a smaller ugly number.
- The key is how to maintain the order of the ugly numbers. Try a similar approach of merging from three sorted lists: L<sub>1</sub>, L<sub>2</sub>, and L<sub>3</sub>.
- Assume you have U<sub>k</sub>, the k<sup>th</sup> ugly number. Then U<sub>k+1</sub> must be Min(L<sub>1</sub> \* 2, L<sub>2</sub> \* 3, L<sub>3</sub> \* 5).

## Similar Questions

- [合并 K 个升序链表](https://leetcode.cn/problems/merge-k-sorted-lists/) (Hard)
- [计数质数](https://leetcode.cn/problems/count-primes/) (Medium)
- [丑数](https://leetcode.cn/problems/ugly-number/) (Easy)
- [完全平方数](https://leetcode.cn/problems/perfect-squares/) (Medium)
- [超级丑数](https://leetcode.cn/problems/super-ugly-number/) (Medium)
- [丑数 III](https://leetcode.cn/problems/ugly-number-iii/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def nthUglyNumber(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int nthUglyNumber(int n) {
        
    }
};
```
