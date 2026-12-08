---
id: "3377"
slug: "digit-operations-to-make-two-integers-equal"
difficulty: "Medium"
category: "Algorithms"
tags: ["graph","math","number-theory","shortest-path","heap-priority-queue"]
ac_rate: 40.04564606741573
likes: 12
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/digit-operations-to-make-two-integers-equal/"
leetcode_com_url: "https://leetcode.com/problems/digit-operations-to-make-two-integers-equal/"
---

# 3377. 使两个整数相等的数位操作 / Digit Operations to Make Two Integers Equal

## 中文题目

给你两个整数 `n` 和 `m` ，两个整数有 **相同的** 数位数目。

你可以执行以下操作 **任意** 次：

- 从 `n` 中选择 **任意一个** 不是 9 的数位，并将它 **增加** 1 。
- 从 `n` 中选择 **任意一个** 不是 0 的数位，并将它 **减少** 1 。

任意时刻，整数 `n` 都不能是一个 质数 ，意味着一开始以及每次操作以后 `n` 都不能是质数。

进行一系列操作的代价为 `n` 在变化过程中 **所有** 值之和。

请你返回将 `n` 变为 `m` 需要的 **最小** 代价，如果无法将 `n` 变为 `m` ，请你返回 -1 。

**示例 1：**

**输入：**n = 10, m = 12

**输出：**85

**解释：**

我们执行以下操作：

- 增加第一个数位，得到 `n = 20` 。
- 增加第二个数位，得到 `n = 21` 。
- 增加第二个数位，得到 `n = 22` 。
- 减少第一个数位，得到 `n = 12` 。

**示例 2：**

**输入：**n = 4, m = 8

**输出：**-1

**解释：**

无法将 `n` 变为 `m` 。

**示例 3：**

**输入：**n = 6, m = 2

**输出：**-1

**解释：**

由于 2 已经是质数，我们无法将 `n` 变为 `m` 。

**提示：**

- `1 <= n, m < 104`
- `n` 和 `m` 包含的数位数目相同。

## English Statement

You are given two integers `n` and `m` that consist of the **same** number of digits.

You can perform the following operations **any** number of times:

- Choose **any** digit from `n` that is not 9 and **increase** it by 1.
- Choose **any** digit from `n` that is not 0 and **decrease** it by 1.

The integer `n` must not be a prime number at any point, including its original value and after each operation.

The cost of a transformation is the sum of **all** values that `n` takes throughout the operations performed.

Return the **minimum** cost to transform `n` into `m`. If it is impossible, return -1.

**Example 1:**

**Input:** n = 10, m = 12

**Output:** 85

**Explanation:**

We perform the following operations:

- Increase the first digit, now `n = 20`.
- Increase the second digit, now `n = 21`.
- Increase the second digit, now `n = 22`.
- Decrease the first digit, now `n = 12`.

**Example 2:**

**Input:** n = 4, m = 8

**Output:** -1

**Explanation:**

It is impossible to make `n` equal to `m`.

**Example 3:**

**Input:** n = 6, m = 2

**Output:** -1

**Explanation:**

Since 2 is already a prime, we can't make `n` equal to `m`.

**Constraints:**

- `1 <= n, m < 104`
- `n` and `m` consist of the same number of digits.

## Hints

- Consider a directed, weighted graph where an edge exists from a node `x` to a node `y` if and only if `x` can be transformed into `y` through a single operation.
- Apply a shortest path algorithm on this graph to find the shortest path from `n` to `m`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minOperations(self, n: int, m: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minOperations(int n, int m) {
        
    }
};
```
