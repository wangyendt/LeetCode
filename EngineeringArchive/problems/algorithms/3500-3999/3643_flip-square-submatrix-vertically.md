---
id: "3643"
slug: "flip-square-submatrix-vertically"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","two-pointers","matrix"]
ac_rate: 76.06090863704443
likes: 28
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/flip-square-submatrix-vertically/"
leetcode_com_url: "https://leetcode.com/problems/flip-square-submatrix-vertically/"
---

# 3643. 垂直翻转子矩阵 / Flip Square Submatrix Vertically

## 中文题目

给你一个 `m x n` 的整数矩阵 `grid`，以及三个整数 `x`、`y` 和 `k`。

整数 `x` 和 `y` 表示一个 **正方形子矩阵** 的左上角下标，整数 `k` 表示该正方形子矩阵的边长。

你的任务是垂直翻转子矩阵的行顺序。

返回更新后的矩阵。

**示例 1：**

![](https://assets.leetcode.com/uploads/2025/07/20/gridexmdrawio.png)

**输入：** grid = \[\[1,2,3,4\],\[5,6,7,8\],\[9,10,11,12\],\[13,14,15,16\]\], x = 1, y = 0, k = 3

**输出：** \[\[1,2,3,4\],\[13,14,15,8\],\[9,10,11,12\],\[5,6,7,16\]\]

**解释：**

上图展示了矩阵在变换前后的样子。

**示例 2：**

![](https://assets.leetcode.com/uploads/2025/07/20/gridexm2drawio.png)

**输入：** grid = \[\[3,4,2,3\],\[2,3,4,2\]\], x = 0, y = 2, k = 2

**输出：** \[\[3,4,4,2\],\[2,3,2,3\]\]

**解释：**

上图展示了矩阵在变换前后的样子。

**提示：**

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m, n <= 50`
- `1 <= grid[i][j] <= 100`
- `0 <= x < m`
- `0 <= y < n`
- `1 <= k <= min(m - x, n - y)`

## English Statement

You are given an `m x n` integer matrix `grid`, and three integers `x`, `y`, and `k`.

The integers `x` and `y` represent the row and column indices of the **top-left** corner of a **square** submatrix and the integer `k` represents the size (side length) of the square submatrix.

Your task is to flip the submatrix by reversing the order of its rows vertically.

Return the updated matrix.

**Example 1:**

![](https://assets.leetcode.com/uploads/2025/07/20/gridexmdrawio.png)

**Input:** grid = \[\[1,2,3,4\],\[5,6,7,8\],\[9,10,11,12\],\[13,14,15,16\]\], x = 1, y = 0, k = 3

**Output:** \[\[1,2,3,4\],\[13,14,15,8\],\[9,10,11,12\],\[5,6,7,16\]\]

**Explanation:**

The diagram above shows the grid before and after the transformation.

**Example 2:**

![](https://assets.leetcode.com/uploads/2025/07/20/gridexm2drawio.png)​​​​​​​

**Input:** grid = \[\[3,4,2,3\],\[2,3,4,2\]\], x = 0, y = 2, k = 2

**Output:** \[\[3,4,4,2\],\[2,3,2,3\]\]

**Explanation:**

The diagram above shows the grid before and after the transformation.

**Constraints:**

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m, n <= 50`
- `1 <= grid[i][j] <= 100`
- `0 <= x < m`
- `0 <= y < n`
- `1 <= k <= min(m - x, n - y)`

## Hints

- Use two pointers at the block's top and bottom rows and swap their `k` columns pairwise until the pointers meet.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def reverseSubmatrix(self, grid: List[List[int]], x: int, y: int, k: int) -> List[List[int]]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<int>> reverseSubmatrix(vector<vector<int>>& grid, int x, int y, int k) {
        
    }
};
```
