---
id: "367"
slug: "valid-perfect-square"
difficulty: "Easy"
category: "Algorithms"
tags: ["math","binary-search"]
ac_rate: 45.51428118593733
likes: 638
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/valid-perfect-square/"
leetcode_com_url: "https://leetcode.com/problems/valid-perfect-square/"
---

# 367. 有效的完全平方数 / Valid Perfect Square

## 中文题目

给你一个正整数 `num` 。如果 `num` 是一个完全平方数，则返回 `true` ，否则返回 `false` 。

**完全平方数** 是一个可以写成某个整数的平方的整数。换句话说，它可以写成某个整数和自身的乘积。

不能使用任何内置的库函数，如 `sqrt` 。

**示例 1：**

```
输入：num = 16
输出：true
解释：返回 true ，因为 4 * 4 = 16 且 4 是一个整数。
```

**示例 2：**

```
输入：num = 14
输出：false
解释：返回 false ，因为 3.742 * 3.742 = 14 但 3.742 不是一个整数。
```

**提示：**

- `1 <= num <= 231 - 1`

## English Statement

Given a positive integer num, return `true` *if* `num` *is a perfect square or* `false` *otherwise*.

A **perfect square** is an integer that is the square of an integer. In other words, it is the product of some integer with itself.

You must not use any built-in library function, such as `sqrt`.

**Example 1:**

```
Input: num = 16
Output: true
Explanation: We return true because 4 * 4 = 16 and 4 is an integer.
```

**Example 2:**

```
Input: num = 14
Output: false
Explanation: We return false because 3.742 * 3.742 = 14 and 3.742 is not an integer.
```

**Constraints:**

- `1 <= num <= 231 - 1`

## Hints

_No hints available._

## Similar Questions

- [x 的平方根 ](https://leetcode.cn/problems/sqrtx/) (Easy)
- [平方数之和](https://leetcode.cn/problems/sum-of-square-numbers/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool isPerfectSquare(int num) {
        
    }
};
```
