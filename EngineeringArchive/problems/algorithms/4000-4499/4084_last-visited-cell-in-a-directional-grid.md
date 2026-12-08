---
id: "4084"
slug: "last-visited-cell-in-a-directional-grid"
difficulty: "Medium"
category: "Algorithms"
tags: []
ac_rate: 69.78383458646617
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/last-visited-cell-in-a-directional-grid/"
leetcode_com_url: "https://leetcode.com/problems/last-visited-cell-in-a-directional-grid/"
---

# 4084. 有向网格中的最后访问单元格 / Last Visited Cell in a Directional Grid

## 中文题目

给你一个 `m x n` 的矩阵 `grid`，其中每个单元格包含以下字符之一：

- `'L'`：向左移动一格。
- `'R'`：向右移动一格。
- `'U'`：向上移动一格。
- `'D'`：向下移动一格。

你从单元格 `(0, 0)` 出发，并将其视为已访问。每一步都按照当前单元格中的字符指示，移动到对应的单元格。

如果下一步移动会离开网格，或者进入一个已经访问过的单元格，则移动过程 **结束** 。在这两种情况下，该次移动都 **不会** 执行。

返回一个整数数组 `[r, c]`，表示 **最后一个访问的单元格** 的 **行下标和列下标** 。下标从 **0** 开始。

**示例 1：**

**输入：** grid = \[\["R","D"\],\["U","L"\]\]

**输出：** \[1,0\]

**解释：**

- 从单元格 `(0, 0)` 出发，其中的字符为 `'R'`，因此向右移动到 `(0, 1)`。
- 在单元格 `(0, 1)` 中，字符为 `'D'`，因此向下移动到 `(1, 1)`。
- 在单元格 `(1, 1)` 中，字符为 `'L'`，因此向左移动到 `(1, 0)`。
- 在单元格 `(1, 0)` 中，字符为 `'U'`，表示应移动到 `(0, 0)`。但 `(0, 0)` 已经访问过，因此不会执行该次移动。
- 因此，移动过程结束于最后访问的单元格 `(1, 0)`，答案为 `[1, 0]`。

**示例 2：**

**输入：** grid = \[\["R","R","R"\]\]

**输出：** \[0,2\]

**解释：**

- 从单元格 `(0, 0)` 出发，其中的字符为 `'R'`，因此向右移动到 `(0, 1)`。
- 在单元格 `(0, 1)` 中，字符为 `'R'`，因此向右移动到 `(0, 2)`。
- 在单元格 `(0, 2)` 中，字符为 `'R'`，表示应移动到 `(0, 3)`。但 `(0, 3)` 位于网格之外，因此不会执行该次移动。
- 因此，移动过程结束于最后访问的单元格 `(0, 2)`，答案为 `[0, 2]`。

**提示：**

- `1 <= m == grid.length <= 105`
- `1 <= n == grid[i].length <= 105`
- `m * n <= 105`
- `grid[i][j]` 为 `'L'`、`'R'`、`'U'` 或 `'D'` 之一。

## English Statement

You are given an `m x n` matrix `grid` where each cell contains one of the following characters:

- `'L'`: move one cell left.
- `'R'`: move one cell right.
- `'U'`: move one cell up.
- `'D'`: move one cell down.

You start at cell `(0, 0)`, which is considered visited. At each step, move to the cell indicated by the character in your current cell.

The process **ends** if the indicated move would either leave the grid or enter a cell that has already been visited. In either case, the move is **not** made.

Return an integer array `[r, c]` representing the **row and column indices** of the **last visited cell**. The indices are **0-based**.

**Example 1:**

**Input:** grid = \[\["R","D"\],\["U","L"\]\]

**Output:** \[1,0\]

**Explanation:**

- Start at cell `(0, 0)`, which contains `'R'`, so move right to `(0, 1)`.
- At cell `(0, 1)`, the character is `'D'`, so move down to `(1, 1)`.
- At cell `(1, 1)`, the character is `'L'`, so move left to `(1, 0)`.
- At cell `(1, 0)`, the character is `'U'`, which indicates moving to `(0, 0)`. However, `(0, 0)` has already been visited, so this move is not made.
- Therefore, the process ends at the last visited cell `(1, 0)`, so the answer is `[1, 0]`.

**Example 2:**

**Input:** grid = \[\["R","R","R"\]\]

**Output:** \[0,2\]

**Explanation:**

- Start at cell `(0, 0)`, which contains `'R'`, so move right to `(0, 1)`.
- At cell `(0, 1)`, the character is `'R'`, so move right to `(0, 2)`.
- At cell `(0, 2)`, the character is `'R'`, which indicates moving to `(0, 3)`. However, `(0, 3)` is outside the grid, so this move is not made.
- Therefore, the process ends at the last visited cell `(0, 2)`, so the answer is `[0, 2]`.

**Constraints:**

- `1 <= m == grid.length <= 105`
- `1 <= n == grid[i].length <= 105`
- `m * n <= 105`
- `grid[i][j]` is one of `'L'`, `'R'`, `'U'`, or `'D'`.

## Hints

- Follow the directions while recording visited cells. You can use a separate visited array or mark cells in place after reading their directions.
- Calculate the next position before moving. If it is outside the grid or already visited, return the current position.

## Similar Questions

- [执行所有后缀指令](https://leetcode.cn/problems/execution-of-all-suffix-instructions-staying-in-a-grid/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def lastVisitedCell(self, grid: list[list[str]]) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> lastVisitedCell(vector<vector<char>>& grid) {
        
    }
};
```
