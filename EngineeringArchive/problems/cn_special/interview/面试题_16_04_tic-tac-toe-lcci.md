---
id: "面试题 16.04"
slug: "tic-tac-toe-lcci"
difficulty: "Medium"
category: "LCCI"
tags: ["array","counting","matrix"]
ac_rate: 48.429625179399885
likes: 46
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/tic-tac-toe-lcci/"
leetcode_com_url: "https://leetcode.com/problems/tic-tac-toe-lcci/"
---

# 面试题 16.04. 井字游戏 / Tic-Tac-Toe LCCI

## 中文题目

设计一个算法，判断玩家是否赢了井字游戏。输入是一个 N x N 的数组棋盘，由字符" "，"X"和"O"组成，其中字符" "代表一个空位。

以下是井字游戏的规则：

- 玩家轮流将字符放入空位（" "）中。
- 第一个玩家总是放字符"O"，且第二个玩家总是放字符"X"。
- "X"和"O"只允许放置在空位中，不允许对已放有字符的位置进行填充。
- 当有N个相同（且非空）的字符填充任何行、列或对角线时，游戏结束，对应该字符的玩家获胜。
- 当所有位置非空时，也算为游戏结束。
- 如果游戏结束，玩家不允许再放置字符。

如果游戏存在获胜者，就返回该游戏的获胜者使用的字符（"X"或"O"）；如果游戏以平局结束，则返回 "Draw"；如果仍会有行动（游戏未结束），则返回 "Pending"。

**示例 1：**

```
输入： board = ["O X"," XO","X O"]
输出： "X"
```

**示例 2：**

```
输入： board = ["OOX","XXO","OXO"]
输出： "Draw"
解释： 没有玩家获胜且不存在空位
```

**示例 3：**

```
输入： board = ["OOX","XXO","OX "]
输出： "Pending"
解释： 没有玩家获胜且仍存在空位
```

**提示：**

- `1 <= board.length == board[i].length <= 100`
- 输入一定遵循井字棋规则

## English Statement

Design an algorithm to figure out if someone has won a game of tic-tac-toe. Input is a string array of size N x N, including characters " ", "X" and "O", where " " represents a empty grid.

The rules of tic-tac-toe are as follows:

- Players place characters into an empty grid(" ") in turn.
- The first player always place character "O", and the second one place "X".
- Players are only allowed to place characters in empty grid. Replacing a character is not allowed.
- If there is any row, column or diagonal filled with N same characters, the game ends. The player who place the last charater wins.
- When there is no empty grid, the game ends.
- If the game ends, players cannot place any character further.

If there is any winner, return the character that the winner used. If there's a draw, return "Draw". If the game doesn't end and there is no winner, return "Pending".

**Example 1:**

```
Input:  board = ["O X"," XO","X O"]
Output:  "X"
```

**Example 2:**

```
Input:  board = ["OOX","XXO","OXO"]
Output:  "Draw"
Explanation:  no player wins and no empty grid left
```

**Example 3:**

```
Input:  board = ["OOX","XXO","OX "]
Output:  "Pending"
Explanation:  no player wins but there is still a empty grid
```

**Note:**

- `1 <= board.length == board[i].length <= 100`
- Input follows the rules.

## Hints

- 如果多次调用hasWon，你的解决方案可能会发生什么变化？
- 如果你正在为N×N的大小进行计算，你的解决方案可能会发生什么变化？

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def tictactoe(self, board: List[str]) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string tictactoe(vector<string>& board) {
        
    }
};
```
