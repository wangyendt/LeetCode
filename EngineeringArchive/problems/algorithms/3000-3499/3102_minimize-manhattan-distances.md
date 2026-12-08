---
id: "3102"
slug: "minimize-manhattan-distances"
difficulty: "Hard"
category: "Algorithms"
tags: ["geometry","array","math","ordered-set","sorting"]
ac_rate: 53.7713378324732
likes: 57
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimize-manhattan-distances/"
leetcode_com_url: "https://leetcode.com/problems/minimize-manhattan-distances/"
---

# 3102. 最小化曼哈顿距离 / Minimize Manhattan Distances

## 中文题目

给你一个下标从 **0** 开始的数组 `points` ，它表示二维平面上一些点的整数坐标，其中 `points[i] = [xi, yi]` 。

两点之间的距离定义为它们的曼哈顿距离。

请你恰好移除一个点，返回移除后任意两点之间的 **最大** 距离可能的 **最小** 值。

**示例 1：**

```
输入：points = [[3,10],[5,15],[10,2],[4,4]]
输出：12
解释：移除每个点后的最大距离如下所示：
- 移除第 0 个点后，最大距离在点 (5, 15) 和 (10, 2) 之间，为 |5 - 10| + |15 - 2| = 18 。
- 移除第 1 个点后，最大距离在点 (3, 10) 和 (10, 2) 之间，为 |3 - 10| + |10 - 2| = 15 。
- 移除第 2 个点后，最大距离在点 (5, 15) 和 (4, 4) 之间，为 |5 - 4| + |15 - 4| = 12 。
- 移除第 3 个点后，最大距离在点 (5, 15) 和 (10, 2) 之间的，为 |5 - 10| + |15 - 2| = 18 。
在恰好移除一个点后，任意两点之间的最大距离可能的最小值是 12 。
```

**示例 2：**

```
输入：points = [[1,1],[1,1],[1,1]]
输出：0
解释：移除任一点后，任意两点之间的最大距离都是 0 。
```

**提示：**

- `3 <= points.length <= 105`
- `points[i].length == 2`
- `1 <= points[i][0], points[i][1] <= 108`

## English Statement

You are given an array `points` representing integer coordinates of some points on a 2D plane, where `points[i] = [xi, yi]`.

The distance between two points is defined as their Manhattan distance.

Return *the **minimum** possible value for **maximum** distance between any two points by removing exactly one point*.

**Example 1:**

**Input:** points = \[\[3,10\],\[5,15\],\[10,2\],\[4,4\]\]

**Output:** 12

**Explanation:**

The maximum distance after removing each point is the following:

- After removing the 0<sup>th</sup> point the maximum distance is between points (5, 15) and (10, 2), which is `|5 - 10| + |15 - 2| = 18`.
- After removing the 1<sup>st</sup> point the maximum distance is between points (3, 10) and (10, 2), which is `|3 - 10| + |10 - 2| = 15`.
- After removing the 2<sup>nd</sup> point the maximum distance is between points (5, 15) and (4, 4), which is `|5 - 4| + |15 - 4| = 12`.
- After removing the 3<sup>rd</sup> point the maximum distance is between points (5, 15) and (10, 2), which is `|5 - 10| + |15 - 2| = 18`.

12 is the minimum possible maximum distance between any two points after removing exactly one point.

**Example 2:**

**Input:** points = \[\[1,1\],\[1,1\],\[1,1\]\]

**Output:** 0

**Explanation:**

Removing any of the points results in the maximum distance between any two points of 0.

**Constraints:**

- `3 <= points.length <= 105`
- `points[i].length == 2`
- `1 <= points[i][0], points[i][1] <= 108`

## Hints

- Notice that the Manhattan distance between two points `[xi, yi]` and `[xj, yj] is  max({xi - xj + yi - yj, xi - xj - yi + yj, - xi + xj + yi - yj, - xi + xj - yi + yj})`.
- If you replace points as `[xi - yi, xi + yi]` then the Manhattan distance is `max(max(xi) - min(xi), max(yi) - min(yi))` over all `i`.
- After those observations, the problem just becomes a simulation. Create multiset of points `[xi - yi, xi + yi]`, you can iterate on a point you might remove and get the maximum Manhattan distance over all other points.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minimumDistance(self, points: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumDistance(vector<vector<int>>& points) {
        
    }
};
```
