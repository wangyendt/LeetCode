---
id: "3623"
slug: "count-number-of-trapezoids-i"
difficulty: "Medium"
category: "Algorithms"
tags: ["geometry","array","hash-table","math"]
ac_rate: 44.03556132908437
likes: 44
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-number-of-trapezoids-i/"
leetcode_com_url: "https://leetcode.com/problems/count-number-of-trapezoids-i/"
---

# 3623. 统计梯形的数目 I / Count Number of Trapezoids I

## 中文题目

给你一个二维整数数组 `points`，其中 `points[i] = [xi, yi]` 表示第 `i` 个点在笛卡尔平面上的坐标。

**水平梯形** 是一种凸四边形，具有 **至少一对** 水平边（即平行于 x 轴的边）。两条直线平行当且仅当它们的斜率相同。

返回可以从 `points` 中任意选择四个不同点组成的 **水平梯形** 数量。

由于答案可能非常大，请返回结果对 `109 + 7` 取余数后的值。

**示例 1：**

**输入：** points = \[\[1,0\],\[2,0\],\[3,0\],\[2,2\],\[3,2\]\]

**输出：** 3

**解释：**

![](https://assets.leetcode.com/uploads/2025/05/01/desmos-graph-6.png) ![](https://assets.leetcode.com/uploads/2025/05/01/desmos-graph-7.png) ![](https://assets.leetcode.com/uploads/2025/05/01/desmos-graph-8.png)

有三种不同方式选择四个点组成一个水平梯形：

- 使用点 `[1,0]`、`[2,0]`、`[3,2]` 和 `[2,2]`。
- 使用点 `[2,0]`、`[3,0]`、`[3,2]` 和 `[2,2]`。
- 使用点 `[1,0]`、`[3,0]`、`[3,2]` 和 `[2,2]`。

**示例 2：**

**输入：** points = \[\[0,0\],\[1,0\],\[0,1\],\[2,1\]\]

**输出：** 1

**解释：**

![](https://assets.leetcode.com/uploads/2025/04/29/desmos-graph-5.png)

只有一种方式可以组成一个水平梯形。

**提示：**

- `4 <= points.length <= 105`
- `–108 <= xi, yi <= 108`
- 所有点两两不同。

## English Statement

You are given a 2D integer array `points`, where `points[i] = [xi, yi]` represents the coordinates of the `ith` point on the Cartesian plane.

A **horizontal** **trapezoid** is a convex quadrilateral with **at least one pair** of horizontal sides (i.e. parallel to the x-axis). Two lines are parallel if and only if they have the same slope.

Return the  *number of unique* ***horizontal* *trapezoids*** that can be formed by choosing any four distinct points from `points`.

Since the answer may be very large, return it **modulo** `109 + 7`.

**Example 1:**

**Input:** points = \[\[1,0\],\[2,0\],\[3,0\],\[2,2\],\[3,2\]\]

**Output:** 3

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/05/01/desmos-graph-6.png) ![](https://assets.leetcode.com/uploads/2025/05/01/desmos-graph-7.png) ![](https://assets.leetcode.com/uploads/2025/05/01/desmos-graph-8.png)

There are three distinct ways to pick four points that form a horizontal trapezoid:

- Using points `[1,0]`, `[2,0]`, `[3,2]`, and `[2,2]`.
- Using points `[2,0]`, `[3,0]`, `[3,2]`, and `[2,2]`.
- Using points `[1,0]`, `[3,0]`, `[3,2]`, and `[2,2]`.

**Example 2:**

**Input:** points = \[\[0,0\],\[1,0\],\[0,1\],\[2,1\]\]

**Output:** 1

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/04/29/desmos-graph-5.png)

There is only one horizontal trapezoid that can be formed.

**Constraints:**

- `4 <= points.length <= 105`
- `–108 <= xi, yi <= 108`
- All points are pairwise distinct.

## Hints

- For a line parallel to the x‑axis, all its points must share the same y‑coordinate.
- Group the points by their y‑coordinate.
- Choose two distinct groups (two horizontal lines), and from each group select two points to form a trapezoid.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countTrapezoids(self, points: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countTrapezoids(vector<vector<int>>& points) {
        
    }
};
```
