---
id: "4016"
slug: "maximum-area-of-two-non-overlapping-square-submatrices"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","binary-search","dynamic-programming","matrix"]
ac_rate: 40.6480117820324
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-area-of-two-non-overlapping-square-submatrices/"
leetcode_com_url: "https://leetcode.com/problems/maximum-area-of-two-non-overlapping-square-submatrices/"
---

# 4016. 两个不重叠子正方形的最大面积 / Maximum Area of Two Non-Overlapping Square Submatrices

## 中文题目

给你一个大小为 `m × n` 的二维整数矩阵 `mat`，其中：

- `mat[r][c] == 1` 表示位于行 `r` 和列 `c` 的单元格是可用的。
- `mat[r][c] == 0` 表示它不可用。

你的任务是找到满足以下条件的 **两个子矩阵** ：

- 这两个子矩阵都必须是边长为 `k` 的正方形。
- 这两个子矩阵不能共享任何单元格。
- 每个子矩阵只能覆盖 `mat[r][c] == 1` 的单元格。

返回单个正方形的最大可能面积。如果无法选择两个这样的正方形，则返回 0。

一个 **子矩阵** `(x1, y1, x2, y2)` 包括所有满足 `x1 <= x <= x2` 且 `y1 <= y <= y2` 的单元格 `mat[x][y]` 。

**示例 1：**

![](https://assets.leetcode.com/uploads/2026/06/13/image.png)

**输入：** mat = \[\[1,1,1,0\],\[1,1,1,1\],\[0,0,1,1\]\]

**输出：** 4

**解释：**

最大且相等的无重叠正方形的边长为 `k = 2`，面积为 4。

- 第一个正方形从左上角 `(0, 0)` 开始，覆盖单元格 `(0, 0)`、`(0, 1)`、`(1, 0)` 和 `(1, 1)`。
- 第二个正方形从左上角 `(1, 2)` 开始，覆盖单元格 `(1, 2)`、`(1, 3)`、`(2, 2)` 和 `(2, 3)`。

因此，答案是 4。

**示例 2：**

![](https://assets.leetcode.com/uploads/2026/06/13/screenshot-2026-06-13-at-83728pm.png)

**输入：** mat = \[\[0,1\],\[1,0\]\]

**输出：** 1

**解释：**

最大且相等的无重叠正方形的边长为 `k = 1`，面积为 1。

- 第一个正方形从左上角 `(0, 1)` 开始，覆盖单元格 `(0, 1)`。
- 第二个正方形从左上角 `(1, 0)` 开始，覆盖单元格 `(1, 0)`。

因此，答案是 1。

**示例 3：**

![](https://assets.leetcode.com/uploads/2026/06/13/screenshot-2026-06-13-at-83751pm.png)

**输入：** mat = \[\[0,0\],\[0,1\]\]

**输出：** 0

**解释：**

只有一个可用的单元格，因此无法选择两个无重叠的正方形。因此，答案是 0。

**提示：**

- `mat.length == m`
- `mat[i].length == n`
- `1 <= m, n <= 500`
- `mat[i][j]` 是 0 或 1。

## English Statement

You are given a 2D integer matrix `mat` of size `m × n`, where:

- `mat[r][c] == 1` means the cell at row `r` and column `c` is usable.
- `mat[r][c] == 0` means it is not usable.

Your task is to find **two submatrices** that satisfy the following conditions:

- Both submatrices must be squares of the same side length `k`.
- The two submatrices must not share any cell.
- Each submatrix can only cover cells where `mat[r][c] == 1`.

Return the **maximum possible area** of each of the two squares. If it is not possible to choose two such squares, return 0.

**Example 1:**

![](https://assets.leetcode.com/uploads/2026/06/13/image.png)

**Input:** mat = \[\[1,1,1,0\],\[1,1,1,1\],\[0,0,1,1\]\]

**Output:** 4

**Explanation:**

The largest equal non-overlapping squares have side length `k = 2` with area 4.

- First square starts at top-left `(0, 0)` and covers cells `(0, 0)`, `(0, 1)`, `(1, 0)`, and `(1, 1)`.
- Second square starts at top-left `(1, 2)` and covers cells `(1, 2)`, `(1, 3)`, `(2, 2)`, and `(2, 3)`.

Thus, the answer is 4.

**Example 2:**

![](https://assets.leetcode.com/uploads/2026/06/13/screenshot-2026-06-13-at-83728pm.png)

**Input:** mat = \[\[0,1\],\[1,0\]\]

**Output:** 1

**Explanation:**

The largest equal non-overlapping squares have side length `k = 1` with area 1.

- First square starts at top-left `(0, 1)` and covers cell `(0, 1)`.
- Second square starts at top-left `(1, 0)` and covers cell `(1, 0)`.

Thus, the answer is 1.

**Example 3:**

![](https://assets.leetcode.com/uploads/2026/06/13/screenshot-2026-06-13-at-83751pm.png)

**Input:** mat = \[\[0,0\],\[0,1\]\]

**Output:** 0

**Explanation:**

There is only one usable cell, so it is impossible to choose two non-overlapping squares. Thus, the answer is 0.

**Constraints:**

- `mat.length == m`
- `mat[i].length == n`
- `1 <= m, n <= 500`
- `mat[i][j]` is either 0 or 1.

## Hints

- Binary search for the maximum side length `k`. If two valid squares of side length `k` exist, two valid squares of every smaller side length also exist.
- Build a 2D prefix sum so that you can determine in constant time whether every cell in a given square is usable.
- For a fixed `k`, record the minimum and maximum row and column among the top-left corners of all valid squares. Two of them can be disjoint if the difference between the maximum and minimum row is at least `k`, or the corresponding column difference is at least `k`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxArea(self, mat: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxArea(vector<vector<int>>& mat) {
        
    }
};
```
