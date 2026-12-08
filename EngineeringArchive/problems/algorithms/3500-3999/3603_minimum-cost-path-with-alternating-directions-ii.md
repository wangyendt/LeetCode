---
id: "3603"
slug: "minimum-cost-path-with-alternating-directions-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming","matrix"]
ac_rate: 64.52790204850483
likes: 16
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-cost-path-with-alternating-directions-ii/"
leetcode_com_url: "https://leetcode.com/problems/minimum-cost-path-with-alternating-directions-ii/"
---

# 3603. 交替方向的最小路径代价 II / Minimum Cost Path with Alternating Directions II

## 中文题目

给你两个整数 `m` 和 `n`，分别表示网格的行数和列数。

进入单元格 `(i, j)` 的成本定义为 `(i + 1) * (j + 1)`。

另外给你一个二维整数数组 `waitCost`，其中 `waitCost[i][j]` 定义了在该单元格 **等待** 的成本。

路径始终从第 1 步进入单元格 `(0, 0)` 并支付入场花费开始。

每一步，你都遵循交替模式：

- 在 **奇数秒** ，你必须向 **右** 或向 **下** 移动到 **相邻** 的单元格，并支付其进入成本。
- 在 **偶数秒** ，你必须原地 **等待****恰好** 1 秒并在 1 秒期间支付 `waitCost[i][j]`。

返回到达 `(m - 1, n - 1)` 所需的 **最小** 总成本。

**示例 1：**

**输入：**m = 1, n = 2, waitCost = \[\[1,2\]\]

**输出：**3

**解释：**

最佳路径为：

- 从第 1 秒开始在单元格 `(0, 0)`，进入成本为 `(0 + 1) * (0 + 1) = 1`。
- **第 1 秒**：向右移动到单元格 `(0, 1)`，进入成本为 `(0 + 1) * (1 + 1) = 2`。

因此，总成本为 `1 + 2 = 3`。

**示例 2：**

**输入：**m = 2, n = 2, waitCost = \[\[3,5\],\[2,4\]\]

**输出：**9

**解释：**

最佳路径为：

- 从第 1 秒开始在单元格 `(0, 0)`，进入成本为 `(0 + 1) * (0 + 1) = 1`。
- **第 1 秒**：向下移动到单元格 `(1, 0)`，进入成本为 `(1 + 1) * (0 + 1) = 2`。
- **第 2 秒**：在单元格 `(1, 0)` 等待，支付 `waitCost[1][0] = 2`。
- **第 3 秒**：向右移动到单元格 `(1, 1)`，进入成本为 `(1 + 1) * (1 + 1) = 4`。

因此，总成本为 `1 + 2 + 2 + 4 = 9`。

**示例 3：**

**输入：**m = 2, n = 3, waitCost = \[\[6,1,4\],\[3,2,5\]\]

**输出：**16

**解释：**

最佳路径为：

- 从第 1 秒开始在单元格 `(0, 0)`，进入成本为 `(0 + 1) * (0 + 1) = 1`。
- **第 1 秒**：向右移动到单元格 `(0, 1)`，进入成本为 `(0 + 1) * (1 + 1) = 2`。
- **第 2 秒**：在单元格 `(0, 1)` 等待，支付 `waitCost[0][1] = 1`。
- **第 3 秒**：向下移动到单元格 `(1, 1)`，进入成本为 `(1 + 1) * (1 + 1) = 4`。
- **第 4 秒**：在单元格 `(1, 1)` 等待，支付 `waitCost[1][1] = 2`。
- **第 5 秒**：向右移动到单元格 `(1, 2)`，进入成本为 `(1 + 1) * (2 + 1) = 6`。

因此，总成本为 `1 + 2 + 1 + 4 + 2 + 6 = 16`。

**提示：**

- `1 <= m, n <= 105`
- `2 <= m * n <= 105`
- `waitCost.length == m`
- `waitCost[0].length == n`
- `0 <= waitCost[i][j] <= 105`

## English Statement

You are given two integers `m` and `n` representing the number of rows and columns of a grid, respectively.

The cost to enter cell `(i, j)` is defined as `(i + 1) * (j + 1)`.

You are also given a 2D integer array `waitCost` where `waitCost[i][j]` defines the cost to **wait** on that cell.

The path will always begin by entering cell `(0, 0)` on move 1 and paying the entrance cost.

At each step, you follow an alternating pattern:

- On **odd-numbered** seconds, you must move **right** or **down** to an **adjacent** cell, paying its entry cost.
- On **even-numbered** seconds, you must **wait** in place for **exactly** one second and pay `waitCost[i][j]` during that second.

Return the **minimum** total cost required to reach `(m - 1, n - 1)`.

**Example 1:**

**Input:** m = 1, n = 2, waitCost = \[\[1,2\]\]

**Output:** 3

**Explanation:**

The optimal path is:

- Start at cell `(0, 0)` at second 1 with entry cost `(0 + 1) * (0 + 1) = 1`.
- **Second 1**: Move right to cell `(0, 1)` with entry cost `(0 + 1) * (1 + 1) = 2`.

Thus, the total cost is `1 + 2 = 3`.

**Example 2:**

**Input:** m = 2, n = 2, waitCost = \[\[3,5\],\[2,4\]\]

**Output:** 9

**Explanation:**

The optimal path is:

- Start at cell `(0, 0)` at second 1 with entry cost `(0 + 1) * (0 + 1) = 1`.
- **Second 1**: Move down to cell `(1, 0)` with entry cost `(1 + 1) * (0 + 1) = 2`.
- **Second 2**: Wait at cell `(1, 0)`, paying `waitCost[1][0] = 2`.
- **Second 3**: Move right to cell `(1, 1)` with entry cost `(1 + 1) * (1 + 1) = 4`.

Thus, the total cost is `1 + 2 + 2 + 4 = 9`.

**Example 3:**

**Input:** m = 2, n = 3, waitCost = \[\[6,1,4\],\[3,2,5\]\]

**Output:** 16

**Explanation:**

The optimal path is:

- Start at cell `(0, 0)` at second 1 with entry cost `(0 + 1) * (0 + 1) = 1`.
- **Second 1**: Move right to cell `(0, 1)` with entry cost `(0 + 1) * (1 + 1) = 2`.
- **Second 2**: Wait at cell `(0, 1)`, paying `waitCost[0][1] = 1`.
- **Second 3**: Move down to cell `(1, 1)` with entry cost `(1 + 1) * (1 + 1) = 4`.
- **Second 4**: Wait at cell `(1, 1)`, paying `waitCost[1][1] = 2`.
- **Second 5**: Move right to cell `(1, 2)` with entry cost `(1 + 1) * (2 + 1) = 6`.

Thus, the total cost is `1 + 2 + 1 + 4 + 2 + 6 = 16`.

**Constraints:**

- `1 <= m, n <= 105`
- `2 <= m * n <= 105`
- `waitCost.length == m`
- `waitCost[0].length == n`
- `0 <= waitCost[i][j] <= 105`

## Hints

- Use dynamic programming
- Observe that you need to wait at each cell except the first and last
- Transition: `dp[i][j]` <- min(`dp[i‑1][j]`, `dp[i][j‑1]`) + `waitCost[i][j]` + (`i+1`)\*(`j+1`)
- The answer is `dp[m‑1][n‑1]` - `waitCost[m‑1][n‑1]`

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minCost(self, m: int, n: int, waitCost: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long minCost(int m, int n, vector<vector<int>>& waitCost) {
        
    }
};
```
