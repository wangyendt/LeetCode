---
id: "3197"
slug: "find-the-minimum-area-to-cover-all-ones-ii"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","enumeration","matrix"]
ac_rate: 56.74562306900103
likes: 36
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-minimum-area-to-cover-all-ones-ii/"
leetcode_com_url: "https://leetcode.com/problems/find-the-minimum-area-to-cover-all-ones-ii/"
---

# 3197. 包含所有 1 的最小矩形面积 II / Find the Minimum Area to Cover All Ones II

## 中文题目

给你一个二维 **二进制** 数组 `grid`。你需要找到 3 个 **不重叠**、面积 **非零** 、边在水平方向和竖直方向上的矩形，并且满足 `grid` 中所有的 1 都在这些矩形的内部。

返回这些矩形面积之和的 **最小** 可能值。

**注意**，这些矩形可以相接。

**示例 1：**

**输入：** grid = \[\[1,0,1\],\[1,1,1\]\]

**输出：** 5

**解释：**

![](https://assets.leetcode.com/uploads/2024/05/14/example0rect21.png)

- 位于 `(0, 0)` 和 `(1, 0)` 的 1 被一个面积为 2 的矩形覆盖。
- 位于 `(0, 2)` 和 `(1, 2)` 的 1 被一个面积为 2 的矩形覆盖。
- 位于 `(1, 1)` 的 1 被一个面积为 1 的矩形覆盖。

**示例 2：**

**输入：** grid = \[\[1,0,1,0\],\[0,1,0,1\]\]

**输出：** 5

**解释：**

![](https://assets.leetcode.com/uploads/2024/05/14/example1rect2.png)

- 位于 `(0, 0)` 和 `(0, 2)` 的 1 被一个面积为 3 的矩形覆盖。
- 位于 `(1, 1)` 的 1 被一个面积为 1 的矩形覆盖。
- 位于 `(1, 3)` 的 1 被一个面积为 1 的矩形覆盖。

**提示：**

- `1 <= grid.length, grid[i].length <= 30`
- `grid[i][j]` 是 0 或 1。
- 输入保证 `grid` 中至少有三个 1 。

## English Statement

You are given a 2D **binary** array `grid`. You need to find 3 **non-overlapping** rectangles having **non-zero** areas with horizontal and vertical sides such that all the 1's in `grid` lie inside these rectangles.

Return the **minimum** possible sum of the area of these rectangles.

**Note** that the rectangles are allowed to touch.

**Example 1:**

**Input:** grid = \[\[1,0,1\],\[1,1,1\]\]

**Output:** 5

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/05/14/example0rect21.png)

- The 1's at `(0, 0)` and `(1, 0)` are covered by a rectangle of area 2.
- The 1's at `(0, 2)` and `(1, 2)` are covered by a rectangle of area 2.
- The 1 at `(1, 1)` is covered by a rectangle of area 1.

**Example 2:**

**Input:** grid = \[\[1,0,1,0\],\[0,1,0,1\]\]

**Output:** 5

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/05/14/example1rect2.png)

- The 1's at `(0, 0)` and `(0, 2)` are covered by a rectangle of area 3.
- The 1 at `(1, 1)` is covered by a rectangle of area 1.
- The 1 at `(1, 3)` is covered by a rectangle of area 1.

**Constraints:**

- `1 <= grid.length, grid[i].length <= 30`
- `grid[i][j]` is either 0 or 1.
- The input is generated such that there are at least three 1's in `grid`.

## Hints

- Consider covering using 2 rectangles. As the rectangles don’t overlap, one of the rectangles must either be vertically above or horizontally left to the other.
- To find the minimum area, check all possible vertical and horizontal splits.
- For 3 rectangles, extend the idea to first covering using one rectangle, and then try splitting leftover ones both horizontally and vertically.

## Similar Questions

- [包含全部黑色像素的最小矩形](https://leetcode.cn/problems/smallest-rectangle-enclosing-black-pixels/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def minimumSum(self, grid: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumSum(vector<vector<int>>& grid) {
        
    }
};
```
