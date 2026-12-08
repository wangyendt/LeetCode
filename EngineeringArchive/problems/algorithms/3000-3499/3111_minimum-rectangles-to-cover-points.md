---
id: "3111"
slug: "minimum-rectangles-to-cover-points"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","sorting"]
ac_rate: 78.09796551518406
likes: 28
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-rectangles-to-cover-points/"
leetcode_com_url: "https://leetcode.com/problems/minimum-rectangles-to-cover-points/"
---

# 3111. 覆盖所有点的最少矩形数目 / Minimum Rectangles to Cover Points

## 中文题目

给你一个二维整数数组 `point` ，其中 `points[i] = [xi, yi]` 表示二维平面内的一个点。同时给你一个整数 `w` 。你需要用矩形 **覆盖所有** 点。

每个矩形的左下角在某个点 `(x1, 0)` 处，且右上角在某个点 `(x2, y2)` 处，其中 `x1 <= x2` 且 `y2 >= 0` ，同时对于每个矩形都 **必须** 满足 `x2 - x1 <= w` 。

如果一个点在矩形内或者在边上，我们说这个点被矩形覆盖了。

请你在确保每个点都 **至少** 被一个矩形覆盖的前提下，**最少** 需要多少个矩形。

**注意：**一个点可以被多个矩形覆盖。

**示例 1：**

![](https://assets.leetcode.com/uploads/2024/03/04/screenshot-from-2024-03-04-20-33-05.png)

**输入：**points = \[\[2,1\],\[1,0\],\[1,4\],\[1,8\],\[3,5\],\[4,6\]\], w = 1

**输出：**2

**解释：**

上图展示了一种可行的矩形放置方案：

- 一个矩形的左下角在 `(1, 0)` ，右上角在 `(2, 8)` 。
- 一个矩形的左下角在 `(3, 0)` ，右上角在 `(4, 8)` 。

**示例 2：**

![](https://assets.leetcode.com/uploads/2024/03/04/screenshot-from-2024-03-04-18-59-12.png)

**输入：**points = \[\[0,0\],\[1,1\],\[2,2\],\[3,3\],\[4,4\],\[5,5\],\[6,6\]\], w = 2

**输出：**3

**解释：**

上图展示了一种可行的矩形放置方案：

- 一个矩形的左下角在 `(0, 0)` ，右上角在 `(2, 2)` 。
- 一个矩形的左下角在 `(3, 0)` ，右上角在 `(5, 5)` 。
- 一个矩形的左下角在 `(6, 0)` ，右上角在 `(6, 6)` 。

**示例 3：**

![](https://assets.leetcode.com/uploads/2024/03/04/screenshot-from-2024-03-04-20-24-03.png)

**输入：**points = \[\[2,3\],\[1,2\]\], w = 0

**输出：**2

**解释：**

上图展示了一种可行的矩形放置方案：

- 一个矩形的左下角在 `(1, 0)` ，右上角在 `(1, 2)` 。
- 一个矩形的左下角在 `(2, 0)` ，右上角在 `(2, 3)` 。

**提示：**

- `1 <= points.length <= 105`
- `points[i].length == 2`
- `0 <= xi == points[i][0] <= 109`
- `0 <= yi == points[i][1] <= 109`
- `0 <= w <= 109`
- 所有点坐标 `(xi, yi)` 互不相同。

## English Statement

You are given a 2D integer array `points`, where `points[i] = [xi, yi]`. You are also given an integer `w`. Your task is to **cover** **all** the given points with rectangles.

Each rectangle has its lower end at some point `(x1, 0)` and its upper end at some point `(x2, y2)`, where `x1 <= x2`, `y2 >= 0`, and the condition `x2 - x1 <= w` **must** be satisfied for each rectangle.

A point is considered covered by a rectangle if it lies within or on the boundary of the rectangle.

Return an integer denoting the **minimum** number of rectangles needed so that each point is covered by **at least one** rectangle*.*

**Note:** A point may be covered by more than one rectangle.

**Example 1:**

![](https://assets.leetcode.com/uploads/2024/03/04/screenshot-from-2024-03-04-20-33-05.png)

**Input:** points = \[\[2,1\],\[1,0\],\[1,4\],\[1,8\],\[3,5\],\[4,6\]\], w = 1

**Output:** 2

**Explanation:**

The image above shows one possible placement of rectangles to cover the points:

- A rectangle with a lower end at `(1, 0)` and its upper end at `(2, 8)`
- A rectangle with a lower end at `(3, 0)` and its upper end at `(4, 8)`

**Example 2:**

![](https://assets.leetcode.com/uploads/2024/03/04/screenshot-from-2024-03-04-18-59-12.png)

**Input:** points = \[\[0,0\],\[1,1\],\[2,2\],\[3,3\],\[4,4\],\[5,5\],\[6,6\]\], w = 2

**Output:** 3

**Explanation:**

The image above shows one possible placement of rectangles to cover the points:

- A rectangle with a lower end at `(0, 0)` and its upper end at `(2, 2)`
- A rectangle with a lower end at `(3, 0)` and its upper end at `(5, 5)`
- A rectangle with a lower end at `(6, 0)` and its upper end at `(6, 6)`

**Example 3:**

![](https://assets.leetcode.com/uploads/2024/03/04/screenshot-from-2024-03-04-20-24-03.png)

**Input:** points = \[\[2,3\],\[1,2\]\], w = 0

**Output:** 2

**Explanation:**

The image above shows one possible placement of rectangles to cover the points:

- A rectangle with a lower end at `(1, 0)` and its upper end at `(1, 2)`
- A rectangle with a lower end at `(2, 0)` and its upper end at `(2, 3)`

**Constraints:**

- `1 <= points.length <= 105`
- `points[i].length == 2`
- `0 <= xi == points[i][0] <= 109`
- `0 <= yi == points[i][1] <= 109`
- `0 <= w <= 109`
- All pairs `(xi, yi)` are distinct.

## Hints

- The `y` values don't matter; only the `x` values matter.
- Sort all the points by `xi`.
- Each time, select the smallest `x` value, `x0`, from the unselected points, and then select all the points with `x` values not larger than `x0 + w`.

## Similar Questions

- [最小面积矩形](https://leetcode.cn/problems/minimum-area-rectangle/) (Medium)
- [最接近原点的 K 个点](https://leetcode.cn/problems/k-closest-points-to-origin/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minRectanglesToCoverPoints(self, points: List[List[int]], w: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minRectanglesToCoverPoints(vector<vector<int>>& points, int w) {
        
    }
};
```
