---
id: "1568"
slug: "minimum-number-of-days-to-disconnect-island"
difficulty: "Hard"
category: "Algorithms"
tags: ["depth-first-search","breadth-first-search","array","matrix","articulation-point","strongly-connected-component"]
ac_rate: 45.615011528981476
likes: 60
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-number-of-days-to-disconnect-island/"
leetcode_com_url: "https://leetcode.com/problems/minimum-number-of-days-to-disconnect-island/"
---

# 1568. 使陆地分离的最少天数 / Minimum Number of Days to Disconnect Island

## 中文题目

给你一个大小为 `m x n` ，由若干 `0` 和 `1` 组成的二维网格 `grid` ，其中 `1` 表示陆地， `0` 表示水。**岛屿** 由水平方向或竖直方向上相邻的 `1` （陆地）连接形成。

如果 **恰好只有一座岛屿** ，则认为陆地是 **连通的** ；否则，陆地就是 **分离的** 。

一天内，可以将 **任何单个** 陆地单元（`1`）更改为水单元（`0`）。

返回使陆地分离的最少天数。

**示例 1：**

![](https://assets.leetcode.com/uploads/2021/12/24/land1.jpg)

```
输入：grid = [[0,1,1,0],[0,1,1,0],[0,0,0,0]]
输出：2
解释：至少需要 2 天才能得到分离的陆地。
将陆地 grid[1][1] 和 grid[0][2] 更改为水，得到两个分离的岛屿。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2021/12/24/land2.jpg)

```
输入：grid = [[1,1]]
输出：2
解释：如果网格中都是水，也认为是分离的 ([[1,1]] -> [[0,0]])，0 岛屿。
```

**提示：**

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m, n <= 30`
- `grid[i][j]` 为 `0` 或 `1`

## English Statement

You are given an `m x n` binary grid `grid` where `1` represents land and `0` represents water. An **island** is a maximal **4-directionally** (horizontal or vertical) connected group of `1`'s.

The grid is said to be **connected** if we have **exactly one island**, otherwise is said **disconnected**.

In one day, we are allowed to change **any** single land cell `(1)` into a water cell `(0)`.

Return *the minimum number of days to disconnect the grid*.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/12/24/land1.jpg)

```
Input: grid = [[0,1,1,0],[0,1,1,0],[0,0,0,0]]

Output: 2
Explanation: We need at least 2 days to get a disconnected grid.
Change land grid[1][1] and grid[0][2] to water and get 2 disconnected island.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2021/12/24/land2.jpg)

```
Input: grid = [[1,1]]
Output: 2
Explanation: Grid of full water is also disconnected ([[1,1]] -> [[0,0]]), 0 islands.
```

**Constraints:**

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m, n <= 30`
- `grid[i][j]` is either `0` or `1`.

## Hints

- Return 0 if the grid is already disconnected.
- Return 1 if changing a single land to water disconnect the island.
- Otherwise return 2.
- We can disconnect the grid within at most 2 days.

## Similar Questions

- [二进制矩阵中翻转最多一次使路径不连通](https://leetcode.cn/problems/disconnect-path-in-a-binary-matrix-by-at-most-one-flip/) (Medium)
- [施法所需最低符文数量](https://leetcode.cn/problems/minimum-runes-to-add-to-cast-spell/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def minDays(self, grid: list[list[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minDays(vector<vector<int>>& grid) {
        
    }
};
```
