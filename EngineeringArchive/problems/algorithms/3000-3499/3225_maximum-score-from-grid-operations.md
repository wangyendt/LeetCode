---
id: "3225"
slug: "maximum-score-from-grid-operations"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","dynamic-programming","matrix","prefix-sum"]
ac_rate: 44.86545004639654
likes: 43
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-score-from-grid-operations/"
leetcode_com_url: "https://leetcode.com/problems/maximum-score-from-grid-operations/"
---

# 3225. 网格图操作后的最大分数 / Maximum Score From Grid Operations

## 中文题目

给你一个大小为 `n x n` 的二维矩阵 `grid` ，一开始所有格子都是白色的。一次操作中，你可以选择任意下标为 `(i, j)` 的格子，并将第 `j` 列中从最上面到第 `i` 行所有格子改成黑色。

如果格子 `(i, j)` 为白色，且左边或者右边的格子至少一个格子为黑色，那么我们将 `grid[i][j]` 加到最后网格图的总分中去。

请你返回执行任意次操作以后，最终网格图的 **最大** 总分数。

**示例 1：**

**输入：**grid = \[\[0,0,0,0,0\],\[0,0,3,0,0\],\[0,1,0,0,0\],\[5,0,0,3,0\],\[0,0,0,0,2\]\]

**输出：**11

**解释：**

![](https://assets.leetcode.com/uploads/2024/05/11/one.png)

第一次操作中，我们将第 1 列中，最上面的格子到第 3 行的格子染成黑色。第二次操作中，我们将第 4 列中，最上面的格子到最后一行的格子染成黑色。最后网格图总分为 `grid[3][0] + grid[1][2] + grid[3][3]` 等于 11 。

**示例 2：**

**输入：**grid = \[\[10,9,0,0,15\],\[7,1,0,8,0\],\[5,20,0,11,0\],\[0,0,0,1,2\],\[8,12,1,10,3\]\]

**输出：**94

**解释：**

![](https://assets.leetcode.com/uploads/2024/05/11/two-1.png)

我们对第 1 ，2 ，3 列分别从上往下染黑色到第 1 ，4， 0 行。最后网格图总分为 `grid[0][0] + grid[1][0] + grid[2][1] + grid[4][1] + grid[1][3] + grid[2][3] + grid[3][3] + grid[4][3] + grid[0][4]` 等于 94 。

**提示：**

- `1 <= n == grid.length <= 100`
- `n == grid[i].length`
- `0 <= grid[i][j] <= 109`

## English Statement

You are given a 2D matrix `grid` of size `n x n`. Initially, all cells of the grid are colored white. In one operation, you can select any cell of indices `(i, j)`, and color black all the cells of the `jth` column starting from the top row down to the `ith` row.

The grid score is the sum of all `grid[i][j]` such that cell `(i, j)` is white and it has a horizontally adjacent black cell.

Return the **maximum** score that can be achieved after some number of operations.

**Example 1:**

**Input:** grid = \[\[0,0,0,0,0\],\[0,0,3,0,0\],\[0,1,0,0,0\],\[5,0,0,3,0\],\[0,0,0,0,2\]\]

**Output:** 11

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/05/11/one.png)

In the first operation, we color all cells in column 1 down to row 3, and in the second operation, we color all cells in column 4 down to the last row. The score of the resulting grid is `grid[3][0] + grid[1][2] + grid[3][3]` which is equal to 11.

**Example 2:**

**Input:** grid = \[\[10,9,0,0,15\],\[7,1,0,8,0\],\[5,20,0,11,0\],\[0,0,0,1,2\],\[8,12,1,10,3\]\]

**Output:** 94

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/05/11/two-1.png)

We perform operations on 1, 2, and 3 down to rows 1, 4, and 0, respectively. The score of the resulting grid is `grid[0][0] + grid[1][0] + grid[2][1] + grid[4][1] + grid[1][3] + grid[2][3] + grid[3][3] + grid[4][3] + grid[0][4]` which is equal to 94.

**Constraints:**

- `1 <= n == grid.length <= 100`
- `n == grid[i].length`
- `0 <= grid[i][j] <= 109`

## Hints

- Use dynamic programming.
- Solve the problem in O(N^4) using a 3-states dp.
- Let `dp[i][lastHeight][beforeLastHeight]` denote the maximum score if the grid was limited to column `i`, and the height of column `i - 1` is `lastHeight` and the height of column `i - 2` is `beforeLastHeight`.
- The third state, `beforeLastHeight`, is used to determine which values of column `i - 1` will be added to the score. We can replace this state with another state that only takes two values 0 or 1.
- Let `dp[i][lastHeight][isBigger]` denote the maximum score if the grid was limited to column `i`, and where the height of column `i - 1` is `lastHeight`. Additionally, if `isBigger == 1`, the number of black cells in column `i` is assumed to be larger than the number of black cells in column `i - 2`, and vice versa. Note that if our assumption is wrong, it would lead to a suboptimal score and, therefore, it would not be considered as the final answer.

## Similar Questions

- [矩阵中的最大得分](https://leetcode.cn/problems/maximum-difference-score-in-a-grid/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maximumScore(self, grid: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maximumScore(vector<vector<int>>& grid) {
        
    }
};
```
