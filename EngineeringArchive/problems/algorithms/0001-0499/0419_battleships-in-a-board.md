---
id: "419"
slug: "battleships-in-a-board"
difficulty: "Medium"
category: "Algorithms"
tags: ["depth-first-search","array","matrix"]
ac_rate: 78.59723787752694
likes: 320
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/battleships-in-a-board/"
leetcode_com_url: "https://leetcode.com/problems/battleships-in-a-board/"
---

# 419. 棋盘上的战舰 / Battleships in a Board

## 中文题目

给你一个大小为 `m x n` 的矩阵 `board` 表示棋盘，其中，每个单元格可以是一艘战舰 `'X'` 或者是一个空位 `'.'` ，返回在棋盘 `board` 上放置的 **舰队** 的数量。

**舰队** 只能水平或者垂直放置在 `board` 上。换句话说，舰队只能按 `1 x k`（`1` 行，`k` 列）或 `k x 1`（`k` 行，`1` 列）的形状放置，其中 `k` 可以是任意大小。两个舰队之间至少有一个水平或垂直的空格分隔 （即没有相邻的舰队）。

**示例 1：**

![](https://pic.leetcode.cn/1719200420-KKnzye-image.png)

```
输入：board = [["X",".",".","X"],[".",".",".","X"],[".",".",".","X"]]
输出：2
```

**示例 2：**

```
输入：board = [["."]]
输出：0
```

**提示：**

- `m == board.length`
- `n == board[i].length`
- `1 <= m, n <= 200`
- `board[i][j]` 是 `'.'` 或 `'X'`

**进阶：**你可以实现一次扫描算法，并只使用 `O(1)` 额外空间，并且不修改 `board` 的值来解决这个问题吗？

## English Statement

You are given an `m x n` matrix `board` where each cell is part of a battleship `'X'` or empty `'.'`, return the number of the **battleships** on `board`.

**Battleships** can only be placed horizontally or vertically on `board`. In other words, they can only be made of the shape `1 x k` (`1` row, `k` columns) or `k x 1` (`k` rows, `1` column), where `k` can be of any size. At least one horizontal or vertical cell separates between two battleships (i.e., there are no adjacent battleships).

**Example 1:**

![](https://assets.leetcode.com/uploads/2024/06/21/image.png)

```
Input: board = [["X",".",".","X"],[".",".",".","X"],[".",".",".","X"]]
Output: 2
```

**Example 2:**

```
Input: board = [["."]]
Output: 0
```

**Constraints:**

- `m == board.length`
- `n == board[i].length`
- `1 <= m, n <= 200`
- `board[i][j]` is either `'.'` or `'X'`.

**Follow up:** Could you do it in one-pass, using only `O(1)` extra memory and without modifying the values `board`?

## Hints

_No hints available._

## Similar Questions

- [岛屿数量](https://leetcode.cn/problems/number-of-islands/) (Medium)
- [墙与门](https://leetcode.cn/problems/walls-and-gates/) (Medium)
- [岛屿的最大面积](https://leetcode.cn/problems/max-area-of-island/) (Medium)
- [腐烂的橘子](https://leetcode.cn/problems/rotting-oranges/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def countBattleships(self, board: list[list[str]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countBattleships(vector<vector<char>>& board) {
        
    }
};
```
