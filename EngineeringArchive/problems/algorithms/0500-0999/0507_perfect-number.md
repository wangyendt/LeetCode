---
id: "507"
slug: "perfect-number"
difficulty: "Easy"
category: "Algorithms"
tags: ["math"]
ac_rate: 49.488583777801104
likes: 218
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/perfect-number/"
leetcode_com_url: "https://leetcode.com/problems/perfect-number/"
---

# 507. 完美数 / Perfect Number

## 中文题目

对于一个 **正整数**，如果它和除了它自身以外的所有 **正因子** 之和相等，我们称它为 **「完美数」**。

给定一个 **整数** `n`， 如果是完美数，返回 `true`；否则返回 `false`。

**示例 1：**

```
输入：num = 28
输出：true
解释：28 = 1 + 2 + 4 + 7 + 14
1, 2, 4, 7, 和 14 是 28 的所有正因子。
```

**示例 2：**

```
输入：num = 7
输出：false
```

**提示：**

- `1 <= num <= 108`

## English Statement

A [**perfect number**](https://en.wikipedia.org/wiki/Perfect_number) is a **positive integer** that is equal to the sum of its **positive divisors**, excluding the number itself. A **divisor** of an integer `x` is an integer that can divide `x` evenly.

Given an integer `n`, return `true` *if* `n` *is a perfect number, otherwise return* `false`.

**Example 1:**

```
Input: num = 28
Output: true
Explanation: 28 = 1 + 2 + 4 + 7 + 14
1, 2, 4, 7, and 14 are all divisors of 28.
```

**Example 2:**

```
Input: num = 7
Output: false
```

**Constraints:**

- `1 <= num <= 108`

## Hints

_No hints available._

## Similar Questions

- [自除数](https://leetcode.cn/problems/self-dividing-numbers/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def checkPerfectNumber(self, num: int) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool checkPerfectNumber(int num) {
        
    }
};
```
