---
id: "1201"
slug: "ugly-number-iii"
difficulty: "Medium"
category: "Algorithms"
tags: ["math","binary-search","combinatorics","greatest-common-divisor","number-theory","inclusion-exclusion-principle","euclidean-algorithm","least-common-multiple"]
ac_rate: 34.1279977295303
likes: 191
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/ugly-number-iii/"
leetcode_com_url: "https://leetcode.com/problems/ugly-number-iii/"
---

# 1201. 丑数 III / Ugly Number III

## 中文题目

丑数是可以被 `a` **或** `b` **或** `c` 整除的 **正整数** 。

给你四个整数：`n` 、`a` 、`b` 、`c` ，请你设计一个算法来找出第 `n` 个丑数。

**示例 1：**

```
输入：n = 3, a = 2, b = 3, c = 5
输出：4
解释：丑数序列为 2, 3, 4, 5, 6, 8, 9, 10... 其中第 3 个是 4。
```

**示例 2：**

```
输入：n = 4, a = 2, b = 3, c = 4
输出：6
解释：丑数序列为 2, 3, 4, 6, 8, 9, 10, 12... 其中第 4 个是 6。
```

**示例 3：**

```
输入：n = 5, a = 2, b = 11, c = 13
输出：10
解释：丑数序列为 2, 4, 6, 8, 10, 11, 12, 13... 其中第 5 个是 10。
```

**提示：**

- `1 <= n, a, b, c <= 109`
- `1 <= a * b * c <= 1018`
- 本题结果在 `[1, 2 * 109]` 的范围内

## English Statement

An **ugly number** is a positive integer that is divisible by `a`, `b`, or `c`.

Given four integers `n`, `a`, `b`, and `c`, return the `nth` **ugly number**.

**Example 1:**

```
Input: n = 3, a = 2, b = 3, c = 5
Output: 4
Explanation: The ugly numbers are 2, 3, 4, 5, 6, 8, 9, 10... The 3rd is 4.
```

**Example 2:**

```
Input: n = 4, a = 2, b = 3, c = 4
Output: 6
Explanation: The ugly numbers are 2, 3, 4, 6, 8, 9, 10, 12... The 4th is 6.
```

**Example 3:**

```
Input: n = 5, a = 2, b = 11, c = 13
Output: 10
Explanation: The ugly numbers are 2, 4, 6, 8, 10, 11, 12, 13... The 5th is 10.
```

**Constraints:**

- `1 <= n, a, b, c <= 109`
- `1 <= a * b * c <= 1018`
- It is guaranteed that the result will be in range `[1, 2 * 109]`.

## Hints

- Write a function f(k) to determine how many ugly numbers smaller than k. As f(k) is non-decreasing, try binary search.
- Find all ugly numbers in \[1, LCM(a, b, c)\] (LCM is Least Common Multiple). Use inclusion-exclusion principle to expand the result.

## Similar Questions

- [丑数 II](https://leetcode.cn/problems/ugly-number-ii/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int nthUglyNumber(int n, int a, int b, int c) {
        
    }
};
```
