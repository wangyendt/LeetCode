---
id: "1254"
slug: "number-of-closed-islands"
difficulty: "Medium"
category: "Algorithms"
tags: ["depth-first-search","breadth-first-search","union-find","array","matrix"]
ac_rate: 65.5972676736642
likes: 358
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/number-of-closed-islands/"
leetcode_com_url: "https://leetcode.com/problems/number-of-closed-islands/"
---

# 1254. 统计封闭岛屿的数目 / Number of Closed Islands

## 中文题目

给定一个由 `0`（陆地）和 `1`（水域）组成的二维网格 `grid`。一个岛屿是由 `0` 组成的、在上下左右四个方向上连通的极大区域，而一个封闭岛屿是指一个被 `1` 从四周（左、上、右、下）**完全** 包围的岛屿。

返回封闭岛屿的数量。

**示例 1：**

![](https://assets.leetcode.com/uploads/2026/10/27/sample_3_1610.png)

**输入：** grid = \[\[1,1,1,1,1,1,1,0\],\[1,0,0,0,0,1,1,0\],\[1,0,1,0,1,1,1,0\],\[1,0,0,0,0,1,0,1\],\[1,1,1,1,1,1,1,0\]\]

**输出：** 2

**解释：**

- 网格中包含四个由 0 组成的岛屿。
- 横跨第 1 行至第 3 行、第 1 列至第 4 列的岛屿被 1 完全包围。它还包围了位于第 2 行、第 2 列的水域单元格。因此，它是一个封闭岛屿。
- 位于第 3 行、第 6 列的单个 0 在上下左右四个方向上都被 1 包围，因此它也是一个封闭岛屿。
- 剩余的两个岛屿都位于第 7 列，该列处于网格边界上，因此它们都不是封闭岛屿。
- 共有两个封闭岛屿，在图中以灰色表示，因此答案为 2。

**示例 2：**

![](https://assets.leetcode.com/uploads/2026/10/27/sample_4_1610.png)

**输入：** grid = \[\[0,0,1,0,0\],\[0,1,0,1,0\],\[0,1,1,1,0\]\]

**输出：** 1

**解释：**

- 网格中包含三个由 0 组成的岛屿。
- 位于第 1 行、第 2 列的单个 0，其上方、下方、左侧和右侧都是 1，因此它是一个封闭岛屿，在图中以灰色表示。
- 由第 0 列的第 0 行至第 2 行，以及第 0 行、第 1 列组成的岛屿位于网格边界上，因此不是封闭岛屿。
- 由第 4 列的第 0 行至第 2 行，以及第 0 行、第 3 列组成的岛屿同样位于网格边界上，因此不是封闭岛屿。
- 共有一个封闭岛屿，因此答案为 1。

**示例 3：**

**输入：** grid = \[\[1,1,1,1,1,1,1\],\[1,0,0,0,0,0,1\],\[1,0,1,1,1,0,1\],\[1,0,1,0,1,0,1\],\[1,0,1,1,1,0,1\],\[1,0,0,0,0,0,1\],\[1,1,1,1,1,1,1\]\]

**输出：** 2

**解释：**

- 网格中包含两个由 0 组成的岛屿，其中一个位于另一个的内部。
- 外层岛屿是由第 1 行至第 5 行、第 1 列至第 5 列的 0 组成的环形区域。它被外围一圈 1 包围，因此是一个封闭岛屿。
- 内层岛屿是位于第 3 行、第 3 列的单个 0。它被内层一圈 1 包围，因此也是一个封闭岛屿。
- 两个岛屿都是封闭岛屿，因此答案为 2。

**提示：**

- `1 <= grid.length, grid[0].length <= 100`
- `0 <= grid[i][j] <= 1`

## English Statement

Given a 2D `grid` consists of `0s` (land) and `1s` (water). An *island* is a maximal 4-directionally connected group of `0s` and a *closed island* is an island **totally** (all left, top, right, bottom) surrounded by `1s.`

Return the number of *closed islands*.

**Example 1:**

![](https://assets.leetcode.com/uploads/2026/10/27/sample_3_1610.png)

**Input:** grid = \[\[1,1,1,1,1,1,1,0\],\[1,0,0,0,0,1,1,0\],\[1,0,1,0,1,1,1,0\],\[1,0,0,0,0,1,0,1\],\[1,1,1,1,1,1,1,0\]\]

**Output:** 2

**Explanation:**

- The grid contains four islands of 0s.
- The island spanning rows 1 to 3 and columns 1 to 4 is surrounded entirely by 1s. It also encloses the water cell at row 2, column 2. It is therefore closed.
- The single 0 at row 3, column 6 has 1s on all four sides, so it is also closed.
- The two remaining islands both lie in column 7, which is on the border of the grid, so neither of them is closed.
- Two islands are closed, shown in gray, so the answer is 2.

**Example 2:**

![](https://assets.leetcode.com/uploads/2026/10/27/sample_4_1610.png)

**Input:** grid = \[\[0,0,1,0,0\],\[0,1,0,1,0\],\[0,1,1,1,0\]\]

**Output:** 1

**Explanation:**

- The grid contains three islands of 0s.
- The single 0 at row 1, column 2 has 1s above it, below it, to its left and to its right, so it is closed. It is shown in gray.
- The island formed by rows 0 to 2 of column 0 together with row 0, column 1 lies on the border, so it is not closed.
- The island formed by rows 0 to 2 of column 4 together with row 0, column 3 also lies on the border, so it is not closed.
- One island is closed, so the answer is 1.

**Example 3:**

**Input:** grid = \[\[1,1,1,1,1,1,1\],\[1,0,0,0,0,0,1\],\[1,0,1,1,1,0,1\],\[1,0,1,0,1,0,1\],\[1,0,1,1,1,0,1\],\[1,0,0,0,0,0,1\],\[1,1,1,1,1,1,1\]\]

**Output:** 2

**Explanation:**

- The grid contains two islands of 0s, one nested inside the other.
- The outer island is the ring of 0s occupying rows 1 to 5 and columns 1 to 5. It is enclosed by the outer border of 1s, so it is closed.
- The inner island is the single 0 at row 3, column 3. It is enclosed by the inner ring of 1s, so it is also closed.
- Both islands are closed, so the answer is 2.

**Constraints:**

- `1 <= grid.length, grid[0].length <= 100`
- `0 <= grid[i][j] <=1`

## Hints

- Exclude connected group of 0s on the corners because they are not closed island.
- Return number of connected component of 0s on the grid.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def closedIsland(self, grid: list[list[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int closedIsland(vector<vector<int>>& grid) {
        
    }
};
```
