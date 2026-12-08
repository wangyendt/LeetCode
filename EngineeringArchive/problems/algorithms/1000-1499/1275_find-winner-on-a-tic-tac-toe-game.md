---
id: "1275"
slug: "find-winner-on-a-tic-tac-toe-game"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","matrix","simulation"]
ac_rate: 53.557916401828145
likes: 166
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/find-winner-on-a-tic-tac-toe-game/"
leetcode_com_url: "https://leetcode.com/problems/find-winner-on-a-tic-tac-toe-game/"
---

# 1275. 找出井字棋的获胜者 / Find Winner on a Tic Tac Toe Game

## 中文题目

**井字棋** 是由两个玩家 `A` 和 `B` 在 `3 x 3` 的棋盘上进行的游戏。井字棋游戏的规则如下：

- 玩家轮流将棋子放在空方格 (`' '`) 上。
- 第一个玩家 `A` 总是用 `'X'` 作为棋子，而第二个玩家 `B` 总是用 `'O'` 作为棋子。
- `'X'` 和 `'O'` 只能放在空方格中，而不能放在已经被占用的方格上。
- 只要有 **3** 个相同的（非空）棋子排成一条直线（行、列、对角线）时，游戏结束。
- 如果所有方块都放满棋子（不为空），游戏也会结束。
- 游戏结束后，棋子无法再进行任何移动。

给你一个数组 `moves`，其中 `moves[i] = [rowi, coli]` 表示第 `i` 次移动在 `grid[rowi][coli]`。如果游戏存在获胜者（`A` 或 `B`），就返回该游戏的获胜者；如果游戏以平局结束，则返回 `"Draw"`；如果仍会有行动（游戏未结束），则返回 `"Pending"`。

你可以假设 `moves` 都 **有效**（遵循 **井字棋** 规则），网格最初是空的，`A` 将先行动。

**示例 1：**

![](https://assets.leetcode.com/uploads/2021/09/22/xo1-grid.jpg)

```
输入：moves = [[0,0],[2,0],[1,1],[2,1],[2,2]]
输出："A"
解释："A" 获胜，他总是先走。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2021/09/22/xo2-grid.jpg)

```
输入：moves = [[0,0],[1,1],[0,1],[0,2],[1,0],[2,0]]
输出："B"
解释："B" 获胜。
```

**示例 3：**

![](https://assets.leetcode.com/uploads/2021/09/22/xo3-grid.jpg)

```
输入：moves = [[0,0],[1,1],[2,0],[1,0],[1,2],[2,1],[0,1],[0,2],[2,2]]
输出："Draw"
解释：由于没有办法再行动，游戏以平局结束。
```

**提示：**

- `1 <= moves.length <= 9`
- `moves[i].length == 2`
- `0 <= moves[i][j] <= 2`
- `moves` 里没有重复的元素。
- `moves` 遵循井字棋的规则。

## English Statement

**Tic-tac-toe** is played by two players `A` and `B` on a `3 x 3` grid. The rules of Tic-Tac-Toe are:

- Players take turns placing characters into empty squares `' '`.
- The first player `A` always places `'X'` characters, while the second player `B` always places `'O'` characters.
- `'X'` and `'O'` characters are always placed into empty squares, never on filled ones.
- The game ends when there are **three** of the same (non-empty) character filling any row, column, or diagonal.
- The game also ends if all squares are non-empty.
- No more moves can be played if the game is over.

Given a 2D integer array `moves` where `moves[i] = [rowi, coli]` indicates that the `ith` move will be played on `grid[rowi][coli]`. return *the winner of the game if it exists* (`A` or `B`). In case the game ends in a draw return `"Draw"`. If there are still movements to play return `"Pending"`.

You can assume that `moves` is valid (i.e., it follows the rules of **Tic-Tac-Toe**), the grid is initially empty, and `A` will play first.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/09/22/xo1-grid.jpg)

```
Input: moves = [[0,0],[2,0],[1,1],[2,1],[2,2]]
Output: "A"
Explanation: A wins, they always play first.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2021/09/22/xo2-grid.jpg)

```
Input: moves = [[0,0],[1,1],[0,1],[0,2],[1,0],[2,0]]
Output: "B"
Explanation: B wins.
```

**Example 3:**

![](https://assets.leetcode.com/uploads/2021/09/22/xo3-grid.jpg)

```
Input: moves = [[0,0],[1,1],[2,0],[1,0],[1,2],[2,1],[0,1],[0,2],[2,2]]
Output: "Draw"
Explanation: The game ends in a draw since there are no moves to make.
```

**Constraints:**

- `1 <= moves.length <= 9`
- `moves[i].length == 2`
- `0 <= rowi, coli <= 2`
- There are no repeated elements on `moves`.
- `moves` follow the rules of tic tac toe.

## Hints

- It's straightforward to check if A or B won or not, check for each row/column/diag if all the three are the same.
- Then if no one wins, the game is a draw iff the board is full, i.e. moves.length = 9 otherwise is pending.

## Similar Questions

- [根据规则将箱子分类](https://leetcode.cn/problems/categorize-box-according-to-criteria/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def tictactoe(self, moves: list[list[int]]) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string tictactoe(vector<vector<int>>& moves) {
        
    }
};
```
