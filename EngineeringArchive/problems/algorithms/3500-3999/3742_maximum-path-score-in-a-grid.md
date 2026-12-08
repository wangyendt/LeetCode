---
id: "3742"
slug: "maximum-path-score-in-a-grid"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming","matrix"]
ac_rate: 54.694757002633466
likes: 31
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-path-score-in-a-grid/"
leetcode_com_url: "https://leetcode.com/problems/maximum-path-score-in-a-grid/"
---

# 3742. 网格中得分最大的路径 / Maximum Path Score in a Grid

## 中文题目

给你一个 `m x n` 的网格 `grid`，其中每个单元格包含以下值之一：`0`、`1` 或 `2`。另给你一个整数 `k`。

你从左上角 `(0, 0)` 出发，目标是到达右下角 `(m - 1, n - 1)`，只能向 **右** 或 **下** 移动。

每个单元格根据其值对路径有以下贡献：

- 值为 `0` 的单元格：分数增加 `0`，花费 `0`。
- 值为 `1` 的单元格：分数增加 `1`，花费 `1`。
- 值为 `2` 的单元格：分数增加 `2`，花费 `1`。

返回在总花费不超过 `k` 的情况下可以获得的 **最大分数** ，如果不存在有效路径，则返回 `-1`。

**注意：** 如果到达最后一个单元格时总花费超过 `k`，则该路径无效。

**示例 1：**

**输入：** grid = \[\[0, 1\],\[2, 0\]\], k = 1

**输出：** 2

**解释：**

最佳路径为：

| 单元格 | grid\[i\]\[j\] | 当前分数 | 累计分数 | 当前花费 | 累计花费 |
| --- | --- | --- | --- | --- | --- |
| (0, 0) | 0 | 0 | 0 | 0 | 0 |
| (1, 0) | 2 | 2 | 2 | 1 | 1 |
| (1, 1) | 0 | 0 | 2 | 0 | 1 |

因此，可获得的最大分数为 2。

**示例 2：**

**输入：** grid = \[\[0, 1\],\[1, 2\]\], k = 1

**输出：** -1

**解释：**

不存在在总花费不超过 `k` 的情况下到达单元格 `(1, 1)` 的路径，因此答案是 -1。

**提示：**

- `1 <= m, n <= 200`
- `0 <= k <= 103`
- `​​​​​​​grid[0][0] == 0`
- `0 <= grid[i][j] <= 2`

## English Statement

You are given an `m x n` grid where each cell contains one of the values 0, 1, or 2. You are also given an integer `k`.

You start from the top-left corner `(0, 0)` and want to reach the bottom-right corner `(m - 1, n - 1)` by moving only **right** or **down**.

Each cell contributes a specific score and incurs an associated cost, according to their cell values:

- 0: adds 0 to your score and costs 0.
- 1: adds 1 to your score and costs 1.
- 2: adds 2 to your score and costs 1. ​​​​​​​

Return the **maximum** score achievable without exceeding a total cost of `k`, or -1 if no valid path exists.

**Note:** If you reach the last cell but the total cost exceeds `k`, the path is invalid.

**Example 1:**

**Input:** grid = \[\[0, 1\],\[2, 0\]\], k = 1

**Output:** 2

**Explanation:**​​​​​​​

The optimal path is:

| Cell | grid\[i\]\[j\] | Score | Total<br> Score | Cost | Total<br> Cost |
| --- | --- | --- | --- | --- | --- |
| (0, 0) | 0 | 0 | 0 | 0 | 0 |
| (1, 0) | 2 | 2 | 2 | 1 | 1 |
| (1, 1) | 0 | 0 | 2 | 0 | 1 |

Thus, the maximum possible score is 2.

**Example 2:**

**Input:** grid = \[\[0, 1\],\[1, 2\]\], k = 1

**Output:** -1

**Explanation:**

There is no path that reaches cell `(1, 1)`​​​​​​​ without exceeding cost k. Thus, the answer is -1.

**Constraints:**

- `1 <= m, n <= 200`
- `0 <= k <= 103​​​​​​​`
- `​​​​​​​grid[0][0] == 0`
- `0 <= grid[i][j] <= 2`

## Hints

- Use dynamic programming.
- Let `dp[i][j][c]` = max score at cell `(i,j)` with total cost exactly `c` (0 <= `c` <= `k`).
- Update `dp[i][j][c]` from `(i-1,j)` and `(i,j-1)` using `cost = (grid[i][j] == 0 ? 0 : 1)` and `score = grid[i][j]`.
- Answer = `max(dp[m-1][n-1][c])` for `c=0..k`, or `-1` if none.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxPathScore(self, grid: List[List[int]], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxPathScore(vector<vector<int>>& grid, int k) {
        
    }
};
```
