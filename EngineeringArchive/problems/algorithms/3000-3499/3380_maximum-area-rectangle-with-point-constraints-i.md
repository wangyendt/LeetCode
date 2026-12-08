---
id: "3380"
slug: "maximum-area-rectangle-with-point-constraints-i"
difficulty: "Medium"
category: "Algorithms"
tags: ["binary-indexed-tree","segment-tree","geometry","array","math","enumeration","sorting"]
ac_rate: 54.02567094515753
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-area-rectangle-with-point-constraints-i/"
leetcode_com_url: "https://leetcode.com/problems/maximum-area-rectangle-with-point-constraints-i/"
---

# 3380. 用点构造面积最大的矩形 I / Maximum Area Rectangle With Point Constraints I

## 中文题目

给你一个数组 `points`，其中 `points[i] = [xi, yi]` 表示无限平面上一点的坐标。

你的任务是找出满足以下条件的矩形可能的 **最大** 面积：

- 矩形的四个顶点必须是数组中的 **四个** 点。
- 矩形的内部或边界上 **不能** 包含任何其他点。
- 矩形的边与坐标轴 **平行** 。

返回可以获得的 **最大面积** ，如果无法形成这样的矩形，则返回 -1。

**示例 1：**

**输入：** points = \[\[1,1\],\[1,3\],\[3,1\],\[3,3\]\]

**输出：**4

**解释：**

**![Example 1 diagram](https://assets.leetcode.com/uploads/2026/02/23/3380_ex0.png)**

我们可以用这 4 个点作为顶点构成一个矩形，并且矩形内部或边界上没有其他点。因此，最大面积为 4 。

**示例 2：**

**输入：** points = \[\[1,1\],\[1,3\],\[3,1\],\[3,3\],\[2,2\]\]

**输出：**-1

**解释：**

**![Example 2 diagram](https://assets.leetcode.com/uploads/2026/02/23/3380_ex1.png)**

唯一一组可能构成矩形的点为 `[1,1], [1,3], [3,1]` 和 `[3,3]`，但点 `[2,2]` 总是位于矩形内部。因此，返回 -1 。

**示例 3：**

**输入：** points = \[\[1,1\],\[1,3\],\[3,1\],\[3,3\],\[1,2\],\[3,2\]\]

**输出：**2

**解释：**

**![Example 3 diagram](https://assets.leetcode.com/uploads/2026/02/23/3380_ex2.png)**

点 `[1,3], [1,2], [3,2], [3,3]` 可以构成面积最大的矩形，面积为 2。此外，点 `[1,1], [1,2], [3,1], [3,2]` 也可以构成一个符合题目要求的矩形，面积相同。

**提示：**

- `1 <= points.length <= 10`
- `points[i].length == 2`
- `0 <= xi, yi <= 100`
- 给定的所有点都是 **唯一** 的。

## English Statement

You are given an array `points` where `points[i] = [xi, yi]` represents the coordinates of a point on an infinite plane.

Your task is to find the **maximum** area of a rectangle that:

- Can be formed using **four** of these points as its corners.
- Does **not** contain any other point inside or on its border.
- Has its edges **parallel** to the axes.

Return the **maximum area** that you can obtain or -1 if no such rectangle is possible.

**Example 1:**

**Input:** points = \[\[1,1\],\[1,3\],\[3,1\],\[3,3\]\]

**Output:** 4

**Explanation:**

**![Example 1 diagram](https://assets.leetcode.com/uploads/2026/02/23/3380_ex0.png)**

We can make a rectangle with these 4 points as corners and there is no other point that lies inside or on the border. Hence, the maximum possible area would be 4.

**Example 2:**

**Input:** points = \[\[1,1\],\[1,3\],\[3,1\],\[3,3\],\[2,2\]\]

**Output:** -1

**Explanation:**

**![Example 2 diagram](https://assets.leetcode.com/uploads/2026/02/23/3380_ex1.png)**

There is only one rectangle possible is with points `[1,1], [1,3], [3,1]` and `[3,3]` but `[2,2]` will always lie inside it. Hence, returning -1.

**Example 3:**

**Input:** points = \[\[1,1\],\[1,3\],\[3,1\],\[3,3\],\[1,2\],\[3,2\]\]

**Output:** 2

**Explanation:**

**![Example 3 diagram](https://assets.leetcode.com/uploads/2026/02/23/3380_ex2.png)**

The maximum area rectangle is formed by the points `[1,3], [1,2], [3,2], [3,3]`, which has an area of 2. Additionally, the points `[1,1], [1,2], [3,1], [3,2]` also form a valid rectangle with the same area.

**Constraints:**

- `1 <= points.length <= 10`
- `points[i].length == 2`
- `0 <= xi, yi <= 100`
- All the given points are **unique**.

## Hints

- If `(x1, y1)` and `(x2, y2)` are two opposite corners of a rectangle, then the other two would be `(x1, y2)` and `(x2, y1)`.
- Fix two points and find the other two using a set data structure.
- After determining the rectangle, iterate through the array of points to ensure no point lies on the rectangle’s border or within its interior.

## Similar Questions

- [最小面积矩形](https://leetcode.cn/problems/minimum-area-rectangle/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maxRectangleArea(self, points: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxRectangleArea(vector<vector<int>>& points) {
        
    }
};
```
