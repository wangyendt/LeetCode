---
id: "4003"
slug: "minimum-cost-path-with-alternating-directions-iii"
difficulty: "Hard"
category: "Algorithms"
tags: ["graph","array","matrix","shortest-path","heap-priority-queue"]
ac_rate: 73.80952380952381
likes: 0
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-cost-path-with-alternating-directions-iii/"
leetcode_com_url: "https://leetcode.com/problems/minimum-cost-path-with-alternating-directions-iii/"
---

# 4003. 交替方向的最小路径代价 III / Minimum Cost Path with Alternating Directions III

## 中文题目

给你两个整数 `m` 和 `n`，表示一个网格的行数和列数。你的目标是到达单元格 `(m - 1, n - 1)`。同时给你一个二维整数数组 `penalty`。

进入单元格 `(i, j)` 的代价为 `(i + 1) * (j + 1)`。

你从单元格 `(0, 0)` 开始，最初需要支付其入口代价。进入 `(0, 0)` 后执行的行动从 1 开始编号。

在每次行动中，你可以移动到一个 **相邻** 的单元格，或者在当前单元格等待。如果满足以下条件，则移动遵循奇偶性规则：

- 在 **奇数编号** 的行动中，你向 **右** 或向 **下** 移动。
- 在 **偶数编号** 的行动中，你向 **左** 或向 **上** 移动。

行动的代价由以下方式决定：

- 如果你遵循奇偶性规则移动，只需支付目标单元格的入口代价。
- 如果你在 **违反** 奇偶性规则的方向上移动，支付目标单元格的入口代价加上 `penalty[i][j]`，其中 `(i, j)` 是你移动前所在的单元格。
- 如果你在单元格 `(i, j)` 中**等待**，支付 `penalty[i][j]`。

在每次移动或等待之后，行动编号增加 1。因此，无论是否支付了惩罚代价，所需遵循的奇偶性规则在每次行动后都会交替改变。

返回到达 `(m - 1, n - 1)` 所需的 **最小** 总代价。

**示例 1：**

**输入：** m = 2, n = 2, penalty = \[\[5,3\],\[1,4\]\]

**输出：** 8

**解释：**

最优路径为：

- 从单元格 `(0, 0)` 开始，入口代价为 `(0 + 1) * (0 + 1) = 1`。
- **行动 1**：向下移动到单元格 `(1, 0)`，入口代价为 `(1 + 1) * (0 + 1) = 2`。
- **行动 2**：向右移动到单元格 `(1, 1)`，入口代价为 `(1 + 1) * (1 + 1) = 4`，因为违反了偶数奇偶性规则，额外代价为 `penalty[1][0] = 1`。

因此，总代价为 `1 + 2 + 4 + 1 = 8`。

**示例 2：**

**输入：** m = 2, n = 2, penalty = \[\[0,7\],\[3,2\]\]

**输出：** 7

**解释：**

最优路径为：

- 从单元格 `(0, 0)` 开始，入口代价为 `(0 + 1) * (0 + 1) = 1`。
- **行动 1**：在单元格 `(0, 0)` 等待，额外代价为 `penalty[0][0] = 0`，将奇偶性翻转为偶数。
- **行动 2**：向右移动到单元格 `(0, 1)`，入口代价为 `(0 + 1) * (1 + 1) = 2`，因为违反了偶数奇偶性规则，额外代价为 `penalty[0][0] = 0`。
- **行动 3**：向下移动到单元格 `(1, 1)`，入口代价为 `(1 + 1) * (1 + 1) = 4`。

因此，总代价为 `1 + 0 + 2 + 0 + 4 = 7`。

**示例 3：**

**输入：** m = 2, n = 3, penalty = \[\[8,0,9\],\[7,4,1\]\]

**输出：** 12

**解释：**

最优路径为：

- 从单元格 `(0, 0)` 开始，入口代价为 `(0 + 1) * (0 + 1) = 1`。
- **行动 1**：向右移动到单元格 `(0, 1)`，入口代价为 `(0 + 1) * (1 + 1) = 2`。
- **行动 2**：向右移动到单元格 `(0, 2)`，入口代价为 `(0 + 1) * (2 + 1) = 3`，因为违反了偶数奇偶性规则，额外代价为 `penalty[0][1] = 0`。
- **行动 3**：向下移动到单元格 `(1, 2)`，入口代价为 `(1 + 1) * (2 + 1) = 6`。

因此，总代价为 `1 + 2 + 3 + 0 + 6 = 12`。

**提示：**

- `1 <= m, n <= 105`
- `2 <= m * n <= 105`
- `penalty.length == m`
- `penalty[i].length == n`
- `0 <= penalty[i][j] <= 105`

## English Statement

You are given two integers `m` and `n` representing the number of rows and columns of a grid. Your goal is to reach cell `(m - 1, n - 1)`. You are also given a 2D integer array `penalty`.

The cost to enter cell `(i, j)` is `(i + 1) * (j + 1)`.

You begin at cell `(0, 0)` and initially pay its entrance cost. Actions performed after entering `(0, 0)` are numbered starting from 1.

On each action, you may move to an **adjacent** cell or wait in the current cell. A move follows the parity rule if:

- On an **odd-numbered** action, you move **right** or **down**.
- On an **even-numbered** action, you move **left** or **up**.

The cost of an action is determined as follows:

- If you move according to the parity rule, pay only the entrance cost of the destination cell.
- If you move in a direction that **violates** the parity rule, pay the entrance cost of the destination cell plus `penalty[i][j]`, where `(i, j)` is the cell you move from.
- If you **wait** in cell `(i, j)`, pay `penalty[i][j]`.

After every move or wait, the action number increases by 1. Therefore, the required parity alternates after every action, regardless of whether a penalty was paid.

Return the **minimum** total cost required to reach `(m - 1, n - 1)`.

**Example 1:**

**Input:** m = 2, n = 2, penalty = \[\[5,3\],\[1,4\]\]

**Output:** 8

**Explanation:**

The optimal path is:

- Start at cell `(0, 0)` with entry cost `(0 + 1) * (0 + 1) = 1`.
- **Move 1**: Move down to cell `(1, 0)` with entry cost `(1 + 1) * (0 + 1) = 2`.
- **Move 2**: Move right to cell `(1, 1)` with entry cost `(1 + 1) * (1 + 1) = 4` and an extra cost of `penalty[1][0] = 1` for violating the even parity rule.

Thus, the total cost is `1 + 2 + 4 + 1 = 8`.

**Example 2:**

**Input:** m = 2, n = 2, penalty = \[\[0,7\],\[3,2\]\]

**Output:** 7

**Explanation:**

The optimal path is:

- Start at cell `(0, 0)` with entry cost `(0 + 1) * (0 + 1) = 1`.
- **Move 1**: Wait at cell `(0, 0)` with an extra cost of `penalty[0][0] = 0` to flip to even parity.
- **Move 2**: Move right to cell `(0, 1)` with entry cost `(0 + 1) * (1 + 1) = 2` and an extra cost of `penalty[0][0] = 0` for violating the even parity rule.
- **Move 3**: Move down to cell `(1, 1)` with entry cost `(1 + 1) * (1 + 1) = 4`.

Thus, the total cost is `1 + 0 + 2 + 0 + 4 = 7`.

**Example 3:**

**Input:** m = 2, n = 3, penalty = \[\[8,0,9\],\[7,4,1\]\]

**Output:** 12

**Explanation:**

The optimal path is:

- Start at cell `(0, 0)` with entry cost `(0 + 1) * (0 + 1) = 1`.
- **Move 1**: Move right to cell `(0, 1)` with entry cost `(0 + 1) * (1 + 1) = 2`.
- **Move 2**: Move right to cell `(0, 2)` with entry cost `(0 + 1) * (2 + 1) = 3` and an extra cost of `penalty[0][1] = 0` for violating the even parity rule.
- **Move 3**: Move down to cell `(1, 2)` with entry cost `(1 + 1) * (2 + 1) = 6`.

Thus, the total cost is `1 + 2 + 3 + 0 + 6 = 12`.

**Constraints:**

- `1 <= m, n <= 105`
- `2 <= m * n <= 105`
- `penalty.length == m`
- `penalty[i].length == n`
- `0 <= penalty[i][j] <= 105`

## Hints

- Treat each state as `(i, j, parity)`, where `parity` indicates whether the next action is odd-numbered or even-numbered.
- From each state, consider moving to every adjacent cell and also waiting. Every transition changes the parity.
- The transition cost depends on whether the chosen move follows the current parity rule. Waiting costs `penalty[i][j]`.
- All transition costs are non-negative, so use Dijkstra's algorithm on these states. The answer is the minimum distance to the destination with either parity.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minCost(self, m: int, n: int, penalty: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long minCost(int m, int n, vector<vector<int>>& penalty) {
        
    }
};
```
