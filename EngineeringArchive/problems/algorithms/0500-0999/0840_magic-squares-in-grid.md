---
id: "840"
slug: "magic-squares-in-grid"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","math","matrix"]
ac_rate: 42.92399607864898
likes: 91
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/magic-squares-in-grid/"
leetcode_com_url: "https://leetcode.com/problems/magic-squares-in-grid/"
---

# 840. 矩阵中的幻方 / Magic Squares In Grid

## 中文题目

`3 x 3` 的幻方是一个填充有 **从 `1` 到 `9`**  的不同数字的 `3 x 3` 矩阵，其中每行，每列以及两条对角线上的各数之和都相等。

给定一个由整数组成的`row x col` 的 `grid`，其中有多少个 `3 × 3` 的 “幻方” 子矩阵？

注意：虽然幻方只能包含 1 到 9 的数字，但 `grid` 可以包含最多15的数字。

**示例 1：**

![](https://assets.leetcode.com/uploads/2020/09/11/magic_main.jpg)

```
输入: grid = [[4,3,8,4],[9,5,1,9],[2,7,6,2]
输出: 1
解释: 
下面的子矩阵是一个 3 x 3 的幻方：

而这一个不是：

总的来说，在本示例所给定的矩阵中只有一个 3 x 3 的幻方子矩阵。
```

**示例 2:**

```
输入: grid = [[8]]
输出: 0
```

**提示:**

- `row == grid.length`
- `col == grid[i].length`
- `1 <= row, col <= 10`
- `0 <= grid[i][j] <= 15`

## English Statement

A `3 x 3` **magic square** is a `3 x 3` grid filled with distinct numbers **from** 1 **to** 9 such that each row, column, and both diagonals all have the same sum.

Given a `row x col` `grid` of integers, how many `3 x 3` magic square subgrids are there?

Note: while a magic square can only contain numbers from 1 to 9, `grid` may contain numbers up to 15.

**Example 1:**

![](https://assets.leetcode.com/uploads/2020/09/11/magic_main.jpg)

```
Input: grid = [[4,3,8,4],[9,5,1,9],[2,7,6,2]]
Output: 1
Explanation: 
The following subgrid is a 3 x 3 magic square:

while this one is not:

In total, there is only one magic square inside the given grid.
```

**Example 2:**

```
Input: grid = [[8]]
Output: 0
```

**Constraints:**

- `row == grid.length`
- `col == grid[i].length`
- `1 <= row, col <= 10`
- `0 <= grid[i][j] <= 15`

## Hints

_No hints available._

## Similar Questions

- [最大的幻方](https://leetcode.cn/problems/largest-magic-square/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def numMagicSquaresInside(self, grid: list[list[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numMagicSquaresInside(vector<vector<int>>& grid) {
        
    }
};
```
