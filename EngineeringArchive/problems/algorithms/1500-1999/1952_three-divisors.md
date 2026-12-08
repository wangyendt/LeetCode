---
id: "1952"
slug: "three-divisors"
difficulty: "Easy"
category: "Algorithms"
tags: ["math","enumeration","number-theory","sieve-theory","prime-factorization"]
ac_rate: 56.75148546287477
likes: 38
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/three-divisors/"
leetcode_com_url: "https://leetcode.com/problems/three-divisors/"
---

# 1952. 三除数 / Three Divisors

## 中文题目

给你一个整数 `n` 。如果 `n` **恰好有三个正除数** ，返回 `true` ；否则，返回 `false` 。

如果存在整数 `k` ，满足 `n = k * m` ，那么整数 `m` 就是 `n` 的一个 **除数** 。

**示例 1：**

```
输入：n = 2
输出：false
解释：2 只有两个除数：1 和 2 。
```

**示例 2：**

```
输入：n = 4
输出：true
解释：4 有三个除数：1、2 和 4 。
```

**提示：**

- `1 <= n <= 104`

## English Statement

Given an integer `n`, return `true` *if* `n` *has **exactly three positive divisors**. Otherwise, return* `false`.

An integer `m` is a **divisor** of `n` if there exists an integer `k` such that `n = k * m`.

**Example 1:**

```
Input: n = 2
Output: false
Explantion: 2 has only two divisors: 1 and 2.
```

**Example 2:**

```
Input: n = 4
Output: true
Explantion: 4 has three divisors: 1, 2, and 4.
```

**Constraints:**

- `1 <= n <= 104`

## Hints

- You can count the number of divisors and just check that they are 3
- Beware of the case of n equal 1 as some solutions might fail in it

## Similar Questions

- [找出数组的最大公约数](https://leetcode.cn/problems/find-greatest-common-divisor-of-array/) (Easy)
- [最小偶倍数](https://leetcode.cn/problems/smallest-even-multiple/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def isThree(self, n: int) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool isThree(int n) {
        
    }
};
```
