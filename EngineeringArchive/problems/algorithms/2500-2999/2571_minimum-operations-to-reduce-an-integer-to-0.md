---
id: "2571"
slug: "minimum-operations-to-reduce-an-integer-to-0"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","bit-manipulation","dynamic-programming"]
ac_rate: 59.518716577540104
likes: 62
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-operations-to-reduce-an-integer-to-0/"
leetcode_com_url: "https://leetcode.com/problems/minimum-operations-to-reduce-an-integer-to-0/"
---

# 2571. 将整数减少到零需要的最少操作数 / Minimum Operations to Reduce an Integer to 0

## 中文题目

给你一个正整数 `n` ，你可以执行下述操作 **任意** 次：

- `n` 加上或减去 `2` 的某个 **幂**

返回使 `n` 等于 `0` 需要执行的 **最少** 操作数。

如果 `x == 2i` 且其中 `i >= 0` ，则数字 `x` 是 `2` 的幂。

**示例 1：**

```
输入：n = 39
输出：3
解释：我们可以执行下述操作：
- n 加上 20 = 1 ，得到 n = 40 。
- n 减去 23 = 8 ，得到 n = 32 。
- n 减去 25 = 32 ，得到 n = 0 。
可以证明使 n 等于 0 需要执行的最少操作数是 3 。
```

**示例 2：**

```
输入：n = 54
输出：3
解释：我们可以执行下述操作：
- n 加上 21 = 2 ，得到 n = 56 。
- n 加上 23 = 8 ，得到 n = 64 。
- n 减去 26 = 64 ，得到 n = 0 。
使 n 等于 0 需要执行的最少操作数是 3 。 
```

**提示：**

- `1 <= n <= 105`

## English Statement

You are given a positive integer `n`, you can do the following operation **any** number of times:

- Add or subtract a **power** of `2` from `n`.

Return *the **minimum** number of operations to make* `n` *equal to* `0`.

A number `x` is power of `2` if `x == 2i` where `i >= 0`*.*

**Example 1:**

```
Input: n = 39
Output: 3
Explanation: We can do the following operations:
- Add 20 = 1 to n, so now n = 40.
- Subtract 23 = 8 from n, so now n = 32.
- Subtract 25 = 32 from n, so now n = 0.
It can be shown that 3 is the minimum number of operations we need to make n equal to 0.
```

**Example 2:**

```
Input: n = 54
Output: 3
Explanation: We can do the following operations:
- Add 21 = 2 to n, so now n = 56.
- Add 23 = 8 to n, so now n = 64.
- Subtract 26 = 64 from n, so now n = 0.
So the minimum number of operations is 3.
```

**Constraints:**

- `1 <= n <= 105`

## Hints

- Can we set/unset the bits in binary representation?
- If there are multiple adjacent ones, how can we optimally add and subtract in 2 operations such that all ones get unset?
- Bonus: Try to solve the problem with higher constraints: n ≤ 10^18.

## Similar Questions

- [加一](https://leetcode.cn/problems/plus-one/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def minOperations(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minOperations(int n) {
        
    }
};
```
