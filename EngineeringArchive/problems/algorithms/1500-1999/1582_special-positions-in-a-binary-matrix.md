---
id: "1582"
slug: "special-positions-in-a-binary-matrix"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","matrix"]
ac_rate: 70.26205576163696
likes: 126
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/special-positions-in-a-binary-matrix/"
leetcode_com_url: "https://leetcode.com/problems/special-positions-in-a-binary-matrix/"
---

# 1582. 二进制矩阵中的特殊位置 / Special Positions in a Binary Matrix

## 中文题目

给定一个 `m x n` 的二进制矩阵 `mat`，返回矩阵 `mat` 中特殊位置的数量。

如果位置 `(i, j)` 满足 `mat[i][j] == 1` 并且行 `i` 与列 `j` 中的所有其他元素都是 `0`（行和列的下标从 **0** 开始计数），那么它被称为 **特殊** 位置。

**示例 1：**

![](https://assets.leetcode.com/uploads/2021/12/23/special1.jpg)

```
输入：mat = [[1,0,0],[0,0,1],[1,0,0]]
输出：1
解释：位置 (1, 2) 是一个特殊位置，因为 mat[1][2] == 1 且第 1 行和第 2 列的其他所有元素都是 0。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2021/12/24/special-grid.jpg)

```
输入：mat = [[1,0,0],[0,1,0],[0,0,1]]
输出：3
解释：位置 (0, 0)，(1, 1) 和 (2, 2) 都是特殊位置。
```

**提示：**

- `m == mat.length`
- `n == mat[i].length`
- `1 <= m, n <= 100`
- `mat[i][j]` 是 `0` 或 `1`。

## English Statement

Given an `m x n` binary matrix `mat`, return *the number of special positions in* `mat`*.*

A position `(i, j)` is called **special** if `mat[i][j] == 1` and all other elements in row `i` and column `j` are `0` (rows and columns are **0-indexed**).

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/12/23/special1.jpg)

```
Input: mat = [[1,0,0],[0,0,1],[1,0,0]]
Output: 1
Explanation: (1, 2) is a special position because mat[1][2] == 1 and all other elements in row 1 and column 2 are 0.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2021/12/24/special-grid.jpg)

```
Input: mat = [[1,0,0],[0,1,0],[0,0,1]]
Output: 3
Explanation: (0, 0), (1, 1) and (2, 2) are special positions.
```

**Constraints:**

- `m == mat.length`
- `n == mat[i].length`
- `1 <= m, n <= 100`
- `mat[i][j]` is either `0` or `1`.

## Hints

- Keep track of 1s in each row and in each column. Then while iterating over matrix, if the current position is 1 and current row as well as current column contains exactly one occurrence of 1.

## Similar Questions

- [行和列中一和零的差值](https://leetcode.cn/problems/difference-between-ones-and-zeros-in-row-and-column/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def numSpecial(self, mat: list[list[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numSpecial(vector<vector<int>>& mat) {
        
    }
};
```
