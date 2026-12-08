---
id: "3989"
slug: "maximum-consistent-columns-in-a-grid"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","dynamic-programming","matrix"]
ac_rate: 78.09647979139504
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-consistent-columns-in-a-grid/"
leetcode_com_url: "https://leetcode.com/problems/maximum-consistent-columns-in-a-grid/"
---

# 3989. 网格中保持一致的最大列数 / Maximum Consistent Columns in a Grid

## 中文题目

给你一个大小为 `m x n` 的二维整数数组 `grid`，和一个整数 `limit`。

你可以从网格中移除零个或多个列，但必须至少保留一列。剩余列的 **相对** 顺序必须保持不变。

如果对于每一行 `i`，以及每一对相邻的剩余列 `a` 和 `b`（其中 `a < b`），都满足 `|grid[i][b] - grid[i][a]| <= limit`，则称该网格是 **一致的**。

返回网格成为 **一致的** 所能保留的 **最大** 列数。

**示例 1：**

**输入：** grid = \[\[-2,0,3\]\], limit = 2

**输出：** 2

**解释：**

- 移除列 2 并保留列 0 和列 1，得到 `|grid[0][1] − grid[0][0]| = |0 − (−2)| = 2 <= limit`。
- 因此，最多可以保留 2 列。

**示例 2：**

**输入：** grid = \[\[1,-1,1\],\[2,2,2\]\], limit = 1

**输出：** 2

**解释：**

- 移除列 1 并保留列 0 和列 2，得到

  - `|grid[0][2] − grid[0][0]| = |1 − 1| = 0 <= limit` 且
  - `|grid[1][2] − grid[1][0]| = |2 − 2| = 0 <= limit`。
- 因此，最多可以保留 2 列。

**示例 3：**

**输入：** grid = \[\[-5,5\]\], limit = 9

**输出：** 1

**解释：**

- 移除列 0 或列 1 之一，因为 `|grid[0][1] − grid[0][0]| = |5 − (−5)| = 10 > limit`。
- 因此，最多可以保留 1 列。

**提示：**

- `1 <= m == grid.length <= 250`
- `1 <= n == grid[i].length <= 250`
- `-105 <= grid[i][j] <= 105`
- `0 <= limit <= 105​​`

## English Statement

You are given a 2D integer array `grid` of size `m x n`, and an integer `limit`.

You may remove zero or more columns from the grid, but at least one column must remain. The **relative** order of the remaining columns must be preserved.

A grid is called **consistent** if for every row `i`, and for every pair of adjacent remaining columns `a` and `b` with `a < b`, the following holds: `|grid[i][b] - grid[i][a]| <= limit`.

Return the **maximum** number of columns that can remain such that the resulting grid is **consistent**.

**Example 1:**

**Input:** grid = \[\[-2,0,3\]\], limit = 2

**Output:** 2

**Explanation:**

- Remove column 2 and keep columns 0 and 1, which gives `|grid[0][1] − grid[0][0]| = |0 − (−2)| = 2 <= limit`.
- Thus, the maximum number of columns that can remain is 2.

**Example 2:**

**Input:** grid = \[\[1,-1,1\],\[2,2,2\]\], limit = 1

**Output:** 2

**Explanation:**

- Remove column 1 and keep columns 0 and 2, which gives

  - `|grid[0][2] − grid[0][0]| = |1 − 1| = 0 <= limit` and
  - `|grid[1][2] − grid[1][0]| = |2 − 2| = 0 <= limit`.
- Thus, the maximum number of columns that can remain is 2.

**Example 3:**

**Input:** grid = \[\[-5,5\]\], limit = 9

**Output:** 1

**Explanation:**

- Remove either column 0 or column 1, since `|grid[0][1] − grid[0][0]| = |5 − (−5)| = 10 > limit`.
- Thus, the maximum number of columns that can remain is 1.

**Constraints:**

- `1 <= m == grid.length <= 250`
- `1 <= n == grid[i].length <= 250`
- `-105 <= grid[i][j] <= 105`
- `0 <= limit <= 105​​​​​​​​​​​​​​​​`

## Hints

- Think of each column as one item in a subsequence. Two columns `a` and `b` with `a < b` can be adjacent in the remaining grid only if `|grid[i][b] - grid[i][a]| <= limit` for every row `i`.
- Precompute whether every pair of columns `(a, b)` is compatible.
- Let `dp[j]` be the maximum number of columns in a valid remaining grid whose last column is `j`.
- For each `j`, try all previous columns `i < j`. If columns `i` and `j` are compatible, update `dp[j] = max(dp[j], dp[i] + 1)`.
- The answer is the maximum value of `dp[j]`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxConsistentColumns(self, grid: List[List[int]], limit: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxConsistentColumns(vector<vector<int>>& grid, int limit) {
        
    }
};
```
