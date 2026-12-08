---
id: "999"
slug: "available-captures-for-rook"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","matrix","simulation"]
ac_rate: 72.90257883539088
likes: 138
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/available-captures-for-rook/"
leetcode_com_url: "https://leetcode.com/problems/available-captures-for-rook/"
---

# 999. 可以被一步捕获的棋子数 / Available Captures for Rook

## 中文题目

给定一个 `8 x 8` 的棋盘，**只有一个** 白色的车，用字符 `'R'` 表示。棋盘上还可能存在白色的象 `'B'` 以及黑色的卒 `'p'`。空方块用字符 `'.'` 表示。

车可以按水平或竖直方向（上，下，左，右）移动任意个方格直到它遇到另一个棋子或棋盘的边界。如果它能够在一次移动中移动到棋子的方格，则能够 **吃掉** 棋子。

注意：车不能穿过其它棋子，比如象和卒。这意味着如果有其它棋子挡住了路径，车就不能够吃掉棋子。

返回白车 **攻击** 范围内 **兵的数量**。

**示例 1：**

![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2019/02/23/1253_example_1_improved.PNG)

```
输入：[[".",".",".",".",".",".",".","."],[".",".",".","p",".",".",".","."],[".",".",".","R",".",".",".","p"],[".",".",".",".",".",".",".","."],[".",".",".",".",".",".",".","."],[".",".",".","p",".",".",".","."],[".",".",".",".",".",".",".","."],[".",".",".",".",".",".",".","."]]
输出：3
解释：
在本例中，车能够吃掉所有的卒。
```

**示例 2：**

![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2019/02/23/1253_example_2_improved.PNG)

```
输入：[[".",".",".",".",".",".",".","."],[".","p","p","p","p","p",".","."],[".","p","p","B","p","p",".","."],[".","p","B","R","B","p",".","."],[".","p","p","B","p","p",".","."],[".","p","p","p","p","p",".","."],[".",".",".",".",".",".",".","."],[".",".",".",".",".",".",".","."]]
输出：0
解释：
象阻止了车吃掉任何卒。
```

**示例 3：**

![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2019/02/23/1253_example_3_improved.PNG)

```
输入：[[".",".",".",".",".",".",".","."],[".",".",".","p",".",".",".","."],[".",".",".","p",".",".",".","."],["p","p",".","R",".","p","B","."],[".",".",".",".",".",".",".","."],[".",".",".","B",".",".",".","."],[".",".",".","p",".",".",".","."],[".",".",".",".",".",".",".","."]]
输出：3
解释： 
车可以吃掉位置 b5，d6 和 f5 的卒。
```

**提示：**

1. `board.length == 8`
2. `board[i].length == 8`
3. `board[i][j]` 可以是 `'R'`，`'.'`，`'B'` 或 `'p'`
4. 只有一个格子上存在 `board[i][j] == 'R'`

## English Statement

You are given an `8 x 8` **matrix** representing a chessboard. There is **exactly one** white rook represented by `'R'`, some number of white bishops `'B'`, and some number of black pawns `'p'`. Empty squares are represented by `'.'`.

A rook can move any number of squares horizontally or vertically (up, down, left, right) until it reaches another piece *or* the edge of the board. A rook is **attacking** a pawn if it can move to the pawn's square in one move.

Note: A rook cannot move through other pieces, such as bishops or pawns. This means a rook cannot attack a pawn if there is another piece blocking the path.

Return the **number of pawns** the white rook is **attacking**.

**Example 1:**

![](https://assets.leetcode.com/uploads/2019/02/20/1253_example_1_improved.PNG)

**Input:** board = \[\[".",".",".",".",".",".",".","."\],\[".",".",".","p",".",".",".","."\],\[".",".",".","R",".",".",".","p"\],\[".",".",".",".",".",".",".","."\],\[".",".",".",".",".",".",".","."\],\[".",".",".","p",".",".",".","."\],\[".",".",".",".",".",".",".","."\],\[".",".",".",".",".",".",".","."\]\]

**Output:** 3

**Explanation:**

In this example, the rook is attacking all the pawns.

**Example 2:**

![](https://assets.leetcode.com/uploads/2019/02/19/1253_example_2_improved.PNG)

**Input:** board = \[\[".",".",".",".",".",".","."\],\[".","p","p","p","p","p",".","."\],\[".","p","p","B","p","p",".","."\],\[".","p","B","R","B","p",".","."\],\[".","p","p","B","p","p",".","."\],\[".","p","p","p","p","p",".","."\],\[".",".",".",".",".",".",".","."\],\[".",".",".",".",".",".",".","."\]\]

**Output:** 0

**Explanation:**

The bishops are blocking the rook from attacking any of the pawns.

**Example 3:**

![](https://assets.leetcode.com/uploads/2019/02/20/1253_example_3_improved.PNG)

**Input:** board = \[\[".",".",".",".",".",".",".","."\],\[".",".",".","p",".",".",".","."\],\[".",".",".","p",".",".",".","."\],\["p","p",".","R",".","p","B","."\],\[".",".",".",".",".",".",".","."\],\[".",".",".","B",".",".",".","."\],\[".",".",".","p",".",".",".","."\],\[".",".",".",".",".",".",".","."\]\]

**Output:** 3

**Explanation:**

The rook is attacking the pawns at positions b5, d6, and f5.

**Constraints:**

- `board.length == 8`
- `board[i].length == 8`
- `board[i][j]` is either `'R'`, `'.'`, `'B'`, or `'p'`
- There is exactly one cell with `board[i][j] == 'R'`

## Hints

_No hints available._

## Similar Questions

- [统计网格图中没有被保卫的格子数](https://leetcode.cn/problems/count-unguarded-cells-in-the-grid/) (Medium)
- [捕获黑皇后需要的最少移动次数](https://leetcode.cn/problems/minimum-moves-to-capture-the-queen/) (Medium)
- [放三个车的价值之和最大 II](https://leetcode.cn/problems/maximum-value-sum-by-placing-three-rooks-ii/) (Hard)
- [放三个车的价值之和最大 I](https://leetcode.cn/problems/maximum-value-sum-by-placing-three-rooks-i/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def numRookCaptures(self, board: List[List[str]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numRookCaptures(vector<vector<char>>& board) {
        
    }
};
```
