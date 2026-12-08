---
id: "3242"
slug: "design-neighbor-sum-service"
difficulty: "Easy"
category: "Algorithms"
tags: ["design","array","hash-table","matrix","simulation"]
ac_rate: 84.29278457931753
likes: 25
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/design-neighbor-sum-service/"
leetcode_com_url: "https://leetcode.com/problems/design-neighbor-sum-service/"
---

# 3242. 设计相邻元素求和服务 / Design Neighbor Sum Service

## 中文题目

给你一个 `n x n` 的二维数组 `grid`，它包含范围 `[0, n2 - 1]` 内的**不重复**元素。

实现 `neighborSum` 类：

- `neighborSum(int [][]grid)` 初始化对象。
- `int adjacentSum(int value)` 返回在 `grid` 中与 `value` 相邻的元素之**和**，相邻指的是与 `value` 在上、左、右或下的元素。
- `int diagonalSum(int value)` 返回在 `grid` 中与 `value` 对角线相邻的元素之**和**，对角线相邻指的是与 `value` 在左上、右上、左下或右下的元素。

![](https://assets.leetcode.com/uploads/2024/06/24/design.png)

**示例 1：**

**输入：**

\["neighborSum", "adjacentSum", "adjacentSum", "diagonalSum", "diagonalSum"\]

\[\[\[\[0, 1, 2\], \[3, 4, 5\], \[6, 7, 8\]\]\], \[1\], \[4\], \[4\], \[8\]\]

**输出：** \[null, 6, 16, 16, 4\]

**解释：**

**![](https://assets.leetcode.com/uploads/2024/06/24/designexample0.png)**

- 1 的相邻元素是 0、2 和 4。
- 4 的相邻元素是 1、3、5 和 7。
- 4 的对角线相邻元素是 0、2、6 和 8。
- 8 的对角线相邻元素是 4。

**示例 2：**

**输入：**

\["neighborSum", "adjacentSum", "diagonalSum"\]

\[\[\[\[1, 2, 0, 3\], \[4, 7, 15, 6\], \[8, 9, 10, 11\], \[12, 13, 14, 5\]\]\], \[15\], \[9\]\]

**输出：** \[null, 23, 45\]

**解释：**

**![](https://assets.leetcode.com/uploads/2024/06/24/designexample2.png)**

- 15 的相邻元素是 0、10、7 和 6。
- 9 的对角线相邻元素是 4、12、14 和 15。

**提示：**

- `3 <= n == grid.length == grid[0].length <= 10`
- `0 <= grid[i][j] <= n2 - 1`
- 所有 `grid[i][j]` 值均不重复。
- `adjacentSum` 和 `diagonalSum` 中的 `value` 均在范围 `[0, n2 - 1]` 内。
- 最多会调用 `adjacentSum` 和 `diagonalSum` 总共 `2 * n2` 次。

## English Statement

You are given a `n x n` 2D array `grid` containing **distinct** elements in the range `[0, n2 - 1]`.

Implement the `NeighborSum` class:

- `NeighborSum(int [][]grid)` initializes the object.
- `int adjacentSum(int value)` returns the **sum** of elements which are adjacent neighbors of `value`, that is either to the top, left, right, or bottom of `value` in `grid`.
- `int diagonalSum(int value)` returns the **sum** of elements which are diagonal neighbors of `value`, that is either to the top-left, top-right, bottom-left, or bottom-right of `value` in `grid`.

![](https://assets.leetcode.com/uploads/2024/06/24/design.png)

**Example 1:**

**Input:**

\["NeighborSum", "adjacentSum", "adjacentSum", "diagonalSum", "diagonalSum"\]

\[\[\[\[0, 1, 2\], \[3, 4, 5\], \[6, 7, 8\]\]\], \[1\], \[4\], \[4\], \[8\]\]

**Output:** \[null, 6, 16, 16, 4\]

**Explanation:**

**![](https://assets.leetcode.com/uploads/2024/06/24/designexample0.png)**

- The adjacent neighbors of 1 are 0, 2, and 4.
- The adjacent neighbors of 4 are 1, 3, 5, and 7.
- The diagonal neighbors of 4 are 0, 2, 6, and 8.
- The diagonal neighbor of 8 is 4.

**Example 2:**

**Input:**

\["NeighborSum", "adjacentSum", "diagonalSum"\]

\[\[\[\[1, 2, 0, 3\], \[4, 7, 15, 6\], \[8, 9, 10, 11\], \[12, 13, 14, 5\]\]\], \[15\], \[9\]\]

**Output:** \[null, 23, 45\]

**Explanation:**

**![](https://assets.leetcode.com/uploads/2024/06/24/designexample2.png)**

- The adjacent neighbors of 15 are 0, 10, 7, and 6.
- The diagonal neighbors of 9 are 4, 12, 14, and 15.

**Constraints:**

- `3 <= n == grid.length == grid[0].length <= 10`
- `0 <= grid[i][j] <= n2 - 1`
- All `grid[i][j]` are distinct.
- `value` in `adjacentSum` and `diagonalSum` will be in the range `[0, n2 - 1]`.
- At most `2 * n2` calls will be made to `adjacentSum` and `diagonalSum`.

## Hints

- Find the cell `(i, j)` in which the element is present.
- You can store the coordinates for each value.

## Similar Questions

- [矩阵区域和](https://leetcode.cn/problems/matrix-block-sum/) (Medium)
- [构造元素不等于两相邻元素平均值的数组](https://leetcode.cn/problems/array-with-elements-not-equal-to-average-of-neighbors/) (Medium)

## Python3 Starter Code

```python
class NeighborSum:

    def __init__(self, grid: List[List[int]]):
        

    def adjacentSum(self, value: int) -> int:
        

    def diagonalSum(self, value: int) -> int:
        


# Your NeighborSum object will be instantiated and called as such:
# obj = NeighborSum(grid)
# param_1 = obj.adjacentSum(value)
# param_2 = obj.diagonalSum(value)
```

## C++ Starter Code

```cpp
class NeighborSum {
public:
    NeighborSum(vector<vector<int>>& grid) {
        
    }
    
    int adjacentSum(int value) {
        
    }
    
    int diagonalSum(int value) {
        
    }
};

/**
 * Your NeighborSum object will be instantiated and called as such:
 * NeighborSum* obj = new NeighborSum(grid);
 * int param_1 = obj->adjacentSum(value);
 * int param_2 = obj->diagonalSum(value);
 */
```
