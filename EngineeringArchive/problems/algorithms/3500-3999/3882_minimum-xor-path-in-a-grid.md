---
id: "3882"
slug: "minimum-xor-path-in-a-grid"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","array","dynamic-programming","matrix"]
ac_rate: 61.56487434248977
likes: 19
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-xor-path-in-a-grid/"
leetcode_com_url: "https://leetcode.com/problems/minimum-xor-path-in-a-grid/"
---

# 3882. 网格图中最小异或路径 / Minimum XOR Path in a Grid

## 中文题目

给你一个大小为 `m * n` 的二维整数数组 `grid`。

你从 **左上角** 的单元格 `(0, 0)` 出发，想要到达 **右下角** 的单元格 `(m - 1, n - 1)`。

在每一步中，你 **可以** **向右或向下** 移动。

路径的 **代价** 定义为该路径上所有单元格（**包括** 起点和终点）的值的 **按位异或**。

返回从 `(0, 0)` 到 `(m - 1, n - 1)` 的所有有效路径中 **最小** 的可能异或值。

**示例 1：**

**输入：** grid = \[\[1,2\],\[3,4\]\]

**输出：** 6

**解释：**

有两条有效路径：

- `(0, 0) → (0, 1) → (1, 1)`，异或值为：`1 XOR 2 XOR 4 = 7`
- `(0, 0) → (1, 0) → (1, 1)`，异或值为：`1 XOR 3 XOR 4 = 6`

所有有效路径中的最小异或值为 6。

**示例 2：**

**输入：** grid = \[\[6,7\],\[5,8\]\]

**输出：** 9

**解释：**

有两条有效路径：

- `(0, 0) → (0, 1) → (1, 1)`，异或值为：`6 XOR 7 XOR 8 = 9`
- `(0, 0) → (1, 0) → (1, 1)`，异或值为：`6 XOR 5 XOR 8 = 11`

所有有效路径中的最小异或值为 9。

**示例 3：**

**输入：** grid = \[\[2,7,5\]\]

**输出：** 0

**解释：**

只有一条有效路径：

- `(0, 0) → (0, 1) → (0, 2)`，异或值为：`2 XOR 7 XOR 5 = 0`

这条路径的异或值为 0，这是可能达到的最小值。

**提示：**

- `1 <= m == grid.length <= 1000`
- `1 <= n == grid[i].length <= 1000`
- `m * n <= 1000`
- `0 <= grid[i][j] <= 1023​`

## English Statement

You are given a 2D integer array `grid` of size `m * n`.

You start at the **top-left** cell `(0, 0)` and want to reach the **bottom-right** cell `(m - 1, n - 1)`.

At each step, you **may** move either **right or down**.

The **cost** of a path is defined as the **bitwise XOR** of all the values in the cells along that path, **including** the start and end cells.

Return the **minimum** possible XOR value among all valid paths from `(0, 0)` to `(m - 1, n - 1)`.

**Example 1:**

**Input:** grid = \[\[1,2\],\[3,4\]\]

**Output:** 6

**Explanation:**

There are two valid paths:

- `(0, 0) → (0, 1) → (1, 1)` with XOR: `1 XOR 2 XOR 4 = 7`
- `(0, 0) → (1, 0) → (1, 1)` with XOR: `1 XOR 3 XOR 4 = 6`

The minimum XOR value among all valid paths is 6.

**Example 2:**

**Input:** grid = \[\[6,7\],\[5,8\]\]

**Output:** 9

**Explanation:**

There are two valid paths:

- `(0, 0) → (0, 1) → (1, 1)` with XOR: `6 XOR 7 XOR 8 = 9`
- `(0, 0) → (1, 0) → (1, 1)` with XOR: `6 XOR 5 XOR 8 = 11`

The minimum XOR value among all valid paths is 9.

**Example 3:**

**Input:** grid = \[\[2,7,5\]\]

**Output:** 0

**Explanation:**

There is only one valid path:

- `(0, 0) → (0, 1) → (0, 2)` with XOR: `2 XOR 7 XOR 5 = 0`

The XOR value of this path is 0, which is the minimum possible.

**Constraints:**

- `1 <= m == grid.length <= 1000`
- `1 <= n == grid[i].length <= 1000`
- `m * n <= 1000`
- `0 <= grid[i][j] <= 1023​`

## Hints

- Use dynamic programming with state `dp[i][j][x]`, where `x` is a possible XOR value.
- `dp[i][j][x]` indicates whether it is possible to reach cell `(i, j)` with XOR equal to `x`.
- Transition from the top left cell by updating `x ^ grid[i][j]`, and track all reachable XOR values to find the minimum at the end cell.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minCost(self, grid: list[list[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minCost(vector<vector<int>>& grid) {
        
    }
};
```
