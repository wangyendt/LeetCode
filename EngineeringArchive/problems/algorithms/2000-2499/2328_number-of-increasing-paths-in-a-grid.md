---
id: "2328"
slug: "number-of-increasing-paths-in-a-grid"
difficulty: "Hard"
category: "Algorithms"
tags: ["depth-first-search","breadth-first-search","graph","topological-sort","memoization","array","dynamic-programming","matrix"]
ac_rate: 54.59129038015349
likes: 71
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/number-of-increasing-paths-in-a-grid/"
leetcode_com_url: "https://leetcode.com/problems/number-of-increasing-paths-in-a-grid/"
---

# 2328. 网格图中递增路径的数目 / Number of Increasing Paths in a Grid

## 中文题目

给你一个 `m x n` 的整数网格图 `grid` ，你可以从一个格子移动到 `4` 个方向相邻的任意一个格子。

请你返回在网格图中从 **任意** 格子出发，达到 **任意** 格子，且路径中的数字是 **严格递增** 的路径数目。由于答案可能会很大，请将结果对 `109 + 7` **取余** 后返回。

如果两条路径中访问过的格子不是完全相同的，那么它们视为两条不同的路径。

**示例 1：**

![](https://assets.leetcode.com/uploads/2022/05/10/griddrawio-4.png)

```
输入：grid = [[1,1],[3,4]]
输出：8
解释：严格递增路径包括：
- 长度为 1 的路径：[1]，[1]，[3]，[4] 。
- 长度为 2 的路径：[1 -> 3]，[1 -> 4]，[3 -> 4] 。
- 长度为 3 的路径：[1 -> 3 -> 4] 。
路径数目为 4 + 3 + 1 = 8 。
```

**示例 2：**

```
输入：grid = [[1],[2]]
输出：3
解释：严格递增路径包括：
- 长度为 1 的路径：[1]，[2] 。
- 长度为 2 的路径：[1 -> 2] 。
路径数目为 2 + 1 = 3 。
```

**提示：**

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m, n <= 1000`
- `1 <= m * n <= 105`
- `1 <= grid[i][j] <= 105`

## English Statement

You are given an `m x n` integer matrix `grid`, where you can move from a cell to any adjacent cell in all `4` directions.

Return *the number of **strictly** **increasing** paths in the grid such that you can start from **any** cell and end at **any** cell.* Since the answer may be very large, return it **modulo** `109 + 7`.

Two paths are considered different if they do not have exactly the same sequence of visited cells.

**Example 1:**

![](https://assets.leetcode.com/uploads/2022/05/10/griddrawio-4.png)

```
Input: grid = [[1,1],[3,4]]
Output: 8
Explanation: The strictly increasing paths are:
- Paths with length 1: [1], [1], [3], [4].
- Paths with length 2: [1 -> 3], [1 -> 4], [3 -> 4].
- Paths with length 3: [1 -> 3 -> 4].
The total number of paths is 4 + 3 + 1 = 8.
```

**Example 2:**

```
Input: grid = [[1],[2]]
Output: 3
Explanation: The strictly increasing paths are:
- Paths with length 1: [1], [2].
- Paths with length 2: [1 -> 2].
The total number of paths is 2 + 1 = 3.
```

**Constraints:**

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m, n <= 1000`
- `1 <= m * n <= 105`
- `1 <= grid[i][j] <= 105`

## Hints

- How can you calculate the number of increasing paths that start from a cell (i, j)? Think about dynamic programming.
- Define f(i, j) as the number of increasing paths starting from cell (i, j). Try to find how f(i, j) is related to each of f(i, j+1), f(i, j-1), f(i+1, j) and f(i-1, j).

## Similar Questions

- [矩阵中的最长递增路径](https://leetcode.cn/problems/longest-increasing-path-in-a-matrix/) (Hard)
- [所有可能的路径](https://leetcode.cn/problems/all-paths-from-source-to-target/) (Medium)
- [矩阵中严格递增的单元格数](https://leetcode.cn/problems/maximum-strictly-increasing-cells-in-a-matrix/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def countPaths(self, grid: list[list[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countPaths(vector<vector<int>>& grid) {
        
    }
};
```
