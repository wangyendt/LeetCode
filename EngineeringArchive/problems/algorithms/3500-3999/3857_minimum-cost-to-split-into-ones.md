---
id: "3857"
slug: "minimum-cost-to-split-into-ones"
difficulty: "Medium"
category: "Algorithms"
tags: ["math","dynamic-programming"]
ac_rate: 79.85971943887776
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-cost-to-split-into-ones/"
leetcode_com_url: "https://leetcode.com/problems/minimum-cost-to-split-into-ones/"
---

# 3857. 拆分到 1 的最小总代价 / Minimum Cost to Split into Ones

## 中文题目

给你一个整数 `n`。

在一次操作中，你可以将整数 `x` 拆分为两个正整数 `a` 和 `b`，使得 `a + b = x`。

此操作的代价是 `a * b`。

返回将整数 `n` 拆分为 `n` 个 1 所需的**最小总代价**。

**示例 1：**

**输入：** n = 3

**输出：** 3

**解释：**

一种最优的操作方案为：

| `x` | `a` | `b` | `a + b` | `a * b` | 代价 |
| --- | --- | --- | --- | --- | --- |
| 3 | 1 | 2 | 3 | 2 | 2 |
| 2 | 1 | 1 | 2 | 1 | 1 |

因此，最小总代价为 `2 + 1 = 3`。

**示例 2：**

**输入：** n = 4

**输出：** 6

**解释：**

一种最优的操作方案为：

| `x` | `a` | `b` | `a + b` | `a * b` | 代价 |
| --- | --- | --- | --- | --- | --- |
| 4 | 2 | 2 | 4 | 4 | 4 |
| 2 | 1 | 1 | 2 | 1 | 1 |
| 2 | 1 | 1 | 2 | 1 | 1 |

因此，最小总代价为 `4 + 1 + 1 = 6`。

**提示：**

- `1 <= n <= 500`

## English Statement

You are given an integer `n`.

In one operation, you may split an integer `x` into two positive integers `a` and `b` such that `a + b = x`.

The cost of this operation is `a * b`.

Return an integer denoting the **minimum** total cost required to split the integer `n` into `n` ones.

**Example 1:**

**Input:** n = 3

**Output:** 3

**Explanation:**

One optimal set of operations is:

| `x` | `a` | `b` | `a + b` | `a * b` | Cost |
| --- | --- | --- | --- | --- | --- |
| 3 | 1 | 2 | 3 | 2 | 2 |
| 2 | 1 | 1 | 2 | 1 | 1 |

Thus, the minimum total cost is `2 + 1 = 3`.

**Example 2:**

**Input:** n = 4

**Output:** 6

**Explanation:**

One optimal set of operations is:

| `x` | `a` | `b` | `a + b` | `a * b` | Cost |
| --- | --- | --- | --- | --- | --- |
| 4 | 2 | 2 | 4 | 4 | 4 |
| 2 | 1 | 1 | 2 | 1 | 1 |
| 2 | 1 | 1 | 2 | 1 | 1 |

Thus, the minimum total cost is `4 + 1 + 1 = 6`.

**Constraints:**

- `1 <= n <= 500`

## Hints

- Use dynamic programming or math.
- It is always optimal to split the current integer `x` into `1` and `x - 1`.

## Similar Questions

- [拆分到 1 的最小总代价 II](https://leetcode.cn/problems/minimum-cost-to-split-into-ones-ii/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minCost(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minCost(int n) {
        
    }
};
```
