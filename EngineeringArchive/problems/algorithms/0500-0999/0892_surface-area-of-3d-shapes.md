---
id: "892"
slug: "surface-area-of-3d-shapes"
difficulty: "Easy"
category: "Algorithms"
tags: ["geometry","array","math","matrix"]
ac_rate: 65.95694899391671
likes: 203
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/surface-area-of-3d-shapes/"
leetcode_com_url: "https://leetcode.com/problems/surface-area-of-3d-shapes/"
---

# 892. 三维形体的表面积 / Surface Area of 3D Shapes

## 中文题目

给你一个 `n * n` 的网格 `grid` ，上面放置着一些 `1 x 1 x 1` 的正方体。每个值 `v = grid[i][j]` 表示 `v` 个正方体叠放在对应单元格 `(i, j)` 上。

放置好正方体后，任何直接相邻的正方体都会互相粘在一起，形成一些不规则的三维形体。

请你返回最终这些形体的总表面积。

**注意：**每个形体的底面也需要计入表面积中。

**示例 1：**

![](https://assets.leetcode.com/uploads/2021/01/08/tmp-grid2.jpg)

```
输入：grid = [[1,2],[3,4]]
输出：34
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2021/01/08/tmp-grid4.jpg)

```
输入：grid = [[1,1,1],[1,0,1],[1,1,1]]
输出：32
```

**示例 3：**

![](https://assets.leetcode.com/uploads/2021/01/08/tmp-grid5.jpg)

```
输入：grid = [[2,2,2],[2,1,2],[2,2,2]]
输出：46
```

**提示：**

- `n == grid.length`
- `n == grid[i].length`
- `1 <= n <= 50`
- `0 <= grid[i][j] <= 50`

## English Statement

You are given an `n x n` `grid` where you have placed some `1 x 1 x 1` cubes. Each value `v = grid[i][j]` represents a tower of `v` cubes placed on top of cell `(i, j)`.

After placing these cubes, you have decided to glue any directly adjacent cubes to each other, forming several irregular 3D shapes.

Return *the total surface area of the resulting shapes*.

**Note:** The bottom face of each shape counts toward its surface area.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/01/08/tmp-grid2.jpg)

```
Input: grid = [[1,2],[3,4]]
Output: 34
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2021/01/08/tmp-grid4.jpg)

```
Input: grid = [[1,1,1],[1,0,1],[1,1,1]]
Output: 32
```

**Example 3:**

![](https://assets.leetcode.com/uploads/2021/01/08/tmp-grid5.jpg)

```
Input: grid = [[2,2,2],[2,1,2],[2,2,2]]
Output: 46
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
    def surfaceArea(self, grid: list[list[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int surfaceArea(vector<vector<int>>& grid) {
        
    }
};
```
