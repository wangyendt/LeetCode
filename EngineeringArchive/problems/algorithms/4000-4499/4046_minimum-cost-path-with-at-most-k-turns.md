---
id: "4046"
slug: "minimum-cost-path-with-at-most-k-turns"
difficulty: "Hard"
category: "Algorithms"
tags: ["graph","array","matrix","shortest-path","heap-priority-queue"]
ac_rate: 59.41463414634146
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-cost-path-with-at-most-k-turns/"
leetcode_com_url: "https://leetcode.com/problems/minimum-cost-path-with-at-most-k-turns/"
---

# 4046. 至多 K 次转向的最小路径代价 / Minimum Cost Path With At Most K Turns

## 中文题目

给你一个大小为 `m x n` 的二维整数数组 `grid`，其中 `grid[i][j]` 表示访问单元格 `(i, j)` 的代价，另给你一个整数 `k`。

你从 **左上角** 单元格 `(0, 0)` 出发，目标是到达 **右下角** 单元格 `(m - 1, n - 1)`。

在每个单元格中，你可以向四个方向之一移动一步：**上**、**下**、**左** 或 **右**。

路径的代价是所访问的所有单元格的值之和，**包括** 起始单元格和目标单元格。如果一个单元格被多次访问，其值每次被访问时都会计入。

返回在 **至多** 进行 `k` 次转向的情况下，到达 `(m - 1, n - 1)` 的 **最小** 可能路径代价。如果不存在这样的路径，返回 `-1`。

当两次连续移动之间的方向发生改变时，就发生了一次 **转向** 。例如，先向右移动再向下移动算作一次转向，而连续向右移动则不算转向。

**示例 1：**

**输入：** grid = \[\[2,7,3\],\[1,4,5\]\], k = 1

**输出：** 12

**解释：**

- 一条最优路径为 `(0, 0) → (1, 0) → (1, 1) → (1, 2)`。移动方向依次为：下、右、右。
- 方向从向下变为向右一次，因此该路径恰好使用了 `k = 1` 次转向。
- 总路径代价为 `2 + 1 + 4 + 5 = 12`。

**示例 2：**

**输入：** grid = \[\[4,1,9\],\[3,2,5\],\[4,8,6\]\], k = 2

**输出：** 20

**解释：**

- 一条最优路径为 `(0, 0) → (1, 0) → (1, 1) → (1, 2) → (2, 2)`。移动方向依次为：下、右、右、下。
- 方向从向下变为向右、从向右变为向下各一次，因此该路径恰好使用了 `k = 2` 次转向。
- 总路径代价为 `4 + 3 + 2 + 5 + 6 = 20`。

**示例 3：**

**输入：** grid = \[\[1,9\],\[3,4\]\], k = 0

**输出：** -1

**解释：**

- 使用 `k = 0` 次转向无法到达 `(1, 1)`。因此，答案是 -1。

**提示：**

- `1 <= m == grid.length <= 75`
- `1 <= n == grid[i].length <= 75`
- `0 <= grid[i][j] <= 1000`
- `0 <= k < min(m, n)`

## English Statement

You are given a 2D integer array `grid` of size `m x n`, where `grid[i][j]` represents the cost of visiting cell `(i, j)`, and an integer `k`.

You start at the **top-left** cell `(0, 0)` and want to reach the **bottom-right** cell `(m - 1, n - 1)`.

From each cell, you may move one step in any of the four directions: **up**, **down**, **left**, or **right**.

The cost of a path is the sum of the values of all visited cells, **including** the starting and ending cells. If a cell is visited more than once, its value is included each time it is visited.

Return the **minimum** possible path cost to reach `(m - 1, n - 1)` using **at most** `k` turns. If no such path exists, return `-1`.

A **turn** occurs when the direction changes between two consecutive moves. For example, moving right and then down counts as one turn, while moving right and then right does not.

**Example 1:**

**Input:** grid = \[\[2,7,3\],\[1,4,5\]\], k = 1

**Output:** 12

**Explanation:**

- An optimal path is `(0, 0) → (1, 0) → (1, 1) → (1, 2)`. The moves are down, right, right.
- The direction changes from down to right once, so the path uses exactly `k = 1` turn.
- The total path cost is `2 + 1 + 4 + 5 = 12`.

**Example 2:**

**Input:** grid = \[\[4,1,9\],\[3,2,5\],\[4,8,6\]\], k = 2

**Output:** 20

**Explanation:**​​​​​​​

- An optimal path is `(0, 0) → (1, 0) → (1, 1) → (1, 2) → (2, 2)`. The moves are down, right, right, down.
- The direction changes from down to right and from right to down, so the path uses exactly `k = 2` turns.
- The total path cost is `4 + 3 + 2 + 5 + 6 = 20`.

**Example 3:**

**Input:** grid = \[\[1,9\],\[3,4\]\], k = 0

**Output:** -1

**Explanation:**

- It is impossible to reach `(1, 1)` using `k = 0` turns. Thus, the answer is -1.

**Constraints:**

- `1 <= m == grid.length <= 75`
- `1 <= n == grid[i].length <= 75`
- `0 <= grid[i][j] <= 1000`
- `0 <= k < min(m, n)`

## Hints

- **1a (Dynamic Programming).** Track the minimum cost for each cell, number of turns used, and direction of the last move. Initialize paths with no turns by moving straight from the starting cell.
- **1b (Dynamic Programming).** To arrive at a cell in direction `d`, either continue in direction `d` without adding a turn, or change from another direction and add one turn.
- **1c (Dynamic Programming).** Process turn counts in increasing order. For each direction, sweep the grid in that direction so that straight-move transitions use states already computed in the current layer. This gives `O(m * n * (k + 1))` time.
- **2a (Dijkstra).** Treat each combination of cell, last move direction, and number of turns used as a shortest-path state. A move costs the value of the destination cell.
- **2b (Dijkstra).** Changing direction adds one turn, while the first move adds none. Start with cost `grid[0][0]`, discard states using more than `k` turns, and run Dijkstra's algorithm.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minCost(self, grid: list[list[int]], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minCost(vector<vector<int>>& grid, int k) {
        
    }
};
```
