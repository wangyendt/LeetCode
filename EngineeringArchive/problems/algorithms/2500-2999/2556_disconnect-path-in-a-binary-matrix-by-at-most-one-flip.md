---
id: "2556"
slug: "disconnect-path-in-a-binary-matrix-by-at-most-one-flip"
difficulty: "Medium"
category: "Algorithms"
tags: ["depth-first-search","breadth-first-search","array","dynamic-programming","matrix"]
ac_rate: 32.896725440806044
likes: 41
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/disconnect-path-in-a-binary-matrix-by-at-most-one-flip/"
leetcode_com_url: "https://leetcode.com/problems/disconnect-path-in-a-binary-matrix-by-at-most-one-flip/"
---

# 2556. 二进制矩阵中翻转最多一次使路径不连通 / Disconnect Path in a Binary Matrix by at Most One Flip

## 中文题目

给你一个下标从 **0** 开始的 `m x n` **二进制** 矩阵 `grid` 。你可以从一个格子 `(row, col)` 移动到格子 `(row + 1, col)` 或者 `(row, col + 1)` ，前提是前往的格子值为 `1` 。如果从 `(0, 0)` 到 `(m - 1, n - 1)` 没有任何路径，我们称该矩阵是 **不连通** 的。

你可以翻转 **最多一个** 格子的值（也可以不翻转）。你 **不能翻转** 格子 `(0, 0)` 和 `(m - 1, n - 1)` 。

如果可以使矩阵不连通，请你返回 `true` ，否则返回 `false` 。

**注意** ，翻转一个格子的值，可以使它的值从 `0` 变 `1` ，或从 `1` 变 `0` 。

**示例 1：**

![](https://assets.leetcode.com/uploads/2022/12/07/yetgrid2drawio.png)

```
输入：grid = [[1,1,1],[1,0,0],[1,1,1]]
输出：true
解释：按照上图所示我们翻转蓝色格子里的值，翻转后从 (0, 0) 到 (2, 2) 没有路径。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2022/12/07/yetgrid3drawio.png)

```
输入：grid = [[1,1,1],[1,0,1],[1,1,1]]
输出：false
解释：无法翻转至多一个格子，使 (0, 0) 到 (2, 2) 没有路径。
```

**提示：**

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m, n <= 1000`
- `1 <= m * n <= 105`
- `grid[0][0] == grid[m - 1][n - 1] == 1`

## English Statement

You are given a **0-indexed** `m x n` **binary** matrix `grid`. You can move from a cell `(row, col)` to any of the cells `(row + 1, col)` or `(row, col + 1)` that has the value `1`. The matrix is **disconnected** if there is no path from `(0, 0)` to `(m - 1, n - 1)`.

You can flip the value of **at most one** (possibly none) cell. You **cannot flip** the cells `(0, 0)` and `(m - 1, n - 1)`.

Return `true` *if it is possible to make the matrix disconnect or* `false` *otherwise*.

**Note** that flipping a cell changes its value from `0` to `1` or from `1` to `0`.

**Example 1:**

![](https://assets.leetcode.com/uploads/2022/12/07/yetgrid2drawio.png)

```
Input: grid = [[1,1,1],[1,0,0],[1,1,1]]
Output: true
Explanation: We can change the cell shown in the diagram above. There is no path from (0, 0) to (2, 2) in the resulting grid.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2022/12/07/yetgrid3drawio.png)

```
Input: grid = [[1,1,1],[1,0,1],[1,1,1]]
Output: false
Explanation: It is not possible to change at most one cell such that there is not path from (0, 0) to (2, 2).
```

**Constraints:**

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m, n <= 1000`
- `1 <= m * n <= 105`
- `grid[i][j]` is either `0` or `1`.
- `grid[0][0] == grid[m - 1][n - 1] == 1`

## Hints

- We can consider the grid a graph with edges between adjacent cells.
- If you can find two non-intersecting paths from (0, 0) to (m - 1, n - 1) then the answer is false. Otherwise, it is always true.

## Similar Questions

- [元素和为目标值的子矩阵数量](https://leetcode.cn/problems/number-of-submatrices-that-sum-to-target/) (Hard)
- [使网格图至少有一条有效路径的最小代价](https://leetcode.cn/problems/minimum-cost-to-make-at-least-one-valid-path-in-a-grid/) (Hard)
- [使陆地分离的最少天数](https://leetcode.cn/problems/minimum-number-of-days-to-disconnect-island/) (Hard)
- [包含要求路径的最小带权子图](https://leetcode.cn/problems/minimum-weighted-subgraph-with-the-required-paths/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def isPossibleToCutPath(self, grid: List[List[int]]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool isPossibleToCutPath(vector<vector<int>>& grid) {
        
    }
};
```
