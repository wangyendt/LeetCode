---
id: "3001"
slug: "minimum-moves-to-capture-the-queen"
difficulty: "Medium"
category: "Algorithms"
tags: ["math","enumeration"]
ac_rate: 31.64115263394867
likes: 43
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-moves-to-capture-the-queen/"
leetcode_com_url: "https://leetcode.com/problems/minimum-moves-to-capture-the-queen/"
---

# 3001. 捕获黑皇后需要的最少移动次数 / Minimum Moves to Capture The Queen

## 中文题目

现有一个下标从 **1** 开始的 `8 x 8` 棋盘，上面有 `3` 枚棋子。

给你 `6` 个整数 `a` 、`b` 、`c` 、`d` 、`e` 和 `f` ，其中：

- `(a, b)` 表示白色车的位置。
- `(c, d)` 表示白色象的位置。
- `(e, f)` 表示黑皇后的位置。

假定你只能移动白色棋子，返回捕获黑皇后所需的**最少**移动次数。

**请注意**：

- 车可以向垂直或水平方向移动任意数量的格子，但不能跳过其他棋子。
- 象可以沿对角线方向移动任意数量的格子，但不能跳过其他棋子。
- 如果车或象能移向皇后所在的格子，则认为它们可以捕获皇后。
- 皇后不能移动。

**示例 1：**

![](https://assets.leetcode.com/uploads/2023/12/21/ex1.png)

```
输入：a = 1, b = 1, c = 8, d = 8, e = 2, f = 3
输出：2
解释：将白色车先移动到 (1, 3) ，然后移动到 (2, 3) 来捕获黑皇后，共需移动 2 次。
由于起始时没有任何棋子正在攻击黑皇后，要想捕获黑皇后，移动次数不可能少于 2 次。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2023/12/21/ex2.png)

```
输入：a = 5, b = 3, c = 3, d = 4, e = 5, f = 2
输出：1
解释：可以通过以下任一方式移动 1 次捕获黑皇后：
- 将白色车移动到 (5, 2) 。
- 将白色象移动到 (5, 2) 。
```

**提示：**

- `1 <= a, b, c, d, e, f <= 8`
- 两枚棋子不会同时出现在同一个格子上。

## English Statement

There is a **1-indexed** `8 x 8` chessboard containing `3` pieces.

You are given `6` integers `a`, `b`, `c`, `d`, `e`, and `f` where:

- `(a, b)` denotes the position of the white rook.
- `(c, d)` denotes the position of the white bishop.
- `(e, f)` denotes the position of the black queen.

Given that you can only move the white pieces, return *the **minimum** number of moves required to capture the black queen*.

**Note** that:

- Rooks can move any number of squares either vertically or horizontally, but cannot jump over other pieces.
- Bishops can move any number of squares diagonally, but cannot jump over other pieces.
- A rook or a bishop can capture the queen if it is located in a square that they can move to.
- The queen does not move.

**Example 1:**

![](https://assets.leetcode.com/uploads/2023/12/21/ex1.png)

```
Input: a = 1, b = 1, c = 8, d = 8, e = 2, f = 3
Output: 2
Explanation: We can capture the black queen in two moves by moving the white rook to (1, 3) then to (2, 3).
It is impossible to capture the black queen in less than two moves since it is not being attacked by any of the pieces at the beginning.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2023/12/21/ex2.png)

```
Input: a = 5, b = 3, c = 3, d = 4, e = 5, f = 2
Output: 1
Explanation: We can capture the black queen in a single move by doing one of the following: 
- Move the white rook to (5, 2).
- Move the white bishop to (5, 2).
```

**Constraints:**

- `1 <= a, b, c, d, e, f <= 8`
- No two pieces are on the same square.

## Hints

- The minimum number of moves can be either `1` or `2`.
- The answer will be `1` if the queen is on the path of the rook or bishop and none of them is in between.

## Similar Questions

- [可以被一步捕获的棋子数](https://leetcode.cn/problems/available-captures-for-rook/) (Easy)
- [可以攻击国王的皇后](https://leetcode.cn/problems/queens-that-can-attack-the-king/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minMovesToCaptureTheQueen(self, a: int, b: int, c: int, d: int, e: int, f: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minMovesToCaptureTheQueen(int a, int b, int c, int d, int e, int f) {
        
    }
};
```
