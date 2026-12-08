---
id: "2617"
slug: "minimum-number-of-visited-cells-in-a-grid"
difficulty: "Hard"
category: "Algorithms"
tags: ["stack","breadth-first-search","union-find","array","dynamic-programming","matrix","monotonic-stack","heap-priority-queue"]
ac_rate: 36.9953315973444
likes: 82
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-number-of-visited-cells-in-a-grid/"
leetcode_com_url: "https://leetcode.com/problems/minimum-number-of-visited-cells-in-a-grid/"
---

# 2617. 网格图中最少访问的格子数 / Minimum Number of Visited Cells in a Grid

## 中文题目

给你一个下标从 **0** 开始的 `m x n` 整数矩阵 `grid` 。你一开始的位置在 **左上角** 格子 `(0, 0)` 。

当你在格子 `(i, j)` 的时候，你可以移动到以下格子之一：

- 满足 `j < k <= grid[i][j] + j` 的格子 `(i, k)` （向右移动），或者
- 满足 `i < k <= grid[i][j] + i` 的格子 `(k, j)` （向下移动）。

请你返回到达 **右下角** 格子 `(m - 1, n - 1)` 需要经过的最少移动格子数，如果无法到达右下角格子，请你返回 `-1` 。

**示例 1：**

![](https://assets.leetcode.com/uploads/2023/01/25/ex1.png)

```
输入：grid = [[3,4,2,1],[4,2,3,1],[2,1,0,0],[2,4,0,0]]
输出：4
解释：上图展示了到达右下角格子经过的 4 个格子。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2023/01/25/ex2.png)

```
输入：grid = [[3,4,2,1],[4,2,1,1],[2,1,1,0],[3,4,1,0]]
输出：3
解释：上图展示了到达右下角格子经过的 3 个格子。
```

**示例 3：**

![](https://assets.leetcode.com/uploads/2023/01/26/ex3.png)

```
输入：grid = [[2,1,0],[1,0,0]]
输出：-1
解释：无法到达右下角格子。
```

**提示：**

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m, n <= 105`
- `1 <= m * n <= 105`
- `0 <= grid[i][j] < m * n`
- `grid[m - 1][n - 1] == 0`

## English Statement

You are given a **0-indexed** `m x n` integer matrix `grid`. Your initial position is at the **top-left** cell `(0, 0)`.

Starting from the cell `(i, j)`, you can move to one of the following cells:

- Cells `(i, k)` with `j < k <= grid[i][j] + j` (rightward movement), or
- Cells `(k, j)` with `i < k <= grid[i][j] + i` (downward movement).

Return *the minimum number of cells you need to visit to reach the **bottom-right** cell* `(m - 1, n - 1)`. If there is no valid path, return `-1`.

**Example 1:**

![](https://assets.leetcode.com/uploads/2023/01/25/ex1.png)

```
Input: grid = [[3,4,2,1],[4,2,3,1],[2,1,0,0],[2,4,0,0]]
Output: 4
Explanation: The image above shows one of the paths that visits exactly 4 cells.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2023/01/25/ex2.png)

```
Input: grid = [[3,4,2,1],[4,2,1,1],[2,1,1,0],[3,4,1,0]]
Output: 3
Explanation: The image above shows one of the paths that visits exactly 3 cells.
```

**Example 3:**

![](https://assets.leetcode.com/uploads/2023/01/26/ex3.png)

```
Input: grid = [[2,1,0],[1,0,0]]
Output: -1
Explanation: It can be proven that no path exists.
```

**Constraints:**

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m, n <= 105`
- `1 <= m * n <= 105`
- `0 <= grid[i][j] < m * n`
- `grid[m - 1][n - 1] == 0`

## Hints

- For each cell (i,j), it is critical to find out the minimum number of steps to reach (i,j), denoted dis\[i\]\[j\], quickly, given the tight constraint.
- Calculate dis\[i\]\[j\] going left to right, top to bottom.
- Suppose we want to calculate dis\[i\]\[j\], keep track of a priority queue that stores (dis\[i\]\[k\], i, k) for all k ≤ j, and another priority queue that stores (dis\[k\]\[j\], k, j) for all k ≤ i.

## Similar Questions

- [跳跃游戏 II](https://leetcode.cn/problems/jump-game-ii/) (Medium)
- [跳跃游戏](https://leetcode.cn/problems/jump-game/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minimumVisitedCells(self, grid: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumVisitedCells(vector<vector<int>>& grid) {
        
    }
};
```
