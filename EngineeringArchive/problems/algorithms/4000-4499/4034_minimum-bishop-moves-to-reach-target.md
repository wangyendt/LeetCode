---
id: "4034"
slug: "minimum-bishop-moves-to-reach-target"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","math"]
ac_rate: 70.30053034767236
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-bishop-moves-to-reach-target/"
leetcode_com_url: "https://leetcode.com/problems/minimum-bishop-moves-to-reach-target/"
---

# 4034. 象到达目标格子的最少移动步数 / Minimum Bishop Moves to Reach Target

## 中文题目

给你一个 `8 x 8` 的棋盘，行和列的**下标从 1 开始**。

给你一个数组 `source = [sr, sc]`，表示 **象** 的起始位置，以及一个数组 `target = [tr, tc]`。在一步移动中，象可以在棋盘范围内沿着单个 **对角线** 方向移动任意数量的格子。

返回象 **恰好** 到达 `target` 位置所需的 **最少** 移动次数。如果它永远无法到达 `target`，则返回 -1。

**示例 1：**

**输入：** source = \[8,1\], target = \[1,8\]

**输出：** 1

**解释：**

**![](https://assets.leetcode.com/uploads/2026/08/31/111.png)**

一步对角线移动即可将象直接从 `(8, 1)` 送达 `(1, 8)`。

**示例 2：**

**输入：** source = \[4,2\], target = \[1,3\]

**输出：** 2

**解释：**

![](https://assets.leetcode.com/uploads/2026/08/31/22-ezgifcom-invert-colors.png)

象从 `(4, 2)` 移动到 `(3, 1)`，然后再从 `(3, 1)` 移动到 `(1, 3)`，经过 2 步移动到达目标位置。

**示例 3：**

**输入：** source = \[1,1\], target = \[3,4\]

**输出：** -1

**解释：**

无论进行多少次对角线移动，从 `(1, 1)` 出发的象都永远无法到达 `(3, 4)`。因此，答案是 -1。

**提示：**

- `source.length == target.length == 2`
- `1 <= sr, sc, tr, tc <= 8`
- `source != target`

## English Statement

There is an `8 x 8` empty chessboard with **1-indexed** rows and columns.

You are given an array `source = [sr, sc]` representing the starting position of a **bishop**, and an array `target = [tr, tc]` representing the target position.

In one move, the bishop travels one or more squares along a single **diagonal** direction, staying within the board.

Return the **minimum** number of moves for the bishop to land **exactly** on `target`. If it can never reach `target`, return -1.

**Example 1:**

**Input:** source = \[8,1\], target = \[1,8\]

**Output:** 1

**Explanation:**

**​​​​​​​![](https://assets.leetcode.com/uploads/2026/08/31/111.png)​​​​​​​**

A single diagonal move takes the bishop straight from `(8, 1)` to `(1, 8)`.

**Example 2:**

**Input:** source = \[4,2\], target = \[1,3\]

**Output:** 2

**Explanation:**

![](https://assets.leetcode.com/uploads/2026/08/31/22-ezgifcom-invert-colors.png)

The bishop moves from `(4, 2)` to `(3, 1)`, then from `(3, 1)` to `(1, 3)`, reaching the target in 2 moves.

**Example 3:**

**Input:** source = \[1,1\], target = \[3,4\]

**Output:** -1

**Explanation:**

No matter how many diagonal moves it makes, the bishop starting at `(1, 1)` can never land on `(3, 4)`. Thus, the answer is -1.

**Constraints:**​​​​​​​

- `source.length == target.length == 2`
- `1 <= sr, sc, tr, tc <= 8`
- `source != target`

## Hints

- First consider the cases where no move is needed or where the target is unreachable. A bishop always remains on squares of the same color.
- Two squares are on the same diagonal if either `r - c` or `r + c` is equal for both squares. If the target is reachable but not on the same diagonal, determine how many moves are sufficient.

## Similar Questions

- [皇后到达目标格子的最少移动步数](https://leetcode.cn/problems/minimum-queen-moves-to-reach-target/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def minBishopMoves(self, source: list[int], target: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minBishopMoves(vector<int>& source, vector<int>& target) {
        
    }
};
```
