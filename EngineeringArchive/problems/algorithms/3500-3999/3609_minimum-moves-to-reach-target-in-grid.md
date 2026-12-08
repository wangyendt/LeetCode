---
id: "3609"
slug: "minimum-moves-to-reach-target-in-grid"
difficulty: "Hard"
category: "Algorithms"
tags: ["math"]
ac_rate: 33.14014752370917
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-moves-to-reach-target-in-grid/"
leetcode_com_url: "https://leetcode.com/problems/minimum-moves-to-reach-target-in-grid/"
---

# 3609. 到达目标点的最小移动次数 / Minimum Moves to Reach Target in Grid

## 中文题目

给你四个整数 `sx`、`sy`、`tx` 和 `ty`，表示在一个无限大的二维网格上的两个点 `(sx, sy)` 和 `(tx, ty)`。

你的起点是 `(sx, sy)`。

在任何位置 `(x, y)`，定义 `m = max(x, y)`。你可以执行以下两种操作之一：

- 移动到 `(x + m, y)`，或者
- 移动到 `(x, y + m)`。

返回到达 `(tx, ty)` 所需的 **最小** 移动次数。如果无法到达目标点，则返回 -1。

**示例 1：**

**输入：** sx = 1, sy = 2, tx = 5, ty = 4

**输出：** 2

**解释：**

最优路径如下：

- 移动 1：`max(1, 2) = 2`。增加 y 坐标 2，从 `(1, 2)` 移动到 `(1, 2 + 2) = (1, 4)`。
- 移动 2：`max(1, 4) = 4`。增加 x 坐标 4，从 `(1, 4)` 移动到 `(1 + 4, 4) = (5, 4)`。

因此，到达 `(5, 4)` 的最小移动次数是 2。

**示例 2：**

**输入：** sx = 0, sy = 1, tx = 2, ty = 3

**输出：** 3

**解释：**

最优路径如下：

- 移动 1：`max(0, 1) = 1`。增加 x 坐标 1，从 `(0, 1)` 移动到 `(0 + 1, 1) = (1, 1)`。
- 移动 2：`max(1, 1) = 1`。增加 x 坐标 1，从 `(1, 1)` 移动到 `(1 + 1, 1) = (2, 1)`。
- 移动 3：`max(2, 1) = 2`。增加 y 坐标 2，从 `(2, 1)` 移动到 `(2, 1 + 2) = (2, 3)`。

因此，到达 `(2, 3)` 的最小移动次数是 3。

**示例 3：**

**输入：** sx = 1, sy = 1, tx = 2, ty = 2

**输出：** -1

**解释：**

- 无法通过题中允许的移动方式从 `(1, 1)` 到达 `(2, 2)`。因此，答案是 -1。

**提示：**

- `0 <= sx <= tx <= 109`
- `0 <= sy <= ty <= 109`

## English Statement

You are given four integers `sx`, `sy`, `tx`, and `ty`, representing two points `(sx, sy)` and `(tx, ty)` on an infinitely large 2D grid.

You start at `(sx, sy)`.

At any point `(x, y)`, define `m = max(x, y)`. You can either:

- Move to `(x + m, y)`, or
- Move to `(x, y + m)`.

Return the **minimum** number of moves required to reach `(tx, ty)`. If it is impossible to reach the target, return -1.

**Example 1:**

**Input:** sx = 1, sy = 2, tx = 5, ty = 4

**Output:** 2

**Explanation:**

The optimal path is:

- Move 1: `max(1, 2) = 2`. Increase the y-coordinate by 2, moving from `(1, 2)` to `(1, 2 + 2) = (1, 4)`.
- Move 2: `max(1, 4) = 4`. Increase the x-coordinate by 4, moving from `(1, 4)` to `(1 + 4, 4) = (5, 4)`.

Thus, the minimum number of moves to reach `(5, 4)` is 2.

**Example 2:**

**Input:** sx = 0, sy = 1, tx = 2, ty = 3

**Output:** 3

**Explanation:**

The optimal path is:

- Move 1: `max(0, 1) = 1`. Increase the x-coordinate by 1, moving from `(0, 1)` to `(0 + 1, 1) = (1, 1)`.
- Move 2: `max(1, 1) = 1`. Increase the x-coordinate by 1, moving from `(1, 1)` to `(1 + 1, 1) = (2, 1)`.
- Move 3: `max(2, 1) = 2`. Increase the y-coordinate by 2, moving from `(2, 1)` to `(2, 1 + 2) = (2, 3)`.

Thus, the minimum number of moves to reach `(2, 3)` is 3.

**Example 3:**

**Input:** sx = 1, sy = 1, tx = 2, ty = 2

**Output:** -1

**Explanation:**

- It is impossible to reach `(2, 2)` from `(1, 1)` using the allowed moves. Thus, the answer is -1.

**Constraints:**

- `0 <= sx <= tx <= 109`
- `0 <= sy <= ty <= 109`

## Hints

- Work backwards from `(tx, ty)` to `(sx, sy)`, undoing one move at each step.
- If the larger coordinate >= 2 × (the smaller), undo by halving the larger; otherwise undo by subtracting the smaller from the larger.
- Count these undo-steps until you hit `(sx, sy)` (return the count), or return -1 if you drop below or get stuck.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minMoves(self, sx: int, sy: int, tx: int, ty: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minMoves(int sx, int sy, int tx, int ty) {
        
    }
};
```
