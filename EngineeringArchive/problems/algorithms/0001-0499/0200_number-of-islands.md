---
id: "200"
slug: "number-of-islands"
difficulty: "Medium"
category: "Algorithms"
tags: ["depth-first-search","breadth-first-search","union-find","array","matrix"]
ac_rate: 64.24327603606474
likes: 3074
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/number-of-islands/"
leetcode_com_url: "https://leetcode.com/problems/number-of-islands/"
---

# 200. 岛屿数量 / Number of Islands

## 中文题目

给你一个由 `'1'`（陆地）和 `'0'`（水）组成的的二维网格，请你计算网格中岛屿的数量。

岛屿总是被水包围，并且每座岛屿只能由水平方向和/或竖直方向上相邻的陆地连接形成。

此外，你可以假设该网格的四条边均被水包围。

**示例 1：**

```
输入：grid = [
  ['1','1','1','1','0'],
  ['1','1','0','1','0'],
  ['1','1','0','0','0'],
  ['0','0','0','0','0']
]
输出：1
```

**示例 2：**

```
输入：grid = [
  ['1','1','0','0','0'],
  ['1','1','0','0','0'],
  ['0','0','1','0','0'],
  ['0','0','0','1','1']
]
输出：3
```

**提示：**

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m, n <= 300`
- `grid[i][j]` 的值为 `'0'` 或 `'1'`

## English Statement

Given an `m x n` 2D binary grid `grid` which represents a map of `'1'`s (land) and `'0'`s (water), return *the number of islands*.

An **island** is surrounded by water and is formed by connecting adjacent lands horizontally or vertically. You may assume all four edges of the grid are all surrounded by water.

**Example 1:**

```
Input: grid = [
  ["1","1","1","1","0"],
  ["1","1","0","1","0"],
  ["1","1","0","0","0"],
  ["0","0","0","0","0"]
]
Output: 1
```

**Example 2:**

```
Input: grid = [
  ["1","1","0","0","0"],
  ["1","1","0","0","0"],
  ["0","0","1","0","0"],
  ["0","0","0","1","1"]
]
Output: 3
```

**Constraints:**

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m, n <= 300`
- `grid[i][j]` is `'0'` or `'1'`.

## Hints

_No hints available._

## Similar Questions

- [被围绕的区域](https://leetcode.cn/problems/surrounded-regions/) (Medium)
- [墙与门](https://leetcode.cn/problems/walls-and-gates/) (Medium)
- [岛屿数量 II](https://leetcode.cn/problems/number-of-islands-ii/) (Hard)
- [无向图中连通分量的数目](https://leetcode.cn/problems/number-of-connected-components-in-an-undirected-graph/) (Medium)
- [棋盘上的战舰](https://leetcode.cn/problems/battleships-in-a-board/) (Medium)
- [不同岛屿的数量](https://leetcode.cn/problems/number-of-distinct-islands/) (Medium)
- [岛屿的最大面积](https://leetcode.cn/problems/max-area-of-island/) (Medium)
- [统计子岛屿](https://leetcode.cn/problems/count-sub-islands/) (Medium)
- [找到所有的农场组](https://leetcode.cn/problems/find-all-groups-of-farmland/) (Medium)
- [统计无向图中无法互相到达点对数](https://leetcode.cn/problems/count-unreachable-pairs-of-nodes-in-an-undirected-graph/) (Medium)
- [网格图中鱼的最大数目](https://leetcode.cn/problems/maximum-number-of-fish-in-a-grid/) (Medium)
- [总价值可以被 K 整除的岛屿数目](https://leetcode.cn/problems/count-islands-with-total-value-divisible-by-k/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numIslands(vector<vector<char>>& grid) {
        
    }
};
```
