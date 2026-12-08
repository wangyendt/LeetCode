---
id: "3239"
slug: "minimum-number-of-flips-to-make-binary-grid-palindromic-i"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","two-pointers","matrix"]
ac_rate: 86.65088651690411
likes: 36
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-number-of-flips-to-make-binary-grid-palindromic-i/"
leetcode_com_url: "https://leetcode.com/problems/minimum-number-of-flips-to-make-binary-grid-palindromic-i/"
---

# 3239. 最少翻转次数使二进制矩阵回文 I / Minimum Number of Flips to Make Binary Grid Palindromic I

## 中文题目

给你一个 `m x n` 的二进制矩阵 `grid` 。

如果矩阵中一行或者一列从前往后与从后往前读是一样的，那么我们称这一行或者这一列是 **回文** 的。

你可以将 `grid` 中任意格子的值 **翻转** ，也就是将格子里的值从 `0` 变成 `1` ，或者从 `1` 变成 `0` 。

请你返回 **最少** 翻转次数，使得矩阵 **要么** 所有行是 **回文的** ，要么所有列是 **回文的** 。

**示例 1：**

**输入：**grid = \[\[1,0,0\],\[0,0,0\],\[0,0,1\]\]

**输出：**2

**解释：**

![](https://assets.leetcode.com/uploads/2024/07/07/screenshot-from-2024-07-08-00-20-10.png)

将高亮的格子翻转，得到所有行都是回文的。

**示例 2：**

**输入：**grid = \[\[0,1\],\[0,1\],\[0,0\]\]

**输出：**1

**解释：**

![](https://assets.leetcode.com/uploads/2024/07/07/screenshot-from-2024-07-08-00-31-23.png)

将高亮的格子翻转，得到所有列都是回文的。

**示例 3：**

**输入：**grid = \[\[1\],\[0\]\]

**输出：**0

**解释：**

所有行已经是回文的。

**提示：**

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m * n <= 2 * 105`
- `0 <= grid[i][j] <= 1`

## English Statement

You are given an `m x n` binary matrix `grid`.

A row or column is considered **palindromic** if its values read the same forward and backward.

You can **flip** any number of cells in `grid` from `0` to `1`, or from `1` to `0`.

Return the **minimum** number of cells that need to be flipped to make **either** all rows **palindromic** or all columns **palindromic**.

**Example 1:**

**Input:** grid = \[\[1,0,0\],\[0,0,0\],\[0,0,1\]\]

**Output:** 2

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/07/07/screenshot-from-2024-07-08-00-20-10.png)

Flipping the highlighted cells makes all the rows palindromic.

**Example 2:**

**Input:** grid = \[\[0,1\],\[0,1\],\[0,0\]\]

**Output:** 1

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/07/07/screenshot-from-2024-07-08-00-31-23.png)

Flipping the highlighted cell makes all the columns palindromic.

**Example 3:**

**Input:** grid = \[\[1\],\[0\]\]

**Output:** 0

**Explanation:**

All rows are already palindromic.

**Constraints:**

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m * n <= 2 * 105`
- `0 <= grid[i][j] <= 1`

## Hints

- We need to perform the operation only when the equivalent element of `i` from the back is not equal.

## Similar Questions

- [得到回文串的最少操作次数](https://leetcode.cn/problems/minimum-number-of-moves-to-make-palindrome/) (Hard)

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
