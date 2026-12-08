---
id: "3240"
slug: "minimum-number-of-flips-to-make-binary-grid-palindromic-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","two-pointers","matrix"]
ac_rate: 53.37448559670782
likes: 46
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-number-of-flips-to-make-binary-grid-palindromic-ii/"
leetcode_com_url: "https://leetcode.com/problems/minimum-number-of-flips-to-make-binary-grid-palindromic-ii/"
---

# 3240. 最少翻转次数使二进制矩阵回文 II / Minimum Number of Flips to Make Binary Grid Palindromic II

## 中文题目

给你一个 `m x n` 的二进制矩阵 `grid` 。

如果矩阵中一行或者一列从前往后与从后往前读是一样的，那么我们称这一行或者这一列是 **回文** 的。

你可以将 `grid` 中任意格子的值 **翻转** ，也就是将格子里的值从 `0` 变成 `1` ，或者从 `1` 变成 `0` 。

请你返回 **最少** 翻转次数，使得矩阵中 **所有** 行和列都是 **回文的** ，且矩阵中 `1` 的数目可以被 `4` **整除** 。

**示例 1：**

**输入：**grid = \[\[1,0,0\],\[0,1,0\],\[0,0,1\]\]

**输出：**3

**解释：**

![](https://assets.leetcode.com/uploads/2024/08/01/image.png)

**示例 2：**

**输入：**grid = \[\[0,1\],\[0,1\],\[0,0\]\]

**输出：**2

**解释：**

![](https://assets.leetcode.com/uploads/2024/07/08/screenshot-from-2024-07-09-01-37-48.png)

**示例 3：**

**输入：**grid = \[\[1\],\[1\]\]

**输出：**2

**解释：**

![](https://assets.leetcode.com/uploads/2024/08/01/screenshot-from-2024-08-01-23-05-26.png)

**提示：**

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m * n <= 2 * 105`
- `0 <= grid[i][j] <= 1`

## English Statement

You are given an `m x n` binary matrix `grid`.

A row or column is considered **palindromic** if its values read the same forward and backward.

You can **flip** any number of cells in `grid` from `0` to `1`, or from `1` to `0`.

Return the **minimum** number of cells that need to be flipped to make **all** rows and columns **palindromic**, and the total number of `1`'s in `grid` **divisible** by `4`.

**Example 1:**

**Input:** grid = \[\[1,0,0\],\[0,1,0\],\[0,0,1\]\]

**Output:** 3

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/08/01/image.png)

**Example 2:**

**Input:** grid = \[\[0,1\],\[0,1\],\[0,0\]\]

**Output:** 2

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/07/08/screenshot-from-2024-07-09-01-37-48.png)

**Example 3:**

**Input:** grid = \[\[1\],\[1\]\]

**Output:** 2

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/08/01/screenshot-from-2024-08-01-23-05-26.png)

**Constraints:**

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m * n <= 2 * 105`
- `0 <= grid[i][j] <= 1`

## Hints

- For each `(x, y)`, find `(m - 1 - x, y)`, `(m - 1 - x, n - 1 - y)`, and `(x, n - 1 - y)`; they should be the same.
- Note that we need to specially handle the middle row (column) if the number of rows (columns) is odd.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minFlips(self, grid: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minFlips(vector<vector<int>>& grid) {
        
    }
};
```
