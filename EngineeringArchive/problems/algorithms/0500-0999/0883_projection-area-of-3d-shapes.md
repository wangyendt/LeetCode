---
id: "883"
slug: "projection-area-of-3d-shapes"
difficulty: "Easy"
category: "Algorithms"
tags: ["geometry","array","math","matrix"]
ac_rate: 77.06877634694231
likes: 159
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/projection-area-of-3d-shapes/"
leetcode_com_url: "https://leetcode.com/problems/projection-area-of-3d-shapes/"
---

# 883. 三维形体投影面积 / Projection Area of 3D Shapes

## 中文题目

在 `n x n` 的网格 `grid` 中，我们放置了一些与 x，y，z 三轴对齐的 `1 x 1 x 1` 立方体。

每个值 `v = grid[i][j]` 表示有一列 `v` 个正方体叠放在格子 `(i, j)` 上。

现在，我们查看这些立方体在 `xy` 、`yz` 和 `zx` 平面上的*投影*。

**投影** 就像影子，将 **三维** 形体映射到一个 **二维** 平面上。从顶部、前面和侧面看立方体时，我们会看到“影子”。

返回 *所有三个投影的总面积* 。

**示例 1：**

![](https://s3-lc-upload.s3.amazonaws.com/uploads/2018/08/02/shadow.png)

```
输入：[[1,2],[3,4]]
输出：17
解释：这里有该形体在三个轴对齐平面上的三个投影(“阴影部分”)。
```

**示例 2:**

```
输入：grid = [[2]]
输出：5
```

**示例 3：**

```
输入：[[1,0],[0,2]]
输出：8
```

**提示：**

- `n == grid.length == grid[i].length`
- `1 <= n <= 50`
- `0 <= grid[i][j] <= 50`

## English Statement

You are given an `n x n` `grid` where we place some `1 x 1 x 1` cubes that are axis-aligned with the `x`, `y`, and `z` axes.

Each value `v = grid[i][j]` represents a tower of `v` cubes placed on top of the cell `(i, j)`.

We view the projection of these cubes onto the `xy`, `yz`, and `zx` planes.

A **projection** is like a shadow, that maps our **3-dimensional** figure to a **2-dimensional** plane. We are viewing the "shadow" when looking at the cubes from the top, the front, and the side.

Return *the total area of all three projections*.

**Example 1:**

![](https://s3-lc-upload.s3.amazonaws.com/uploads/2018/08/02/shadow.png)

```
Input: grid = [[1,2],[3,4]]
Output: 17
Explanation: Here are the three projections ("shadows") of the shape made with each axis-aligned plane.
```

**Example 2:**

```
Input: grid = [[2]]
Output: 5
```

**Example 3:**

```
Input: grid = [[1,0],[0,2]]
Output: 8
```

**Constraints:**

- `n == grid.length == grid[i].length`
- `1 <= n <= 50`
- `0 <= grid[i][j] <= 50`

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def projectionArea(self, grid: list[list[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int projectionArea(vector<vector<int>>& grid) {
        
    }
};
```
