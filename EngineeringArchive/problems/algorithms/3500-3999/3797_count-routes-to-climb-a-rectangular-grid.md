---
id: "3797"
slug: "count-routes-to-climb-a-rectangular-grid"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","dynamic-programming","matrix","prefix-sum"]
ac_rate: 57.26546315477952
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-routes-to-climb-a-rectangular-grid/"
leetcode_com_url: "https://leetcode.com/problems/count-routes-to-climb-a-rectangular-grid/"
---

# 3797. 统计在矩形格子里移动的路径数目 / Count Routes to Climb a Rectangular Grid

## 中文题目

给你一个大小为 `n` 的字符串数组 `grid`，其中每个字符串 `grid[i]` 的长度为 `m`。字符 `grid[i][j]` 是以下符号之一：

- `'.'`：该单元格可用。
- `'#'`：该单元格被阻塞。

你想计算攀爬 `grid` 的不同路径数量。每条路径必须从最后一行（第 `n - 1` 行）的任何一个格子开始，并在第一行（第 0 行）结束。

但是，路径受到以下限制：

- 你只能从一个可用单元格移动到 **另一个** 可用单元格。
- 每次移动的 **欧几里得距离至多** 为 `d`，其中 `d` 是给定的整数参数。两个单元格 `(r1, c1)` 和 `(r2, c2)` 之间的欧几里得距离为 `sqrt((r1 - r2)2 + (c1 - c2)2)`。
- 每次移动要么留在同一行，要么移动到正上方的一行（从第 `r` 行到第 `r - 1` 行）。
- 你不能连续两次移动都留在同一行。如果你在一次移动中留在同一行（且该移动不是最后一次移动），你的下一次移动必须进入上一行。

返回一个整数，表示此类路径的数量。由于答案可能很大，请将其对 `109 + 7` **取余** 后返回。

**示例 1:**

**输入:** grid = \["..","#."\], d = 1

**输出:** 2

**解释:**

我们按顺序标记路径中访问的单元格，从 1 开始。两条路径分别是：

```
.2
#1 
```

```
32
#1 
```

我们可以从单元格 (1, 1) 移动到单元格 (0, 1)，因为欧几里得距离为 `sqrt((1 - 0)2 + (1 - 1)2) = sqrt(1) <= d`。

但是，我们不能从单元格 (1, 1) 移动到单元格 (0, 0)，因为欧几里得距离为 `sqrt((1 - 0)2 + (1 - 0)2) = sqrt(2) > d`。

**示例 2:**

**输入:** grid = \["..","#."\], d = 2

**输出:** 4

**解释:**

示例 1 中的两条路径也符合条件。另外两条路径是：

```
2.
#1 
```

```
23
#1 
```

注意，我们可以从 (1, 1) 移动到 (0, 0)，因为欧几里得距离 `sqrt(2) <= d`。

**示例 3:**

**输入:** grid = \["#"\], d = 750

**输出:** 0

**解释:**

我们无法选择任何单元格作为起始单元格。因此，不存在路径。

**示例 4:**

**输入:** grid = \[".."\], d = 1

**输出:** 4

**解释:**

可能的路径为：

```
.1 
```

```
1. 
```

```
12 
```

```
21 
```

**提示:**

- `1 <= n == grid.length <= 750`
- `1 <= m == grid[i].length <= 750`
- `grid[i][j]` 为 `'.'` 或 `'#'`。
- `1 <= d <= 750`

## English Statement

You are given a string array `grid` of size `n`, where each string `grid[i]` has length `m`. The character `grid[i][j]` is one of the following symbols:

- `'.'`: The cell is available.
- `'#'`: The cell is blocked.

You want to count the number of different routes to climb `grid`. Each route must start from *any cell* in the bottom row (row `n - 1`) and end in the top row (row 0).

However, there are some constraints on the route.

- You can only move from one available cell to **another** available cell.
- The **Euclidean distance** of each move is **at most** `d`, where `d` is an integer parameter given to you. The Euclidean distance between two cells `(r1, c1)`, `(r2, c2)` is `sqrt((r1 - r2)2 + (c1 - c2)2)`.
- Each move either stays on the same row or moves to the row directly above (from row `r` to `r - 1`).
- You cannot stay on the same row for two consecutive turns. If you stay on the same row in a move (and this move is not the last move), your next move must go to the row above.

Return an integer denoting the number of such routes. Since the answer may be very large, return it **modulo** `109 + 7`.

**Example 1:**

**Input:** grid = \["..","#."\], d = 1

**Output:** 2

**Explanation:**

We label the cells we visit in the routes sequentially, starting from 1. The two routes are:

```
.2
#1
```

```
32
#1
```

We can move from the cell (1, 1) to the cell (0, 1) because the Euclidean distance is `sqrt((1 - 0)2 + (1 - 1)2) = sqrt(1) <= d`.

However, we cannot move from the cell (1, 1) to the cell (0, 0) because the Euclidean distance is `sqrt((1 - 0)2 + (1 - 0)2) = sqrt(2) > d`.

**Example 2:**

**Input:** grid = \["..","#."\], d = 2

**Output:** 4

**Explanation:**

Two of the routes are given in example 1. The other two routes are:

```
2.
#1
```

```
23
#1
```

Note that we can move from (1, 1) to (0, 0) because the Euclidean distance is `sqrt(2) <= d`.

**Example 3:**

**Input:** grid = \["#"\], d = 750

**Output:** 0

**Explanation:**

We cannot choose any cell as the starting cell. Therefore, there are no routes.

**Example 4:**

**Input:** grid = \[".."\], d = 1

**Output:** 4

**Explanation:**

The possible routes are:

```
.1
```

```
1.
```

```
12
```

```
21
```

**Constraints:**

- `1 <= n == grid.length <= 750`
- `1 <= m == grid[i].length <= 750`
- `grid[i][j]` is `'.'` or `'#'`.
- `1 <= d <= 750`

## Hints

- Use dynamic programming.
- Let `dp[r][c][0]` be the number of ways to reach `(r, c)` where the last move came from row `r + 1` (moved up), and let `dp[r][c][1]` be the number of ways where the last move stayed on row `r`.
- Make computations faster using prefix sums over columns to aggregate contributions from cells within Euclidean distance `d`.
- Combine `dp[r][c][0]` and `dp[r][c][1]` for all columns `c` in row `r` to produce the `dp` values used for row `r - 1`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def numberOfRoutes(self, grid: List[str], d: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numberOfRoutes(vector<string>& grid, int d) {
        
    }
};
```
