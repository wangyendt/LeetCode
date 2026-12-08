---
id: "782"
slug: "transform-to-chessboard"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","array","math","matrix"]
ac_rate: 62.56906880707265
likes: 223
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/transform-to-chessboard/"
leetcode_com_url: "https://leetcode.com/problems/transform-to-chessboard/"
---

# 782. 变为棋盘 / Transform to Chessboard

## 中文题目

一个 `n x n` 的二维网络 `board` 仅由 `0` 和 `1` 组成 。每次移动，你能交换任意两列或是两行的位置。

返回 *将这个矩阵变为 **“棋盘”** 所需的最小移动次数* 。如果不存在可行的变换，输出 `-1`。

**“棋盘”** 是指任意一格的上下左右四个方向的值均与本身不同的矩阵。

**示例 1:**

![](https://assets.leetcode.com/uploads/2021/06/29/chessboard1-grid.jpg)

```
输入: board = [[0,1,1,0],[0,1,1,0],[1,0,0,1],[1,0,0,1]]
输出: 2
解释:一种可行的变换方式如下，从左到右：
第一次移动交换了第一列和第二列。
第二次移动交换了第二行和第三行。
```

**示例 2:**

![](https://assets.leetcode.com/uploads/2021/06/29/chessboard2-grid.jpg)

```
输入: board = [[0, 1], [1, 0]]
输出: 0
解释: 注意左上角的格值为0时也是合法的棋盘，也是合法的棋盘.
```

**示例 3:**

![](https://assets.leetcode.com/uploads/2021/06/29/chessboard3-grid.jpg)

```
输入: board = [[1, 0], [1, 0]]
输出: -1
解释: 任意的变换都不能使这个输入变为合法的棋盘。
```

**提示：**

- `n == board.length`
- `n == board[i].length`
- `2 <= n <= 30`
- `board[i][j]` 将只包含 `0`或 `1`

## English Statement

You are given an `n x n` binary grid `board`. In each move, you can swap any two rows with each other, or any two columns with each other.

Return *the minimum number of moves to transform the board into a **chessboard board***. If the task is impossible, return `-1`.

A **chessboard board** is a board where no `0`'s and no `1`'s are 4-directionally adjacent.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/06/29/chessboard1-grid.jpg)

```
Input: board = [[0,1,1,0],[0,1,1,0],[1,0,0,1],[1,0,0,1]]
Output: 2
Explanation: One potential sequence of moves is shown.
The first move swaps the first and second column.
The second move swaps the second and third row.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2021/06/29/chessboard2-grid.jpg)

```
Input: board = [[0,1],[1,0]]
Output: 0
Explanation: Also note that the board with 0 in the top left corner, is also a valid chessboard.
```

**Example 3:**

![](https://assets.leetcode.com/uploads/2021/06/29/chessboard3-grid.jpg)

```
Input: board = [[1,0],[1,0]]
Output: -1
Explanation: No matter what sequence of moves you make, you cannot end with a valid chessboard.
```

**Constraints:**

- `n == board.length`
- `n == board[i].length`
- `2 <= n <= 30`
- `board[i][j]` is either `0` or `1`.

## Hints

_No hints available._

## Similar Questions

- [得到一个和平棋盘的最少步骤](https://leetcode.cn/problems/minimum-moves-to-get-a-peaceful-board/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def movesToChessboard(self, board: list[list[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int movesToChessboard(vector<vector<int>>& board) {
        
    }
};
```
