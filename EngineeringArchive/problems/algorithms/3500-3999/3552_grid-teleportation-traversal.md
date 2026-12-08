---
id: "3552"
slug: "grid-teleportation-traversal"
difficulty: "Medium"
category: "Algorithms"
tags: ["breadth-first-search","array","hash-table","matrix"]
ac_rate: 29.326753612971448
likes: 11
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/grid-teleportation-traversal/"
leetcode_com_url: "https://leetcode.com/problems/grid-teleportation-traversal/"
---

# 3552. 网格传送门旅游 / Grid Teleportation Traversal

## 中文题目

给你一个大小为 `m x n` 的二维字符网格 `matrix`，用字符串数组表示，其中 `matrix[i][j]` 表示第 `i` 行和第 `j` 列处的单元格。每个单元格可以是以下几种字符之一：

- `'.'` 表示一个空单元格。
- `'#'` 表示一个障碍物。
- 一个大写字母（`'A'` 到 `'Z'`）表示一个传送门。

你从左上角单元格 `(0, 0)` 出发，目标是到达右下角单元格 `(m - 1, n - 1)`。你可以从当前位置移动到相邻的单元格（上、下、左、右），移动后的单元格必须在网格边界内且不是障碍物**。**

如果你踏入一个包含传送门字母的单元格，并且你之前没有使用过该传送门字母，你可以立即传送到网格中另一个具有相同字母的单元格。这次传送不计入移动次数，但每个字母对应的传送门在旅程中 **最多** 只能使用一次。

返回到达右下角单元格所需的 **最少** 移动次数。如果无法到达目的地，则返回 `-1`。

**示例 1：**

**输入：** matrix = \["A..",".A.","..."\]

**输出：** 2

**解释：**

![](https://assets.leetcode.com/uploads/2025/03/15/example04140.png)

- 在第一次移动之前，从 `(0, 0)` 传送到 `(1, 1)`。
- 第一次移动，从 `(1, 1)` 移动到 `(1, 2)`。
- 第二次移动，从 `(1, 2)` 移动到 `(2, 2)`。

**示例 2：**

**输入：** matrix = \[".#...",".#.#.",".#.#.","...#."\]

**输出：** 13

**解释：**

![](https://assets.leetcode.com/uploads/2025/03/15/ezgifcom-animated-gif-maker.gif)

**提示：**

- `1 <= m == matrix.length <= 103`
- `1 <= n == matrix[i].length <= 103`
- `matrix[i][j]` 是 `'#'`、`'.'` 或一个大写英文字母。
- `matrix[0][0]` 不是障碍物。

## English Statement

You are given a 2D character grid `matrix` of size `m x n`, represented as an array of strings, where `matrix[i][j]` represents the cell at the intersection of the `ith` row and `jth` column. Each cell is one of the following:

- `'.'` representing an empty cell.
- `'#'` representing an obstacle.
- An uppercase letter (`'A'`-`'Z'`) representing a teleportation portal.

You start at the top-left cell `(0, 0)`, and your goal is to reach the bottom-right cell `(m - 1, n - 1)`. You can move from the current cell to any adjacent cell (up, down, left, right) as long as the destination cell is within the grid bounds and is not an obstacle**.**

If you step on a cell containing a portal letter and you haven't used that portal letter before, you may instantly teleport to any other cell in the grid with the same letter. This teleportation does not count as a move, but each portal letter can be used **at most** once during your journey.

Return the **minimum** number of moves required to reach the bottom-right cell. If it is not possible to reach the destination, return `-1`.

**Example 1:**

**Input:** matrix = \["A..",".A.","..."\]

**Output:** 2

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/03/15/example04140.png)

- Before the first move, teleport from `(0, 0)` to `(1, 1)`.
- In the first move, move from `(1, 1)` to `(1, 2)`.
- In the second move, move from `(1, 2)` to `(2, 2)`.

**Example 2:**

**Input:** matrix = \[".#...",".#.#.",".#.#.","...#."\]

**Output:** 13

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/03/15/ezgifcom-animated-gif-maker.gif)

**Constraints:**

- `1 <= m == matrix.length <= 103`
- `1 <= n == matrix[i].length <= 103`
- `matrix[i][j]` is either `'#'`, `'.'`, or an uppercase English letter.
- `matrix[0][0]` is not an obstacle.

## Hints

- Treat all portals with the same letter as connected-like one big super-node.
- Each portal letter is used at most once, but that doesn't affect correctness since we visit each cell only once in the shortest path.
- Use Breadth-First Search to find the minimum number of moves.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minMoves(self, matrix: List[str]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minMoves(vector<string>& matrix) {
        
    }
};
```
