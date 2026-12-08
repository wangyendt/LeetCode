---
id: "263"
slug: "ugly-number"
difficulty: "Easy"
category: "Algorithms"
tags: ["math"]
ac_rate: 50.24072839130217
likes: 538
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/ugly-number/"
leetcode_com_url: "https://leetcode.com/problems/ugly-number/"
---

# 263. 丑数 / Ugly Number

## 中文题目

**丑数** 就是只包含质因数 `2`、`3` 和 `5` 的 *正* 整数。

给你一个整数 `n` ，请你判断 `n` 是否为 **丑数** 。如果是，返回 `true` ；否则，返回 `false` 。

**示例 1：**

```
输入：n = 6
输出：true
解释：6 = 2 × 3
```

**示例 2：**

```
输入：n = 1
输出：true
解释：1 没有质因数。
```

**示例 3：**

```
输入：n = 14
输出：false
解释：14 不是丑数，因为它包含了另外一个质因数 7 。
```

**提示：**

- `-231 <= n <= 231 - 1`

## English Statement

An **ugly number** is a *positive* integer which does not have a prime factor other than 2, 3, and 5.

Given an integer `n`, return `true` *if* `n` *is an **ugly number***.

**Example 1:**

```
Input: n = 6
Output: true
Explanation: 6 = 2 × 3
```

**Example 2:**

```
Input: n = 1
Output: true
Explanation: 1 has no prime factors.
```

**Example 3:**

```
Input: n = 14
Output: false
Explanation: 14 is not ugly since it includes the prime factor 7.
```

**Constraints:**

- `-231 <= n <= 231 - 1`

## Hints

_No hints available._

## Similar Questions

- [快乐数](https://leetcode.cn/problems/happy-number/) (Easy)
- [计数质数](https://leetcode.cn/problems/count-primes/) (Medium)
- [丑数 II](https://leetcode.cn/problems/ugly-number-ii/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def isUgly(self, n: int) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool isUgly(int n) {
        
    }
};
```
