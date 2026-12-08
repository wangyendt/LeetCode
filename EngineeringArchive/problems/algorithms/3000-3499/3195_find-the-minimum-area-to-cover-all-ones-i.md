---
id: "3195"
slug: "find-the-minimum-area-to-cover-all-ones-i"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","matrix"]
ac_rate: 81.20366041012625
likes: 27
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-minimum-area-to-cover-all-ones-i/"
leetcode_com_url: "https://leetcode.com/problems/find-the-minimum-area-to-cover-all-ones-i/"
---

# 3195. 包含所有 1 的最小矩形面积 I / Find the Minimum Area to Cover All Ones I

## 中文题目

给你一个二维 **二进制** 数组 `grid`。请你找出一个边在水平方向和竖直方向上、面积 **最小** 的矩形，并且满足 `grid` 中所有的 1 都在矩形的内部。

返回这个矩形可能的 **最小** 面积。

**示例 1：**

**输入：** grid = \[\[0,1,0\],\[1,0,1\]\]

**输出：** 6

**解释：**

![](https://assets.leetcode.com/uploads/2024/05/08/examplerect0.png)

这个最小矩形的高度为 2，宽度为 3，因此面积为 `2 * 3 = 6`。

**示例 2：**

**输入：** grid = \[\[0,0\],\[1,0\]\]

**输出：** 1

**解释：**

![](https://assets.leetcode.com/uploads/2024/05/08/examplerect1.png)

这个最小矩形的高度和宽度都是 1，因此面积为 `1 * 1 = 1`。

**提示：**

- `1 <= grid.length, grid[i].length <= 1000`
- `grid[i][j]` 是 0 或 1。
- 输入保证 `grid` 中至少有一个 1 。

## English Statement

You are given a 2D **binary** array `grid`. Find a rectangle with horizontal and vertical sides with the **smallest** area, such that all the 1's in `grid` lie inside this rectangle.

Return the **minimum** possible area of the rectangle.

**Example 1:**

**Input:** grid = \[\[0,1,0\],\[1,0,1\]\]

**Output:** 6

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/05/08/examplerect0.png)

The smallest rectangle has a height of 2 and a width of 3, so it has an area of `2 * 3 = 6`.

**Example 2:**

**Input:** grid = \[\[1,0\],\[0,0\]\]

**Output:** 1

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/05/08/examplerect1.png)

The smallest rectangle has both height and width 1, so its area is `1 * 1 = 1`.

**Constraints:**

- `1 <= grid.length, grid[i].length <= 1000`
- `grid[i][j]` is either 0 or 1.
- The input is generated such that there is at least one 1 in `grid`.

## Hints

- Find the minimum and maximum coordinates of a cell with a value of 1 in both directions.

## Similar Questions

- [包含全部黑色像素的最小矩形](https://leetcode.cn/problems/smallest-rectangle-enclosing-black-pixels/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def minimumArea(self, grid: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumArea(vector<vector<int>>& grid) {
        
    }
};
```
