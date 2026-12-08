---
id: "3619"
slug: "count-islands-with-total-value-divisible-by-k"
difficulty: "Medium"
category: "Algorithms"
tags: ["depth-first-search","breadth-first-search","union-find","array","matrix"]
ac_rate: 59.90679736461514
likes: 21
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-islands-with-total-value-divisible-by-k/"
leetcode_com_url: "https://leetcode.com/problems/count-islands-with-total-value-divisible-by-k/"
---

# 3619. 总价值可以被 K 整除的岛屿数目 / Count Islands With Total Value Divisible by K

## 中文题目

给你一个 `m x n` 的矩阵 `grid` 和一个正整数 `k`。一个 **岛屿** 是由 **正** 整数（表示陆地）组成的，并且陆地间 **四周** 连通（水平或垂直）。

一个岛屿的总价值是该岛屿中所有单元格的值之和。

返回总价值可以被 `k` **整除** 的岛屿数量。

**示例 1:**

![](https://assets.leetcode.com/uploads/2025/03/06/example1griddrawio-1.png)

**输入:** grid = \[\[0,2,1,0,0\],\[0,5,0,0,5\],\[0,0,1,0,0\],\[0,1,4,7,0\],\[0,2,0,0,8\]\], k = 5

**输出:** 2

**解释:**

网格中包含四个岛屿。蓝色高亮显示的岛屿的总价值可以被 5 整除，而红色高亮显示的岛屿则不能。

**示例 2:**

![](https://assets.leetcode.com/uploads/2025/03/06/example2griddrawio.png)

**输入:** grid = \[\[3,0,3,0\], \[0,3,0,3\], \[3,0,3,0\]\], k = 3

**输出:** 6

**解释:**

网格中包含六个岛屿，每个岛屿的总价值都可以被 3 整除。

**提示:**

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m, n <= 1000`
- `1 <= m * n <= 105`
- `0 <= grid[i][j] <= 106`
- `1 <= k <= 106`

## English Statement

You are given an `m x n` matrix `grid` and a positive integer `k`. An **island** is a group of **positive** integers (representing land) that are **4-directionally** connected (horizontally or vertically).

The **total value** of an island is the sum of the values of all cells in the island.

Return the number of islands with a total value **divisible by** `k`.

**Example 1:**

![](https://assets.leetcode.com/uploads/2025/03/06/example1griddrawio-1.png)

**Input:** grid = \[\[0,2,1,0,0\],\[0,5,0,0,5\],\[0,0,1,0,0\],\[0,1,4,7,0\],\[0,2,0,0,8\]\], k = 5

**Output:** 2

**Explanation:**

The grid contains four islands. The islands highlighted in blue have a total value that is divisible by 5, while the islands highlighted in red do not.

**Example 2:**

![](https://assets.leetcode.com/uploads/2025/03/06/example2griddrawio.png)

**Input:** grid = \[\[3,0,3,0\], \[0,3,0,3\], \[3,0,3,0\]\], k = 3

**Output:** 6

**Explanation:**

The grid contains six islands, each with a total value that is divisible by 3.

**Constraints:**

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m, n <= 1000`
- `1 <= m * n <= 105`
- `0 <= grid[i][j] <= 106`
- `1 <= k <= 106`

## Hints

- Use a BFS/DFS to find connected components.

## Similar Questions

- [岛屿数量](https://leetcode.cn/problems/number-of-islands/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def countIslands(self, grid: List[List[int]], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countIslands(vector<vector<int>>& grid, int k) {
        
    }
};
```
