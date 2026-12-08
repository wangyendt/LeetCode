---
id: "2658"
slug: "maximum-number-of-fish-in-a-grid"
difficulty: "Medium"
category: "Algorithms"
tags: ["depth-first-search","breadth-first-search","union-find","array","matrix"]
ac_rate: 71.94691907943579
likes: 38
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-number-of-fish-in-a-grid/"
leetcode_com_url: "https://leetcode.com/problems/maximum-number-of-fish-in-a-grid/"
---

# 2658. 网格图中鱼的最大数目 / Maximum Number of Fish in a Grid

## 中文题目

给你一个下标从 **0** 开始大小为 `m x n` 的二维整数数组 `grid` ，其中下标在 `(r, c)` 处的整数表示：

- 如果 `grid[r][c] = 0` ，那么它是一块 **陆地** 。
- 如果 `grid[r][c] > 0` ，那么它是一块 **水域** ，且包含 `grid[r][c]` 条鱼。

一位渔夫可以从任意 **水域** 格子 `(r, c)` 出发，然后执行以下操作任意次：

- 捕捞格子 `(r, c)` 处所有的鱼，或者
- 移动到相邻的 **水域** 格子。

请你返回渔夫最优策略下， **最多** 可以捕捞多少条鱼。如果没有水域格子，请你返回 `0` 。

格子 `(r, c)` **相邻** 的格子为 `(r, c + 1)` ，`(r, c - 1)` ，`(r + 1, c)` 和 `(r - 1, c)` ，前提是相邻格子在网格图内。

**示例 1：**

![](https://assets.leetcode.com/uploads/2023/03/29/example.png)

```
输入：grid = [[0,2,1,0],[4,0,0,3],[1,0,0,4],[0,3,2,0]]
输出：7
解释：渔夫可以从格子 (1,3) 出发，捕捞 3 条鱼，然后移动到格子 (2,3) ，捕捞 4 条鱼。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2023/03/29/example2.png)

```
输入：grid = [[1,0,0,0],[0,0,0,0],[0,0,0,0],[0,0,0,1]]
输出：1
解释：渔夫可以从格子 (0,0) 或者 (3,3) ，捕捞 1 条鱼。
```

**提示：**

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m, n <= 10`
- `0 <= grid[i][j] <= 10`

## English Statement

You are given a **0-indexed** 2D matrix `grid` of size `m x n`, where `(r, c)` represents:

- A **land** cell if `grid[r][c] = 0`, or
- A **water** cell containing `grid[r][c]` fish, if `grid[r][c] > 0`.

A fisher can start at any **water** cell `(r, c)` and can do the following operations any number of times:

- Catch all the fish at cell `(r, c)`, or
- Move to any adjacent **water** cell.

Return *the **maximum** number of fish the fisher can catch if he chooses his starting cell optimally, or* `0` if no water cell exists.

An **adjacent** cell of the cell `(r, c)`, is one of the cells `(r, c + 1)`, `(r, c - 1)`, `(r + 1, c)` or `(r - 1, c)` if it exists.

**Example 1:**

![](https://assets.leetcode.com/uploads/2023/03/29/example.png)

```
Input: grid = [[0,2,1,0],[4,0,0,3],[1,0,0,4],[0,3,2,0]]
Output: 7
Explanation: The fisher can start at cell (1,3) and collect 3 fish, then move to cell (2,3) and collect 4 fish.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2023/03/29/example2.png)

```
Input: grid = [[1,0,0,0],[0,0,0,0],[0,0,0,0],[0,0,0,1]]
Output: 1
Explanation: The fisher can start at cells (0,0) or (3,3) and collect a single fish. 
```

**Constraints:**

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m, n <= 10`
- `0 <= grid[i][j] <= 10`

## Hints

- Run DFS from each non-zero cell.
- Each time you pick a cell to start from, add up the number of fish contained in the cells you visit.

## Similar Questions

- [岛屿数量](https://leetcode.cn/problems/number-of-islands/) (Medium)
- [岛屿的最大面积](https://leetcode.cn/problems/max-area-of-island/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def findMaxFish(self, grid: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int findMaxFish(vector<vector<int>>& grid) {
        
    }
};
```
