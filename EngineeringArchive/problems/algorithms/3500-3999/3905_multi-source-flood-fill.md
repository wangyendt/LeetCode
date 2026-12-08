---
id: "3905"
slug: "multi-source-flood-fill"
difficulty: "Medium"
category: "Algorithms"
tags: ["breadth-first-search","array","matrix"]
ac_rate: 55.190677966101696
likes: 10
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/multi-source-flood-fill/"
leetcode_com_url: "https://leetcode.com/problems/multi-source-flood-fill/"
---

# 3905. 多源图像渲染 / Multi Source Flood Fill

## 中文题目

给你两个整数 `n` 和 `m`，分别表示一个网格的行数和列数。

同时给你一个二维整数数组 `sources`，其中 `sources[i] = [ri, ci, colori]` 表示单元格 `(ri, ci)` 初始被涂上颜色 `colori`。所有其他单元格初始均未着色，用 0 表示。

在每一单位时间中，所有当前已着色的单元格都会将其颜色向上下左右四个方向扩散到所有相邻的 **未着色** 单元格。所有扩散同时发生。

如果 **多个** 颜色在同一时间步到达同一个未着色单元格，该单元格将采用具有 **最大** 值的颜色。

这个过程持续进行，直到没有更多的单元格可以被着色。

返回一个二维整数数组，表示网格的最终状态，其中每个单元格包含其最终的颜色。

**示例 1：**

**输入：** n = 3, m = 3, sources = \[\[0,0,1\],\[2,2,2\]\]

**输出：** \[\[1,1,2\],\[1,2,2\],\[2,2,2\]\]

**解释：**

每个时间步的网格如下：

![](https://assets.leetcode.com/uploads/2026/03/29/g50new.png)

在时间步 2，单元格 `(0, 2)`，`(1, 1)` 和 `(2, 0)` 同时被两种颜色到达，因此它们被分配颜色 2，因为它是其中的最大值。

**示例 2：**

**输入：** n = 3, m = 3, sources = \[\[0,1,3\],\[1,1,5\]\]

**输出：** \[\[3,3,3\],\[5,5,5\],\[5,5,5\]\]

**解释：**

每个时间步的网格如下：

![](https://assets.leetcode.com/uploads/2026/03/29/g51new.png)

**示例 3：**

**输入：** n = 2, m = 2, sources = \[\[1,1,5\]\]

**输出：** \[\[5,5\],\[5,5\]\]

**解释：**

每个时间步的网格如下：

![](https://assets.leetcode.com/uploads/2026/03/29/g52new.png)​​​​​​​

由于只有一个源，所有单元格都被分配相同的颜色。

**提示：**

- `1 <= n, m <= 105`
- `1 <= n * m <= 105`
- `1 <= sources.length <= n * m`
- `sources[i] = [ri, ci, colori]`
- `0 <= ri <= n - 1`
- `0 <= ci <= m - 1`
- `1 <= colori <= 106​​​​​​​`
- `sources` 中的所有 `(ri, ci​​​​​​​)` 互不相同。

## English Statement

You are given two integers `n` and `m` representing the number of rows and columns of a grid, respectively.

You are also given a 2D integer array `sources`, where `sources[i] = [ri, ci, color​​​​​​​i]` indicates that the cell `(ri, ci)` is initially colored with `colori`. All other cells are initially uncolored and represented as 0.

At each time step, every currently colored cell spreads its color to all adjacent **uncolored** cells in the four directions: up, down, left, and right. All spreads happen simultaneously.

If **multiple** colors reach the same uncolored cell at the same time step, the cell takes the color with the **maximum** value.

The process continues until no more cells can be colored.

Return a 2D integer array representing the final state of the grid, where each cell contains its final color.

**Example 1:**

**Input:** n = 3, m = 3, sources = \[\[0,0,1\],\[2,2,2\]\]

**Output:** \[\[1,1,2\],\[1,2,2\],\[2,2,2\]\]

**Explanation:**

The grid at each time step is as follows:

![](https://assets.leetcode.com/uploads/2026/03/29/g50new.png)​​​​​​​

At time step 2, cells `(0, 2)`, `(1, 1)`, and `(2, 0)` are reached by both colors, so they are assigned color 2 as it has the maximum value among them.

**Example 2:**

**Input:** n = 3, m = 3, sources = \[\[0,1,3\],\[1,1,5\]\]

**Output:** \[\[3,3,3\],\[5,5,5\],\[5,5,5\]\]

**Explanation:**

The grid at each time step is as follows:

![](https://assets.leetcode.com/uploads/2026/03/29/g51new.png)

**Example 3:**

**Input:** n = 2, m = 2, sources = \[\[1,1,5\]\]

**Output:** \[\[5,5\],\[5,5\]\]

**Explanation:**

The grid at each time step is as follows:

![](https://assets.leetcode.com/uploads/2026/03/29/g52new.png)​​​​​​​

Since there is only one source, all cells are assigned the same color.

**Constraints:**

- `1 <= n, m <= 105`
- `1 <= n * m <= 105`
- `1 <= sources.length <= n * m`
- `sources[i] = [ri, ci, colori]`
- `0 <= ri <= n - 1`
- `0 <= ci <= m - 1`
- `1 <= colori <= 106​​​​​​​`
- All `(ri, ci​​​​​​​)` in `sources` are distinct.

## Hints

- Multi-source BFS
- Initialize a queue with all colored cells
- Spread colors level by level to adjacent cells in `4` directions
- If multiple colors reach the same cell at the same time, assign the maximum color value

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def colorGrid(self, n: int, m: int, sources: list[list[int]]) -> list[list[int]]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<int>> colorGrid(int n, int m, vector<vector<int>>& sources) {
        
    }
};
```
