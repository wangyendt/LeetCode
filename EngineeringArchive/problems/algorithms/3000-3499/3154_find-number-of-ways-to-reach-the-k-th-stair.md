---
id: "3154"
slug: "find-number-of-ways-to-reach-the-k-th-stair"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","memoization","math","dynamic-programming","combinatorics"]
ac_rate: 51.174671352336325
likes: 46
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-number-of-ways-to-reach-the-k-th-stair/"
leetcode_com_url: "https://leetcode.com/problems/find-number-of-ways-to-reach-the-k-th-stair/"
---

# 3154. 到达第 K 级台阶的方案数 / Find Number of Ways to Reach the K-th Stair

## 中文题目

给你有一个 **非负** 整数 `k` 。有一个无限长度的台阶，**最低** 一层编号为 0 。

Alice 有一个整数 `jump` ，一开始值为 0 。Alice 从台阶 1 开始，可以使用 **任意** 次操作，目标是到达第 `k` 级台阶。假设 Alice 位于台阶 `i` ，一次 **操作** 中，Alice 可以：

- 向下走一级到 `i - 1` ，但该操作 **不能** 连续使用，如果在台阶第 0 级也不能使用。
- 向上走到台阶 `i + 2jump` 处，然后 `jump` 变为 `jump + 1` 。

请你返回 Alice 到达台阶 `k` 处的总方案数。

**注意**，Alice 可能到达台阶 `k` 处后，通过一些操作重新回到台阶 `k` 处，这视为不同的方案。

**示例 1：**

**输入：**k = 0

**输出：**2

**解释：**

2 种到达台阶 0 的方案为：

- Alice 从台阶 1 开始。

  - 执行第一种操作，从台阶 1 向下走到台阶 0 。
- Alice 从台阶 1 开始。

  - 执行第一种操作，从台阶 1 向下走到台阶 0 。
  - 执行第二种操作，向上走 2<sup>0</sup> 级台阶到台阶 1 。
  - 执行第一种操作，从台阶 1 向下走到台阶 0 。

**示例 2：**

**输入：**k = 1

**输出：**4

**解释：**

4 种到达台阶 1 的方案为：

- Alice 从台阶 1 开始，已经到达台阶 1 。
- Alice 从台阶 1 开始。

  - 执行第一种操作，从台阶 1 向下走到台阶 0 。
  - 执行第二种操作，向上走 2<sup>0</sup> 级台阶到台阶 1 。
- Alice 从台阶 1 开始。

  - 执行第二种操作，向上走 2<sup>0</sup> 级台阶到台阶 2 。
  - 执行第一种操作，向下走 1 级台阶到台阶 1 。
- Alice 从台阶 1 开始。

  - 执行第一种操作，从台阶 1 向下走到台阶 0 。
  - 执行第二种操作，向上走 2<sup>0</sup> 级台阶到台阶 1 。
  - 执行第一种操作，向下走 1 级台阶到台阶 0 。
  - 执行第二种操作，向上走 2<sup>1</sup> 级台阶到台阶 2 。
  - 执行第一种操作，向下走 1 级台阶到台阶 1 。

**提示：**

- `0 <= k <= 109`

## English Statement

You are given a **non-negative** integer `k`. There exists a staircase with an infinite number of stairs, with the **lowest** stair numbered 0.

Alice has an integer `jump`, with an initial value of 0. She starts on stair 1 and wants to reach stair `k` using **any** number of **operations**. If she is on stair `i`, in one **operation** she can:

- Go down to stair `i - 1`. This operation **cannot** be used consecutively or on stair 0.
- Go up to stair `i + 2jump`. And then, `jump` becomes `jump + 1`.

Return the *total* number of ways Alice can reach stair `k`.

**Note** that it is possible that Alice reaches the stair `k`, and performs some operations to reach the stair `k` again.

**Example 1:**

**Input:** k = 0

**Output:** 2

**Explanation:**

The 2 possible ways of reaching stair 0 are:

- Alice starts at stair 1.

  - Using an operation of the first type, she goes down 1 stair to reach stair 0.
- Alice starts at stair 1.

  - Using an operation of the first type, she goes down 1 stair to reach stair 0.
  - Using an operation of the second type, she goes up 2<sup>0</sup> stairs to reach stair 1.
  - Using an operation of the first type, she goes down 1 stair to reach stair 0.

**Example 2:**

**Input:** k = 1

**Output:** 4

**Explanation:**

The 4 possible ways of reaching stair 1 are:

- Alice starts at stair 1. Alice is at stair 1.
- Alice starts at stair 1.

  - Using an operation of the first type, she goes down 1 stair to reach stair 0.
  - Using an operation of the second type, she goes up 2<sup>0</sup> stairs to reach stair 1.
- Alice starts at stair 1.

  - Using an operation of the second type, she goes up 2<sup>0</sup> stairs to reach stair 2.
  - Using an operation of the first type, she goes down 1 stair to reach stair 1.
- Alice starts at stair 1.

  - Using an operation of the first type, she goes down 1 stair to reach stair 0.
  - Using an operation of the second type, she goes up 2<sup>0</sup> stairs to reach stair 1.
  - Using an operation of the first type, she goes down 1 stair to reach stair 0.
  - Using an operation of the second type, she goes up 2<sup>1</sup> stairs to reach stair 2.
  - Using an operation of the first type, she goes down 1 stair to reach stair 1.

**Constraints:**

- `0 <= k <= 109`

## Hints

- On using `x` operations of the second type and `y` operations of the first type, the stair `2x - y` is reached.
- Since first operations cannot be consecutive, there are exactly `x + 1` positions (before and after each power of 2) to perform the second operation.
- Using combinatorics, we have <sup>x + 1</sup>C<sub>y</sub> number of ways to select the positions of second operations.

## Similar Questions

- [爬楼梯](https://leetcode.cn/problems/climbing-stairs/) (Easy)
- [使用最小花费爬楼梯](https://leetcode.cn/problems/min-cost-climbing-stairs/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def waysToReachStair(self, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int waysToReachStair(int k) {
        
    }
};
```
