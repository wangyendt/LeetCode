---
id: "3464"
slug: "maximize-the-distance-between-points-on-a-square"
difficulty: "Hard"
category: "Algorithms"
tags: ["geometry","array","math","binary-search","sorting"]
ac_rate: 57.616598687710585
likes: 37
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximize-the-distance-between-points-on-a-square/"
leetcode_com_url: "https://leetcode.com/problems/maximize-the-distance-between-points-on-a-square/"
---

# 3464. 正方形上的点之间的最大距离 / Maximize the Distance Between Points on a Square

## 中文题目

给你一个整数 `side`，表示一个正方形的边长，正方形的四个角分别位于笛卡尔平面的 `(0, 0)` ，`(0, side)` ，`(side, 0)` 和 `(side, side)` 处。

同时给你一个 **正整数** `k` 和一个二维整数数组 `points`，其中 `points[i] = [xi, yi]` 表示一个点在正方形**边界**上的坐标。

你需要从 `points` 中选择 `k` 个元素，使得任意两个点之间的 **最小** 曼哈顿距离 **最大化** 。

返回选定的 `k` 个点之间的 **最小** 曼哈顿距离的 **最大** 可能值。

两个点 `(xi, yi)` 和 `(xj, yj)` 之间的曼哈顿距离为 `|xi - xj| + |yi - yj|`。

**示例 1：**

**输入：** side = 2, points = \[\[0,2\],\[2,0\],\[2,2\],\[0,0\]\], k = 4

**输出：** 2

**解释：**

![](https://pic.leetcode.cn/1740269079-gtqSpE-4080_example0_revised.png)

选择所有四个点。

**示例 2：**

**输入：** side = 2, points = \[\[0,0\],\[1,2\],\[2,0\],\[2,2\],\[2,1\]\], k = 4

**输出：** 1

**解释：**

![](https://pic.leetcode.cn/1740269089-KXdOVN-4080_example1_revised.png)

选择点 `(0, 0)` ，`(2, 0)` ，`(2, 2)` 和 `(2, 1)`。

**示例 3：**

**输入：** side = 2, points = \[\[0,0\],\[0,1\],\[0,2\],\[1,2\],\[2,0\],\[2,2\],\[2,1\]\], k = 5

**输出：** 1

**解释：**

![](https://pic.leetcode.cn/1740269096-PNkeev-4080_example2_revised.png)

选择点 `(0, 0)` ，`(0, 1)` ，`(0, 2)` ，`(1, 2)` 和 `(2, 2)`。

**提示：**

- `1 <= side <= 109`
- `4 <= points.length <= min(4 * side, 15 * 103)`
- `points[i] == [xi, yi]`
- 输入产生方式如下：

  - `points[i]` 位于正方形的边界上。
  - 所有 `points[i]` 都 **互不相同** 。
- `4 <= k <= min(25, points.length)`

## English Statement

You are given an integer `side`, representing the edge length of a square with corners at `(0, 0)`, `(0, side)`, `(side, 0)`, and `(side, side)` on a Cartesian plane.

You are also given a **positive** integer `k` and a 2D integer array `points`, where `points[i] = [xi, yi]` represents the coordinate of a point lying on the **boundary** of the square.

You need to select `k` elements among `points` such that the **minimum** Manhattan distance between any two points is **maximized**.

Return the **maximum** possible **minimum** Manhattan distance between the selected `k` points.

The Manhattan Distance between two cells `(xi, yi)` and `(xj, yj)` is `|xi - xj| + |yi - yj|`.

**Example 1:**

**Input:** side = 2, points = \[\[0,2\],\[2,0\],\[2,2\],\[0,0\]\], k = 4

**Output:** 2

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/01/28/4080_example0_revised.png)

Select all four points.

**Example 2:**

**Input:** side = 2, points = \[\[0,0\],\[1,2\],\[2,0\],\[2,2\],\[2,1\]\], k = 4

**Output:** 1

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/01/28/4080_example1_revised.png)

Select the points `(0, 0)`, `(2, 0)`, `(2, 2)`, and `(2, 1)`.

**Example 3:**

**Input:** side = 2, points = \[\[0,0\],\[0,1\],\[0,2\],\[1,2\],\[2,0\],\[2,2\],\[2,1\]\], k = 5

**Output:** 1

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/01/28/4080_example2_revised.png)

Select the points `(0, 0)`, `(0, 1)`, `(0, 2)`, `(1, 2)`, and `(2, 2)`.

**Constraints:**

- `1 <= side <= 109`
- `4 <= points.length <= min(4 * side, 15 * 103)`
- `points[i] == [xi, yi]`
- The input is generated such that:

  - `points[i]` lies on the boundary of the square.
  - All `points[i]` are **unique**.
- `4 <= k <= min(25, points.length)`

## Hints

- Can we use binary search for this problem?
- Think of the coordinates on a straight line in clockwise order.
- Binary search on the minimum Manhattan distance `x`.
- During the binary search, for each coordinate, find the immediate next coordinate with distance >= `x`.
- Greedily select up to `k` coordinates.

## Similar Questions

- [从一个范围内选择最多整数 II](https://leetcode.cn/problems/maximum-number-of-integers-to-choose-from-a-range-ii/) (Medium)
- [正方形中的最多点数](https://leetcode.cn/problems/maximum-points-inside-the-square/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maxDistance(self, side: int, points: List[List[int]], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxDistance(int side, vector<vector<int>>& points, int k) {
        
    }
};
```
