---
id: "2787"
slug: "ways-to-express-an-integer-as-sum-of-powers"
difficulty: "Medium"
category: "Algorithms"
tags: ["dynamic-programming"]
ac_rate: 54.41646779980194
likes: 83
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/ways-to-express-an-integer-as-sum-of-powers/"
leetcode_com_url: "https://leetcode.com/problems/ways-to-express-an-integer-as-sum-of-powers/"
---

# 2787. 将一个数字表示成幂的和的方案数 / Ways to Express an Integer as Sum of Powers

## 中文题目

给你两个 **正** 整数 `n` 和 `x` 。

请你返回将 `n` 表示成一些 **互不相同** 正整数的 `x` 次幂之和的方案数。换句话说，你需要返回互不相同整数 `[n1, n2, ..., nk]` 的集合数目，满足 `n = n1x + n2x + ... + nkx` 。

由于答案可能非常大，请你将它对 `109 + 7` 取余后返回。

比方说，`n = 160` 且 `x = 3` ，一个表示 `n` 的方法是 `n = 23 + 33 + 53`<sup> </sup>。

**示例 1：**

```
输入：n = 10, x = 2
输出：1
解释：我们可以将 n 表示为：n = 32 + 12 = 10 。
这是唯一将 10 表达成不同整数 2 次方之和的方案。
```

**示例 2：**

```
输入：n = 4, x = 1
输出：2
解释：我们可以将 n 按以下方案表示：
- n = 41 = 4 。
- n = 31 + 11 = 4 。
```

**提示：**

- `1 <= n <= 300`
- `1 <= x <= 5`

## English Statement

Given two **positive** integers `n` and `x`.

Return *the number of ways* `n` *can be expressed as the sum of the* `xth` *power of **unique** positive integers, in other words, the number of sets of unique integers* `[n1, n2, ..., nk]` *where* `n = n1x + n2x + ... + nkx`*.*

Since the result can be very large, return it modulo `109 + 7`.

For example, if `n = 160` and `x = 3`, one way to express `n` is `n = 23 + 33 + 53`.

**Example 1:**

```
Input: n = 10, x = 2
Output: 1
Explanation: We can express n as the following: n = 32 + 12 = 10.
It can be shown that it is the only way to express 10 as the sum of the 2nd power of unique integers.
```

**Example 2:**

```
Input: n = 4, x = 1
Output: 2
Explanation: We can express n in the following ways:
- n = 41 = 4.
- n = 31 + 11 = 4.
```

**Constraints:**

- `1 <= n <= 300`
- `1 <= x <= 5`

## Hints

- You can use dynamic programming, where dp\[k\]\[j\] represents the number of ways to express k as the sum of the x-th power of unique positive integers such that the biggest possible number we use is j.
- To calculate dp\[k\]\[j\], you can iterate over the numbers smaller than j and try to use each one as a power of x to make our sum k.

## Similar Questions

- [完全平方数](https://leetcode.cn/problems/perfect-squares/) (Medium)
- [组合总和 Ⅳ](https://leetcode.cn/problems/combination-sum-iv/) (Medium)
- [目标和](https://leetcode.cn/problems/target-sum/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def numberOfWays(self, n: int, x: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numberOfWays(int n, int x) {
        
    }
};
```
