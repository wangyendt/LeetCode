---
id: "3651"
slug: "minimum-cost-path-with-teleportations"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","dynamic-programming","matrix"]
ac_rate: 53.3600932280202
likes: 29
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-cost-path-with-teleportations/"
leetcode_com_url: "https://leetcode.com/problems/minimum-cost-path-with-teleportations/"
---

# 3651. 带传送的最小路径成本 / Minimum Cost Path with Teleportations

## 中文题目

给你一个 `m x n` 的二维整数数组 `grid` 和一个整数 `k`。你从左上角的单元格 `(0, 0)` 出发，目标是到达右下角的单元格 `(m - 1, n - 1)`。

有两种移动方式可用：

- **普通移动**：你可以从当前单元格 `(i, j)` 向右或向下移动，即移动到 `(i, j + 1)`（右）或 `(i + 1, j)`（下）。成本为目标单元格的值。
- **传送**：你可以从任意单元格 `(i, j)` 传送到任意满足 `grid[x][y] <= grid[i][j]` 的单元格 `(x, y)`；此移动的成本为 0。你最多可以传送 `k` 次。

返回从 `(0, 0)` 到达单元格 `(m - 1, n - 1)` 的 **最小** 总成本。

**示例 1:**

**输入:** grid = \[\[1,3,3\],\[2,5,4\],\[4,3,5\]\], k = 2

**输出:** 7

**解释:**

我们最初在 (0, 0)，成本为 0。

| 当前位置 | 移动 | 新位置 | 总成本 |
| --- | --- | --- | --- |
| `(0, 0)` | 向下移动 | `(1, 0)` | `0 + 2 = 2` |
| `(1, 0)` | 向右移动 | `(1, 1)` | `2 + 5 = 7` |
| `(1, 1)` | 传送到 `(2, 2)` | `(2, 2)` | `7 + 0 = 7` |

到达右下角单元格的最小成本是 7。

**示例 2:**

**输入:** grid = \[\[1,2\],\[2,3\],\[3,4\]\], k = 1

**输出:** 9

**解释:**

我们最初在 (0, 0)，成本为 0。

| 当前位置 | 移动 | 新位置 | 总成本 |
| --- | --- | --- | --- |
| `(0, 0)` | 向下移动 | `(1, 0)` | `0 + 2 = 2` |
| `(1, 0)` | 向右移动 | `(1, 1)` | `2 + 3 = 5` |
| `(1, 1)` | 向下移动 | `(2, 1)` | `5 + 4 = 9` |

到达右下角单元格的最小成本是 9。

**提示:**

- `2 <= m, n <= 80`
- `m == grid.length`
- `n == grid[i].length`
- `0 <= grid[i][j] <= 104`
- `0 <= k <= 10`

## English Statement

You are given a `m x n` 2D integer array `grid` and an integer `k`. You start at the top-left cell `(0, 0)` and your goal is to reach the bottom‐right cell `(m - 1, n - 1)`.

There are two types of moves available:

- **Normal move**: You can move right or down from your current cell `(i, j)`, i.e. you can move to `(i, j + 1)` (right) or `(i + 1, j)` (down). The cost is the value of the destination cell.
- **Teleportation**: You can teleport from any cell `(i, j)`, to any cell `(x, y)` such that `grid[x][y] <= grid[i][j]`; the cost of this move is 0. You may teleport at most `k` times.

Return the **minimum** total cost to reach cell `(m - 1, n - 1)` from `(0, 0)`.

**Example 1:**

**Input:** grid = \[\[1,3,3\],\[2,5,4\],\[4,3,5\]\], k = 2

**Output:** 7

**Explanation:**

Initially we are at (0, 0) and cost is 0.

| Current Position | Move | New Position | Total Cost |
| --- | --- | --- | --- |
| `(0, 0)` | Move Down | `(1, 0)` | `0 + 2 = 2` |
| `(1, 0)` | Move Right | `(1, 1)` | `2 + 5 = 7` |
| `(1, 1)` | Teleport to `(2, 2)` | `(2, 2)` | `7 + 0 = 7` |

The minimum cost to reach bottom-right cell is 7.

**Example 2:**

**Input:** grid = \[\[1,2\],\[2,3\],\[3,4\]\], k = 1

**Output:** 9

**Explanation:**

Initially we are at (0, 0) and cost is 0.

| Current Position | Move | New Position | Total Cost |
| --- | --- | --- | --- |
| `(0, 0)` | Move Down | `(1, 0)` | `0 + 2 = 2` |
| `(1, 0)` | Move Right | `(1, 1)` | `2 + 3 = 5` |
| `(1, 1)` | Move Down | `(2, 1)` | `5 + 4 = 9` |

The minimum cost to reach bottom-right cell is 9.

**Constraints:**

- `2 <= m, n <= 80`
- `m == grid.length`
- `n == grid[i].length`
- `0 <= grid[i][j] <= 104`
- `0 <= k <= 10`

## Hints

- Use dynamic programming to solve the problem efficiently.
- Think of the solution in terms of up to `k` teleportation steps. At each step, compute the minimum cost to reach each cell, either through a normal move or a teleportation from the previous step.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minCost(self, grid: List[List[int]], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minCost(vector<vector<int>>& grid, int k) {
        
    }
};
```
