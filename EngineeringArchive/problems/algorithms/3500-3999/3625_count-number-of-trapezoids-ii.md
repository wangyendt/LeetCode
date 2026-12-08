---
id: "3625"
slug: "count-number-of-trapezoids-ii"
difficulty: "Hard"
category: "Algorithms"
tags: ["geometry","array","hash-table","math"]
ac_rate: 47.722267300336156
likes: 24
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-number-of-trapezoids-ii/"
leetcode_com_url: "https://leetcode.com/problems/count-number-of-trapezoids-ii/"
---

# 3625. 统计梯形的数目 II / Count Number of Trapezoids II

## 中文题目

给你一个二维整数数组 `points`，其中 `points[i] = [xi, yi]` 表示第 `i` 个点在笛卡尔平面上的坐标。

返回可以从 `points` 中任意选择四个不同点组成的梯形的数量。

**梯形** 是一种凸四边形，具有 **至少一对** 平行边。两条直线平行当且仅当它们的斜率相同。

**示例 1：**

**输入：** points = \[\[-3,2\],\[3,0\],\[2,3\],\[3,2\],\[2,-3\]\]

**输出：** 2

**解释：**

![](https://assets.leetcode.com/uploads/2025/04/29/desmos-graph-4.png) ![](https://assets.leetcode.com/uploads/2025/04/29/desmos-graph-3.png)

有两种不同方式选择四个点组成一个梯形：

- 点 `[-3,2], [2,3], [3,2], [2,-3]` 组成一个梯形。
- 点 `[2,3], [3,2], [3,0], [2,-3]` 组成另一个梯形。

**示例 2：**

**输入：** points = \[\[0,0\],\[1,0\],\[0,1\],\[2,1\]\]

**输出：** 1

**解释：**

![](https://assets.leetcode.com/uploads/2025/04/29/desmos-graph-5.png)

只有一种方式可以组成一个梯形。

**提示：**

- `4 <= points.length <= 500`
- `–1000 <= xi, yi <= 1000`
- 所有点两两不同。

## English Statement

You are given a 2D integer array `points` where `points[i] = [xi, yi]` represents the coordinates of the `ith` point on the Cartesian plane.

Return *the number of unique* *trapezoids* that can be formed by choosing any four distinct points from `points`.

A **trapezoid** is a convex quadrilateral with **at least one pair** of parallel sides. Two lines are parallel if and only if they have the same slope.

**Example 1:**

**Input:** points = \[\[-3,2\],\[3,0\],\[2,3\],\[3,2\],\[2,-3\]\]

**Output:** 2

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/04/29/desmos-graph-4.png) ![](https://assets.leetcode.com/uploads/2025/04/29/desmos-graph-3.png)

There are two distinct ways to pick four points that form a trapezoid:

- The points `[-3,2], [2,3], [3,2], [2,-3]` form one trapezoid.
- The points `[2,3], [3,2], [3,0], [2,-3]` form another trapezoid.

**Example 2:**

**Input:** points = \[\[0,0\],\[1,0\],\[0,1\],\[2,1\]\]

**Output:** 1

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/04/29/desmos-graph-5.png)

There is only one trapezoid which can be formed.

**Constraints:**

- `4 <= points.length <= 500`
- `–1000 <= xi, yi <= 1000`
- All points are pairwise distinct.

## Hints

- Hash every point-pair by its reduced slope `(dy,dx)` (normalize with GCD and fix signs).
- In each slope-bucket of size `k`, there are `C(k,2)` ways to pick two segments as the trapezoid's parallel bases.
- Skip any base-pair that shares an endpoint since it would not form a quadrilateral.
- Subtract one count for each parallelogram. Each parallelogram was counted once for each of its two parallel-side pairs, so after subtracting once, every quadrilateral with at least one pair of parallel sides, including parallelograms, contributes exactly one to the final total.
- Final answer = total valid base-pairs minus parallelogram overcounts.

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
