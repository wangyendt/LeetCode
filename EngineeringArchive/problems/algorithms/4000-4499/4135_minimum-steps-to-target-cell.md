---
id: "4135"
slug: "minimum-steps-to-target-cell"
difficulty: "Medium"
category: "Algorithms"
tags: []
ac_rate: 56.8340750158932
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-steps-to-target-cell/"
leetcode_com_url: "https://leetcode.com/problems/minimum-steps-to-target-cell/"
---

# 4135. 到达目标单元格的最少步数 / Minimum Steps to Target Cell

## 中文题目

给你一个大小为 `m × n` 的二维整数数组 `grid` 和一个长度为 2 的整数数组 `target`，其中 `target = [tr, tc]` 表示目标单元格。

每个单元格 `(r, c)` 都有四个方向：**上**、**下**、**左**和**右**。**开放方向**表示可以穿过单元格在该方向上的边，封闭方向则无法通行。这些方向由一个 4 位整数掩码 `grid[r][c]` 定义，其中置位表示对应方向开放：

| 位下标 | 值 | 方向 |
| --- | --- | --- |
| 0 | 1 | 上 |
| 1 | 2 | 右 |
| 2 | 4 | 下 |
| 3 | 8 | 左 |

你可以沿开放方向从一个单元格移动到相邻单元格。对于任意两个相邻单元格，它们的公共边在两个单元格中要么都开放，要么都封闭。

你只能从具有朝向网格外部的开放方向的边界单元格进入网格。进入网格或在相邻单元格之间移动一次，均计为 1 步。

返回到达单元格 `target` 所需的 **最少** 步数。如果无法到达，则返回 -1。

**示例 1：**

![](https://assets.leetcode.com/uploads/2026/12/03/4803_1_fix3.png)​​​​​​​

**输入：** grid = \[\[3,12,0\],\[0,3,8\]\], target = \[1,2\]

**输出：** 4

**解释：**

路径上相关单元格的开放方向如下：

- `grid[0][0] = 3 (0011)` → 上、右。由于第 0 行位于网格的上边界，向上的开放方向朝向网格外部，因此可以从这里进入。
- `grid[0][1] = 12 (1100)` → 下、左。
- `grid[1][1] = 3 (0011)` → 上、右。
- `grid[1][2] = 8 (1000)` → 左。

到达 `target = [1, 2]` 的最优路径如下：

1. 从网格外部穿过单元格 `(0, 0)` 开放的上边进入该单元格（1 步）。
2. 向右移动到单元格 `(0, 1)`（1 步）。
3. 向下移动到单元格 `(1, 1)`（1 步）。
4. 向右移动到单元格 `(1, 2)`（1 步）。

因此，答案为 4。

**示例 2：**

![](https://assets.leetcode.com/uploads/2026/12/03/4803_2_fix.png)​​​​​​​

**输入：** grid = \[\[6,12\],\[3,9\]\], target = \[1,1\]

**输出：** -1

**解释：**

各单元格的开放方向如下：

- `grid[0][0] = 6 (0110)` → 右、下。
- `grid[0][1] = 12 (1100)` → 下、左。
- `grid[1][0] = 3 (0011)` → 上、右。
- `grid[1][1] = 9 (1001)` → 上、左。

所有开放方向都通向相邻单元格，没有任何开放方向朝向网格外部。由于没有合法的入口，无法到达目标单元格。

**示例 3：**

**输入：** grid = \[\[1\]\], target = \[0,0\]

**输出：** 1

**解释：**

单元格 `(0, 0)` 的值为 1（向上开放）。由于第 0 行位于网格的上边界，这个方向朝向网格外部。直接进入该单元格，只需 1 步即可到达目标。

**提示：**

- `1 <= m == grid.length, n == grid[i].length <= 1000`
- `1 <= m * n <= 105`
- `0 <= grid[r][c] <= 15`
- `target = [tr, tc]`
- `0 <= tr < m`
- `0 <= tc < n`
- 对于任意两个相邻单元格，它们的公共边在两个单元格中要么都开放，要么都封闭。

## English Statement

You are given a 2D integer array `grid` of size `m × n` and an integer array `target` of length 2, where `target = [tr, tc]` represents the target cell.

Each cell `(r, c)` has four directions: **Up**, **Down**, **Left**, and **Right**. An **open direction** indicates a side of the cell through which movement is allowed, while a closed direction prevents movement. These directions are defined by a 4-bit integer mask `grid[r][c]`, where a set bit indicates that the direction is open:

| Bit Position | Value | Direction |
| --- | --- | --- |
| 0 | 1 | Up |
| 1 | 2 | Right |
| 2 | 4 | Down |
| 3 | 8 | Left |

You can move from a cell to an adjacent cell through an open direction. For any two adjacent cells, their shared side is either open in both cells or closed in both cells.

You can enter the grid only through a boundary cell that has an open direction pointing outside the grid. Entering the grid or moving between adjacent cells costs 1 step.

Return the **minimum** number of steps required to reach cell `target`, or -1 if it cannot be reached.

**Example 1:**

![](https://assets.leetcode.com/uploads/2026/12/03/4803_1_fix3.png)​​​​​​​

**Input:** grid = \[\[3,12,0\],\[0,3,8\]\], target = \[1,2\]

**Output:** 4

**Explanation:**

The open directions for relevant cells along the path are:

- `grid[0][0] = 3 (0011)` → Up, Right. Because row 0 is the top boundary, the Up direction points outside the grid, allowing an entrance here.
- `grid[0][1] = 12 (1100)` → Down, Left.
- `grid[1][1] = 3 (0011)` → Up, Right.
- `grid[1][2] = 8 (1000)` → Left.

The optimal path to reach `target = [1, 2]` is:

1. Enter cell `(0, 0)` from outside through its Up opening (1 step).
2. Move Right to cell `(0, 1)` (1 step).
3. Move Down to cell `(1, 1)` (1 step).
4. Move Right to cell `(1, 2)` (1 step).

Thus, the answer is 4.

**Example 2:**

![](https://assets.leetcode.com/uploads/2026/12/03/4803_2_fix.png)​​​​​​​

**Input:** grid = \[\[6,12\],\[3,9\]\], target = \[1,1\]

**Output:** -1

**Explanation:**

The open directions for each cell are:

- `grid[0][0] = 6 (0110)` → Right, Down.
- `grid[0][1] = 12 (1100)` → Down, Left.
- `grid[1][0] = 3 (0011)` → Up, Right.
- `grid[1][1] = 9 (1001)` → Up, Left.

All open directions connect adjacent cells, and none point outside the grid. With no valid entrance, the target cell cannot be reached.

**Example 3:**

**Input:** grid = \[\[1\]\], target = \[0,0\]

**Output:** 1

**Explanation:**

Cell `(0, 0)` has value 1 (Up direction). Because row 0 is the top boundary, this direction points outside the grid. Entering directly into this cell reaches the target in 1 step.

**Constraints:**

- `1 <= m == grid.length, n == grid[i].length <= 1000`
- `1 <= m * n <= 105`
- `0 <= grid[r][c] <= 15`
- `target = [tr, tc]`
- `0 <= tr < m`
- `0 <= tc < n`
- For any two adjacent cells, their shared side is either open in both cells or closed in both cells.

## Hints

- All connections between adjacent cells are bidirectional with weight equals to 1. Reverse the journey: start at target and find the shortest path outside the grid. (We could also run multi-source BFS)
- Run BFS from target with distance 0, following the open directions indicated by each cell's bitmask.
- When an open direction leads outside the grid, return the current distance plus 1. If BFS finishes without finding one, return -1.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minStepsToTarget(self, grid: list[list[int]], target: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minStepsToTarget(vector<vector<int>>& grid, vector<int>& target) {
        
    }
};
```
