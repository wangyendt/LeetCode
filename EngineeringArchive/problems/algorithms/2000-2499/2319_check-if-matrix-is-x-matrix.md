---
id: "2319"
slug: "check-if-matrix-is-x-matrix"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","matrix"]
ac_rate: 75.63846873400519
likes: 60
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/check-if-matrix-is-x-matrix/"
leetcode_com_url: "https://leetcode.com/problems/check-if-matrix-is-x-matrix/"
---

# 2319. 判断矩阵是否是一个 X 矩阵 / Check if Matrix Is X-Matrix

## 中文题目

如果一个正方形矩阵满足下述 **全部** 条件，则称之为一个 **X 矩阵** ：

1. 矩阵对角线上的所有元素都 **不是 0**
2. 矩阵中所有其他元素都是 **0**

给你一个大小为 `n x n` 的二维整数数组 `grid` ，表示一个正方形矩阵。如果 `grid` 是一个 **X 矩阵** ，返回 `true` ；否则，返回 `false` 。

**示例 1：**

![](https://assets.leetcode.com/uploads/2022/05/03/ex1.jpg)

```
输入：grid = [[2,0,0,1],[0,3,1,0],[0,5,2,0],[4,0,0,2]]
输出：true
解释：矩阵如上图所示。
X 矩阵应该满足：绿色元素（对角线上）都不是 0 ，红色元素都是 0 。
因此，grid 是一个 X 矩阵。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2022/05/03/ex2.jpg)

```
输入：grid = [[5,7,0],[0,3,1],[0,5,0]]
输出：false
解释：矩阵如上图所示。
X 矩阵应该满足：绿色元素（对角线上）都不是 0 ，红色元素都是 0 。
因此，grid 不是一个 X 矩阵。
```

**提示：**

- `n == grid.length == grid[i].length`
- `3 <= n <= 100`
- `0 <= grid[i][j] <= 105`

## English Statement

A square matrix is said to be an **X-Matrix** if **both** of the following conditions hold:

1. All the elements in the diagonals of the matrix are **non-zero**.
2. All other elements are 0.

Given a 2D integer array `grid` of size `n x n` representing a square matrix, return `true` *if* `grid` *is an X-Matrix*. Otherwise, return `false`.

**Example 1:**

![](https://assets.leetcode.com/uploads/2022/05/03/ex1.jpg)

```
Input: grid = [[2,0,0,1],[0,3,1,0],[0,5,2,0],[4,0,0,2]]
Output: true
Explanation: Refer to the diagram above. 
An X-Matrix should have the green elements (diagonals) be non-zero and the red elements be 0.
Thus, grid is an X-Matrix.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2022/05/03/ex2.jpg)

```
Input: grid = [[5,7,0],[0,3,1],[0,5,0]]
Output: false
Explanation: Refer to the diagram above.
An X-Matrix should have the green elements (diagonals) be non-zero and the red elements be 0.
Thus, grid is not an X-Matrix.
```

**Constraints:**

- `n == grid.length == grid[i].length`
- `3 <= n <= 100`
- `0 <= grid[i][j] <= 105`

## Hints

- Assuming a 0-indexed matrix, for a given cell on row i and column j, it is in a diagonal if and only if i == j or i == n - 1 - j.
- We can then iterate through the elements in the matrix to check if all the elements in the diagonals are non-zero and all other elements are zero.

## Similar Questions

- [矩阵对角线元素的和](https://leetcode.cn/problems/matrix-diagonal-sum/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def checkXMatrix(self, grid: list[list[int]]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool checkXMatrix(vector<vector<int>>& grid) {
        
    }
};
```
