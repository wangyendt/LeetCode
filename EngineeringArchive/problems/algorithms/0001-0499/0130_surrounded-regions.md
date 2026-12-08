---
id: "130"
slug: "surrounded-regions"
difficulty: "Medium"
category: "Algorithms"
tags: ["depth-first-search","breadth-first-search","union-find","array","matrix"]
ac_rate: 47.763951257233025
likes: 1315
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/surrounded-regions/"
leetcode_com_url: "https://leetcode.com/problems/surrounded-regions/"
---

# 130. 被围绕的区域 / Surrounded Regions

## 中文题目

给你一个 `m x n` 的矩阵 `board` ，由若干字符 `'X'` 和 `'O'` 组成，**捕获** 所有 **被围绕的区域**：

- **连接：**一个单元格与水平或垂直方向上相邻的单元格连接。
- **区域：连接所有** `'O'` 的单元格来形成一个区域。
- **围绕：**如果一个区域中的所有 `'O'` 单元格都不在棋盘的边缘，则该区域被包围。这样的区域 **完全** 被 `'X'` 单元格包围。

通过 **原地** 将输入矩阵中的所有 `'O'` 替换为 `'X'` 来 **捕获被围绕的区域**。你不需要返回任何值。

**示例 1：**

**输入：**board = \[\['X','X','X','X'\],\['X','O','O','X'\],\['X','X','O','X'\],\['X','O','X','X'\]\]

**输出：**\[\['X','X','X','X'\],\['X','X','X','X'\],\['X','X','X','X'\],\['X','O','X','X'\]\]

**解释：**

![](https://pic.leetcode.cn/1718167191-XNjUTG-image.png)

在上图中，底部的区域没有被捕获，因为它在 board 的边缘并且不能被围绕。

**示例 2：**

**输入：**board = \[\['X'\]\]

**输出：**\[\['X'\]\]

**提示：**

- `m == board.length`
- `n == board[i].length`
- `1 <= m, n <= 200`
- `board[i][j]` 为 `'X'` 或 `'O'`

## English Statement

You are given an `m x n` matrix `board` containing **letters** `'X'` and `'O'`, **capture regions** that are **surrounded**:

- **Connect**: A cell is connected to adjacent cells horizontally or vertically.
- **Region**: To form a region **connect every** `'O'` cell.
- **Surround**: A region is surrounded if none of the `'O'` cells in that region are on the edge of the board. Such regions are **completely enclosed** by `'X'` cells.

To capture a **surrounded region**, replace all `'O'`s with `'X'`s **in-place** within the original board. You do not need to return anything.

**Example 1:**

**Input:** board = \[\["X","X","X","X"\],\["X","O","O","X"\],\["X","X","O","X"\],\["X","O","X","X"\]\]

**Output:** \[\["X","X","X","X"\],\["X","X","X","X"\],\["X","X","X","X"\],\["X","O","X","X"\]\]

**Explanation:**

![](https://assets.leetcode.com/uploads/2021/02/19/xogrid.jpg)

In the above diagram, the bottom region is not captured because it is on the edge of the board and cannot be surrounded.

**Example 2:**

**Input:** board = \[\["X"\]\]

**Output:** \[\["X"\]\]

**Constraints:**

- `m == board.length`
- `n == board[i].length`
- `1 <= m, n <= 200`
- `board[i][j]` is `'X'` or `'O'`.

## Hints

_No hints available._

## Similar Questions

- [岛屿数量](https://leetcode.cn/problems/number-of-islands/) (Medium)
- [墙与门](https://leetcode.cn/problems/walls-and-gates/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def solve(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    void solve(vector<vector<char>>& board) {
        
    }
};
```
