---
id: "4061"
slug: "minimum-queen-moves-to-reach-target"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","math"]
ac_rate: 60.10514018691589
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-queen-moves-to-reach-target/"
leetcode_com_url: "https://leetcode.com/problems/minimum-queen-moves-to-reach-target/"
---

# 4061. 皇后到达目标格子的最少移动步数 / Minimum Queen Moves to Reach Target

## 中文题目

一个 `8 x 8` 的空棋盘，其行和列的**下标从 1 开始**。

给你一个数组 `source = [sr, sc]` 表示 **皇后** 的初始位置，以及一个数组 `target = [tr, tc]` 表示目标位置。

在一步移动中，皇后可以在棋盘范围内，沿着单条 **行** 、 **列** 或 **对角线** 移动一个或多个方格。

返回皇后移动到 **恰好** 落在 `target` 位置所需的 **最小** 移动次数。

**示例 1：**

**输入：** source = \[8,1\], target = \[1,8\]

**输出：** 1

**解释：**

**![](https://assets.leetcode.com/uploads/2026/08/31/111.png)**

单次对角线移动即可让皇后直接从 `(8, 1)` 移动到 `(1, 8)`。

**示例 2：**

**输入：** source = \[4,2\], target = \[1,3\]

**输出：** 2

**解释：**

![](https://assets.leetcode.com/uploads/2026/09/14/1e602ed4-c525-4be4-a6a9-6804cb7d2a55.png)​​​​​​​

皇后先从 `(4, 2)` 移动到 `(4, 3)`，然后从 `(4, 3)` 移动到 `(1, 3)`，共用 2 步移动到达目标位置。

**示例 3：**

**输入：** source = \[1,1\], target = \[1,1\]

**输出：** 0

**解释：**

皇后已经处于目标位置，因此不需要任何移动。

**提示：**​​​​​​​

- `source == [sr, sc]`
- `target == [tr, tc]`
- `1 <= sr, sc, tr, tc <= 8`

## English Statement

There is an `8 x 8` empty chessboard with **1-indexed** rows and columns.

You are given an array `source = [sr, sc]` representing the starting position of a **queen**, and an array `target = [tr, tc]` representing the target position.

In one move, the queen travels one or more squares along a single **row**, **column**, or **diagonal**, staying within the board.

Return the **minimum** number of moves for the queen to land **exactly** on `target`.

**Example 1:**

**Input:** source = \[8,1\], target = \[1,8\]

**Output:** 1

**Explanation:**

**​​​​​​​![](https://assets.leetcode.com/uploads/2026/08/31/111.png)​​​​​​​**

A single diagonal move takes the queen straight from `(8, 1)` to `(1, 8)`.

**Example 2:**

**Input:** source = \[4,2\], target = \[1,3\]

**Output:** 2

**Explanation:**

![](https://assets.leetcode.com/uploads/2026/09/14/1e602ed4-c525-4be4-a6a9-6804cb7d2a55.png)​​​​​​​

The queen moves from `(4, 2)` to `(4, 3)`, then from `(4, 3)` to `(1, 3)`, reaching the target in 2 moves.

**Example 3:**

**Input:** source = \[1,1\], target = \[1,1\]

**Output:** 0

**Explanation:**

The queen is already at the target position, so no moves are needed.

**Constraints:**​​​​​​​

- `source == [sr, sc]`
- `target == [tr, tc]`
- `1 <= sr, sc, tr, tc <= 8`

## Hints

- First check whether `source` and `target` are the same square.
- Otherwise, one move is sufficient if the squares share a row, column, or diagonal. Any other target can be reached in two moves.

## Similar Questions

- [象到达目标格子的最少移动步数](https://leetcode.cn/problems/minimum-bishop-moves-to-reach-target/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minQueenMoves(self, source: list[int], target: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minQueenMoves(vector<int>& source, vector<int>& target) {
        
    }
};
```
