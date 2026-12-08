---
id: "3648"
slug: "minimum-sensors-to-cover-grid"
difficulty: "Medium"
category: "Algorithms"
tags: ["math"]
ac_rate: 70.13517761710155
likes: 9
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-sensors-to-cover-grid/"
leetcode_com_url: "https://leetcode.com/problems/minimum-sensors-to-cover-grid/"
---

# 3648. 覆盖网格的最少传感器数目 / Minimum Sensors to Cover Grid

## 中文题目

给你一个 `n × m` 的网格和一个整数 `k`。

一个放置在单元格 `(r, c)` 的传感器可以覆盖所有与 `(r, c)` 的 **切比雪夫距离****不超过** `k` 的单元格。

两个单元格 `(r1, c1)` 和 `(r2, c2)` 之间的 **切比雪夫距离** 为 `max(|r1 − r2|,|c1 − c2|)`。

你的任务是返回覆盖整个网格所需传感器的 **最少** 数量。

**示例 1:**

**输入:** n = 5, m = 5, k = 1

**输出:** 4

**解释:**

在位置 `(0, 3)`、`(1, 0)`、`(3, 3)` 和 `(4, 1)` 放置传感器可以确保网格中的每个单元格都被覆盖。因此，答案是 4。

**示例 2:**

**输入:** n = 2, m = 2, k = 2

**输出:** 1

**解释:**

当 `k = 2` 时，无论传感器放在哪个位置，单个传感器都可以覆盖整个 `2 * 2` 的网格。因此，答案是 1。

**提示:**

- `1 <= n <= 103`
- `1 <= m <= 103`
- `0 <= k <= 103`

## English Statement

You are given `n × m` grid and an integer `k`.

A sensor placed on cell `(r, c)` covers all cells whose **Chebyshev distance** from `(r, c)` is **at most** `k`.

The **Chebyshev distance** between two cells `(r1, c1)` and `(r2, c2)` is `max(|r1 − r2|,|c1 − c2|)`.

Your task is to return the **minimum** number of sensors required to cover every cell of the grid.

**Example 1:**

**Input:** n = 5, m = 5, k = 1

**Output:** 4

**Explanation:**

Placing sensors at positions `(0, 3)`, `(1, 0)`, `(3, 3)`, and `(4, 1)` ensures every cell in the grid is covered. Thus, the answer is 4.

**Example 2:**

**Input:** n = 2, m = 2, k = 2

**Output:** 1

**Explanation:**

With `k = 2`, a single sensor can cover the entire `2 * 2` grid regardless of its position. Thus, the answer is 1.

**Constraints:**

- `1 <= n <= 103`
- `1 <= m <= 103`
- `0 <= k <= 103`

## Hints

- Let `s = 2*k + 1`, the side length each sensor covers.
- The minimum number is `ceil(n / s) * ceil(m / s)`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minSensors(self, n: int, m: int, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minSensors(int n, int m, int k) {
        
    }
};
```
