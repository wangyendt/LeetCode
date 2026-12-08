---
id: "3665"
slug: "twisted-mirror-path-count"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming","matrix"]
ac_rate: 67.49683410721823
likes: 17
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/twisted-mirror-path-count/"
leetcode_com_url: "https://leetcode.com/problems/twisted-mirror-path-count/"
---

# 3665. 统计镜子反射路径数目 / Twisted Mirror Path Count

## 中文题目

给你一个 `m x n` 的二进制网格 `grid`，其中：

- `grid[i][j] == 0` 表示一个空格子。
- `grid[i][j] == 1` 表示一面镜子。

一个机器人从网格的左上角 `(0, 0)` 出发，想要到达右下角 `(m - 1, n - 1)`。它只能向 **右** 或向 **下** 移动。如果机器人试图移入一个有镜子的格子，它会在进入该格子前被 **反射**：

- 如果它试图向 **右** 移动进入镜子，它会被转向 **下** 方，并移动到镜子正下方的格子里。
- 如果它试图向 **下** 移动进入镜子，它会被转向 **右** 方，并移动到镜子正右方的格子里。

如果这次反射会导致机器人移动到网格边界之外，则该路径被视为无效，不应被计数。

返回从 `(0, 0)` 到 `(m - 1, n - 1)` 不同的有效路径数量。

由于答案可能非常大，请将其返回对 `109 + 7` **取模** 的结果。

**注意**：如果一次反射将机器人移动到一个有镜子的格子，机器人会立即再次被反射。这次反射的方向取决于它进入该镜子的方向：如果它是向右移动进入的，它将被转向下方；如果它是向下移动进入的，它将被转向右方。

**示例 1:**

**输入：** grid = \[\[0,1,0\],\[0,0,1\],\[1,0,0\]\]

**输出：** 5

**解释：**

| 编号 | 完整路径 |
| --- | --- |
| 1 | (0, 0) → (0, 1) \[M\] → (1, 1) → (1, 2) \[M\] → (2, 2) |
| 2 | (0, 0) → (0, 1) \[M\] → (1, 1) → (2, 1) → (2, 2) |
| 3 | (0, 0) → (1, 0) → (1, 1) → (1, 2) \[M\] → (2, 2) |
| 4 | (0, 0) → (1, 0) → (1, 1) → (2, 1) → (2, 2) |
| 5 | (0, 0) → (1, 0) → (2, 0) \[M\] → (2, 1) → (2, 2) |

- `[M]` 表示机器人试图进入一个有镜子的格子但被反射了。

**示例 2:**

**输入：** grid = \[\[0,0\],\[0,0\]\]

**输出：** 2

**解释：**

| 编号 | 完整路径 |
| --- | --- |
| 1 | (0, 0) → (0, 1) → (1, 1) |
| 2 | (0, 0) → (1, 0) → (1, 1) |

**示例 3:**

**输入：** grid = \[\[0,1,1\],\[1,1,0\]\]

**输出：** 1

**解释：**

| 编号 | 完整路径 |
| --- | --- |
| 1 | (0, 0) → (0, 1) \[M\] → (1, 1) \[M\] → (1, 2) |

`(0, 0) → (1, 0) [M] → (1, 1) [M] → (2, 1)` 超出边界，因此是无效路径。

**提示:**

- `m == grid.length`
- `n == grid[i].length`
- `2 <= m, n <= 500`
- `grid[i][j]` 的值为 `0` 或 `1`。
- `grid[0][0] == grid[m - 1][n - 1] == 0`

## English Statement

Given an `m x n` binary grid `grid` where:

- `grid[i][j] == 0` represents an empty cell, and
- `grid[i][j] == 1` represents a mirror.

A robot starts at the top-left corner of the grid `(0, 0)` and wants to reach the bottom-right corner `(m - 1, n - 1)`. It can move only **right** or **down**. If the robot attempts to move into a mirror cell, it is **reflected** before entering that cell:

- If it tries to move **right** into a mirror, it is turned **down** and moved into the cell directly below the mirror.
- If it tries to move **down** into a mirror, it is turned **right** and moved into the cell directly to the right of the mirror.

If this reflection would cause the robot to move outside the `grid` boundaries, the path is considered invalid and should not be counted.

Return the number of unique valid paths from `(0, 0)` to `(m - 1, n - 1)`.

Since the answer may be very large, return it **modulo** `109 + 7`.

**Note**: If a reflection moves the robot into a mirror cell, the robot is immediately reflected again based on the direction it used to enter that mirror: if it entered while moving right, it will be turned down; if it entered while moving down, it will be turned right. This process will continue until either the last cell is reached, the robot moves out of bounds or the robot moves to a non-mirror cell.

**Example 1:**

**Input:** grid = \[\[0,1,0\],\[0,0,1\],\[1,0,0\]\]

**Output:** 5

**Explanation:**

| Number | Full Path |
| --- | --- |
| 1 | (0, 0) → (0, 1) \[M\] → (1, 1) → (1, 2) \[M\] → (2, 2) |
| 2 | (0, 0) → (0, 1) \[M\] → (1, 1) → (2, 1) → (2, 2) |
| 3 | (0, 0) → (1, 0) → (1, 1) → (1, 2) \[M\] → (2, 2) |
| 4 | (0, 0) → (1, 0) → (1, 1) → (2, 1) → (2, 2) |
| 5 | (0, 0) → (1, 0) → (2, 0) \[M\] → (2, 1) → (2, 2) |

- `[M]` indicates the robot attempted to enter a mirror cell and instead reflected.

**Example 2:**

**Input:** grid = \[\[0,0\],\[0,0\]\]

**Output:** 2

**Explanation:**

| Number | Full Path |
| --- | --- |
| 1 | (0, 0) → (0, 1) → (1, 1) |
| 2 | (0, 0) → (1, 0) → (1, 1) |

**Example 3:**

**Input:** grid = \[\[0,1,1\],\[1,1,0\]\]

**Output:** 1

**Explanation:**

| Number | Full Path |
| --- | --- |
| 1 | (0, 0) → (0, 1) \[M\] → (1, 1) \[M\] → (1, 2) |

`(0, 0) → (1, 0) [M] → (1, 1) [M] → (2, 1)` goes out of bounds, so it is invalid.

**Constraints:**

- `m == grid.length`
- `n == grid[i].length`
- `2 <= m, n <= 500`
- `grid[i][j]` is either `0` or `1`.
- `grid[0][0] == grid[m - 1][n - 1] == 0`

## Hints

- Precompute, for each cell and each move (right/down), where you actually land if there’s a mirror next—store these "jump" targets in a `go[i][j][0/1]` table.
- Let `dp[i][j]` = number of ways to reach (i,j); set `dp[0][0] = 1`, then scan cells in row‑major order and for each `dp[i][j] > 0` add `dp[i][j]` into `dp[x][y]` for both precomputed moves.
- Always take additions modulo `109+7`, and skip any jump target that falls outside the grid.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def uniquePaths(self, grid: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int uniquePaths(vector<vector<int>>& grid) {
        
    }
};
```
