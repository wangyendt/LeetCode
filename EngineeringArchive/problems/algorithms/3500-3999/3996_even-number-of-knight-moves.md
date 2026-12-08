---
id: "3996"
slug: "even-number-of-knight-moves"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","math"]
ac_rate: 78.15217391304348
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/even-number-of-knight-moves/"
leetcode_com_url: "https://leetcode.com/problems/even-number-of-knight-moves/"
---

# 3996. 偶数次骑士移动 / Even Number of Knight Moves

## 中文题目

给你两个整数数组 `start` 和 `target`，每个数组的形式均为 `[x, y]`，表示标准 8 x 8 国际象棋棋盘上的一个格子。

如果骑士可以用 **偶数** 次移动从 `start` 到达 `target`，则返回 `true`；否则返回 `false`。

**注意：**骑士的一次合法移动是：沿一个方向移动两格，再沿与其垂直的方向移动一格。下图展示了骑士从一个格子出发时所有 8 种可能的移动方式。

![](https://assets.leetcode.com/uploads/2018/10/12/knight.png)

**示例 1：**

**输入：** start = \[1,1\], target = \[2,2\]

**输出：** true

**解释：**

一种可行的移动序列为 `(1, 1) -> (3, 2) -> (2, 4) -> (4, 3) -> (2, 2)`。

骑士经过 4 次移动到达目标位置，4 是偶数。因此答案为 `true`。

**示例 2：**

**输入：** start = \[4,5\], target = \[6,6\]

**输出：** false

**解释：**

骑士无法用偶数次移动从 `start = [4, 5]` 到达 `target = [6, 6]`。因此答案为 `false`。

**提示：**

- `start.length == target.length == 2`
- `0 <= start[i], target[i] <= 7`

## English Statement

You are given two integer arrays `start` and `target`, where each array is of the form `[x, y]` representing a cell on a standard 8 x 8 chessboard.

Return `true` if a knight can move from `start` to `target` in an **even** number of moves. Otherwise, return `false`.

**Note:** A valid knight move consists of moving two squares in one direction and one square perpendicular to it. The figure below illustrates all eight possible moves from a cell.

![](https://assets.leetcode.com/uploads/2018/10/12/knight.png)

**Example 1:**

**Input:** start = \[1,1\], target = \[2,2\]

**Output:** true

**Explanation:**

One possible sequence of moves is `(1, 1) -> (3, 2) -> (2, 4) -> (4, 3) -> (2, 2)`.

The knight reaches the target in 4 moves, which is even. Thus, the answer is `true`.

**Example 2:**

**Input:** start = \[4,5\], target = \[6,6\]

**Output:** false

**Explanation:**​​​​​​​

It is impossible to reach `target = [6, 6]` from `start = [4, 5]` in an even number of moves. Thus, the answer is `false`.

**Constraints:**

- `start.length == target.length == 2`
- `0 <= start[i], target[i] <= 7`

## Hints

- **1a (Chessboard Coloring).** Color the chessboard like a standard chessboard using the parity of `x + y`.
- **1b (Chessboard Coloring).** Every knight move changes the color of the current cell. Therefore, after an even number of moves, the knight must be on a cell of the same color as the starting cell.
- **1c (Chessboard Coloring).** Since every cell is reachable from every other cell on an `8 x 8` chessboard, return whether `(start[0] + start[1]) % 2 == (target[0] + target[1]) % 2`.
- **2a (BFS).** Treat each of the 64 cells as a node and connect two cells if a knight can move between them.
- **2b (BFS).** Run BFS while tracking both the current cell and the parity of the number of moves used.
- **2c (BFS).** Return `true` if `target` is reachable with even parity.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def canReach(self, start: list[int], target: list[int]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool canReach(vector<int>& start, vector<int>& target) {
        
    }
};
```
