---
id: "3276"
slug: "select-cells-in-grid-with-maximum-score"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","array","dynamic-programming","bitmask","matrix"]
ac_rate: 28.49490758204451
likes: 21
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/select-cells-in-grid-with-maximum-score/"
leetcode_com_url: "https://leetcode.com/problems/select-cells-in-grid-with-maximum-score/"
---

# 3276. 选择矩阵中单元格的最大得分 / Select Cells in Grid With Maximum Score

## 中文题目

给你一个由正整数构成的二维矩阵 `grid`。

你需要从矩阵中选择 **一个或多个** 单元格，选中的单元格应满足以下条件：

- 所选单元格中的任意两个单元格都不会处于矩阵的 **同一行**。
- 所选单元格的值 **互不相同**。

你的得分为所选单元格值的**总和**。

返回你能获得的 **最大** 得分。

**示例 1：**

**输入：** grid = \[\[1,2,3\],\[4,3,2\],\[1,1,1\]\]

**输出：** 8

**解释：**

![](https://assets.leetcode.com/uploads/2024/07/29/grid1drawio.png)

选择上图中用彩色标记的单元格，对应的值分别为 1、3 和 4 。

**示例 2：**

**输入：** grid = \[\[8,7,6\],\[8,3,2\]\]

**输出：** 15

**解释：**

![](https://assets.leetcode.com/uploads/2024/07/29/grid8_8drawio.png)

选择上图中用彩色标记的单元格，对应的值分别为 7 和 8 。

**提示：**

- `1 <= grid.length, grid[i].length <= 10`
- `1 <= grid[i][j] <= 100`

## English Statement

You are given a 2D matrix `grid` consisting of positive integers.

You have to select *one or more* cells from the matrix such that the following conditions are satisfied:

- No two selected cells are in the **same** row of the matrix.
- The values in the set of selected cells are **unique**.

Your score will be the **sum** of the values of the selected cells.

Return the **maximum** score you can achieve.

**Example 1:**

**Input:** grid = \[\[1,2,3\],\[4,3,2\],\[1,1,1\]\]

**Output:** 8

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/07/29/grid1drawio.png)

We can select the cells with values 1, 3, and 4 that are colored above.

**Example 2:**

**Input:** grid = \[\[8,7,6\],\[8,3,2\]\]

**Output:** 15

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/07/29/grid8_8drawio.png)

We can select the cells with values 7 and 8 that are colored above.

**Constraints:**

- `1 <= grid.length, grid[i].length <= 10`
- `1 <= grid[i][j] <= 100`

## Hints

- Sort all the cells in the grid by their values and keep track of their original positions.
- Try dynamic programming with the following states: the current cell that we might select and a bitmask representing all the rows from which we have already selected a cell so far.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxScore(self, grid: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxScore(vector<vector<int>>& grid) {
        
    }
};
```
