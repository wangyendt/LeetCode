---
id: "3938"
slug: "maximum-path-intersection-sum-in-a-grid"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming","matrix","prefix-sum"]
ac_rate: 37.531216553692474
likes: 5
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-path-intersection-sum-in-a-grid/"
leetcode_com_url: "https://leetcode.com/problems/maximum-path-intersection-sum-in-a-grid/"
---

# 3938. 矩阵中最大共享路径和 / Maximum Path Intersection Sum in a Grid

## 中文题目

给你一个 `m x n` 的整数矩阵 `grid` 。

两个玩家在矩阵中移动：

- 玩家 1 从左上角单元格 `(0, 0)` 出发，只能向右或向下移动。他们的目的地是右下角单元格 `(m - 1, n - 1)` 。
- 玩家 2 从左下角单元格 `(m - 1, 0)` 出发，只能向右或向上移动。他们的目的地是右上角单元格 `(0, n - 1)` 。

每个玩家必须选择一条从各自起始单元格到目的地的有效路径。

如果一个单元格属于 **两条** 被选中的路径，则称该单元格为 **共享** 单元格。

返回一个整数，表示所有 **共享** 单元格的值的 **最大** 可能总和。

**示例 1：**

![](https://assets.leetcode.com/uploads/2026/05/19/image.png)​​​​​​​

**输入：** grid = \[\[1,2,0,-3\],\[1,-2,1,0\],\[-4,2,-1,3\],\[3,-3,3,-2\],\[-1,-5,0,1\]\]

**输出：** 4

**解释：**

图中展示了一种最优路径选择。

- 玩家 1 沿着从左上角到右下角的红色/紫色路径移动：

  - `(0, 0) → (1, 0) → (2, 0) → (2, 1) → (2, 2) → (2, 3) → (3, 3) → (4, 3)`
- 玩家 2 沿着从左下角到右上角的蓝色/紫色路径移动：

  - `(4, 0) → (4, 1) → (3, 1) → (2, 1) → (2, 2) → (2, 3) → (1, 3) → (0, 3)`
- 共享单元格为 `(2, 1)` 、`(2, 2)` 和 `(2, 3)` 。
- 总和为 `2 + (-1) + 3 = 4` ，这是可能的最大总和。

**示例 2：**

![](https://assets.leetcode.com/uploads/2026/05/19/chatgpt-image-may-19-2026-01_39_39-pm.png)

**输入：** grid = \[\[4,-2,-3\],\[-1,-3,-1\],\[-4,2,-1\]\]

**输出：** 3

**解释：**

图中展示了一对最优路径。

- 玩家 1 沿着红色/紫色路径移动：

  - `(0, 0) → (1, 0) → (1, 1) → (1, 2) → (2, 2)`
- 玩家 2 沿着蓝色/紫色路径移动：

  - `(2, 0) → (1, 0) → (0, 0) → (0, 1) → (0, 2)`
- 共享单元格为 `(0, 0)` 和 `(1, 0)` 。
- 总和为 `4 + (-1) = 3` ，这是可能的最大值。

**提示：**

- `m == grid.length`
- `n == grid[i].length`
- `2 <= m, n <= 1000`
- `4 <= m * n <= 5 * 105`
- `-100 <= grid[i][j] <= 100`

## English Statement

You are given an `m x n` integer matrix `grid`.

Two players move across the grid:

- Player 1 starts at the top-left cell `(0, 0)` and can move only right or down. Their destination is the bottom-right cell `(m - 1, n - 1)`.
- Player 2 starts at the bottom-left cell `(m - 1, 0)` and can move only right or up. Their destination is the top-right cell `(0, n - 1)`.

Each player must choose a valid path from their respective starting cell to their destination.

A cell is called **shared** if it belongs to **both** chosen paths.

Return an integer denoting the **maximum** possible sum of values of all **shared** cells.

**Example 1:**

![](https://assets.leetcode.com/uploads/2026/05/19/image.png)​​​​​​​​​​​​​​​​​​​​​

**Input:** grid = \[\[1,2,0,-3\],\[1,-2,1,0\],\[-4,2,-1,3\],\[3,-3,3,-2\],\[-1,-5,0,1\]\]

**Output:** 4

**Explanation:**

The diagram shows one optimal choice of paths.

- Player 1 follows the red/purple path from the top-left cell to the bottom-right cell:

  - `(0, 0) → (1, 0) → (2, 0) → (2, 1) → (2, 2) → (2, 3) → (3, 3) → (4, 3)`
- Player 2 follows the blue/purple path from the bottom-left cell to the top-right cell:

  - `(4, 0) → (4, 1) → (3, 1) → (2, 1) → (2, 2) → (2, 3) → (1, 3) → (0, 3)`
- The shared cells are `(2, 1)`, `(2, 2)`, and `(2, 3)`.
- The sum is `2 + (-1) + 3 = 4`, which is the maximum possible sum.

**Example 2:**

![](https://assets.leetcode.com/uploads/2026/05/19/chatgpt-image-may-19-2026-01_39_39-pm.png)

**Input:** grid = \[\[4,-2,-3\],\[-1,-3,-1\],\[-4,2,-1\]\]

**Output:** 3

**Explanation:**

One optimal pair of paths is shown in the diagram.

- Player 1 follows the red/purple path:

  - `(0, 0) → (1, 0) → (1, 1) → (1, 2) → (2, 2)`
- Player 2 follows the blue/purple path:

  - `(2, 0) → (1, 0) → (0, 0) → (0, 1) → (0, 2)`
- The shared cells are `(0, 0)` and `(1, 0)`.
- The sum is `4 + (-1) = 3`, which is the maximum possible.

**Constraints:**

- `m == grid.length`
- `n == grid[i].length`
- `2 <= m, n <= 1000`
- `4 <= m * n <= 5 * 105`
- `-100 <= grid[i][j] <= 100`

## Hints

- Notice that the shared cells must be contiguous and lie on the same row or column.
- Additionally, if we have exactly one shared cell, then it must not lie on the first/last row, or the first/last column.
- Reduce this problem to a 1D max subarray sum (of length at least 2) , and check for all `m` rows and `n` columns, making sure that we handle the case with exactly one shared cell separately.
- A slighly modified kadane's algorithm is required to enforce subarray sums to have length at least 2.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxScore(self, grid: list[list[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxScore(vector<vector<int>>& grid) {
        
    }
};
```
