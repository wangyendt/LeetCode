---
id: "1401"
slug: "circle-and-rectangle-overlapping"
difficulty: "Medium"
category: "Algorithms"
tags: ["geometry","math"]
ac_rate: 54.69500655117193
likes: 129
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/circle-and-rectangle-overlapping/"
leetcode_com_url: "https://leetcode.com/problems/circle-and-rectangle-overlapping/"
---

# 1401. 圆和矩形是否有重叠 / Circle and Rectangle Overlapping

## 中文题目

给你一个以 `(radius, xCenter, yCenter)` 表示的圆和一个与坐标轴平行的矩形 `(x1, y1, x2, y2)` ，其中 `(x1, y1)` 是矩形左下角的坐标，而 `(x2, y2)` 是右上角的坐标。

如果圆和矩形有重叠的部分，请你返回 `true` ，否则返回 `false` 。

换句话说，请你检测是否 **存在** 点 `(xi, yi)` ，它既在圆上也在矩形上（两者都包括点落在边界上的情况）。

**示例 1 ：**

![](https://assets.leetcode.com/uploads/2020/02/20/sample_4_1728.png)

```
输入：radius = 1, xCenter = 0, yCenter = 0, x1 = 1, y1 = -1, x2 = 3, y2 = 1
输出：true
解释：圆和矩形存在公共点 (1,0) 。
```

**示例 2 ：**

```
输入：radius = 1, xCenter = 1, yCenter = 1, x1 = 1, y1 = -3, x2 = 2, y2 = -1
输出：false
```

**示例 3 ：**

![](https://assets.leetcode.com/uploads/2020/02/20/sample_2_1728.png)

```
输入：radius = 1, xCenter = 0, yCenter = 0, x1 = -1, y1 = 0, x2 = 0, y2 = 1
输出：true
```

**提示：**

- `1 <= radius <= 2000`
- `-104 <= xCenter, yCenter <= 104`
- `-104 <= x1 < x2 <= 104`
- `-104 <= y1 < y2 <= 104`

## English Statement

You are given a circle represented by its radius `radius` and center coordinates `(xCenter, yCenter)`. You are also given an axis-aligned rectangle represented by `(x1, y1, x2, y2)`, where `(x1, y1)` is the bottom-left corner and `(x2, y2)` is the top-right corner of the rectangle.

Return `true` if the circle and rectangle overlap; otherwise, return `false`.

Two shapes overlap if they share at least one point. Points on the boundaries are included, so touching at a single point also counts as overlapping.

**Example 1:**

![](https://assets.leetcode.com/uploads/2020/02/20/sample_4_1728.png)

**Input:** radius = 1, xCenter = 0, yCenter = 0, x1 = 1, y1 = -1, x2 = 3, y2 = 1

**Output:** true

**Explanation:**

- The circle is centered at `(0, 0)` with radius `1`, and the rectangle extends from `(1, -1)` to `(3, 1)`.
- The circle and rectangle touch at the point `(1, 0)`, which lies on the circle's boundary and the rectangle's left edge.
- Since they share at least one point, they overlap. Therefore, return `true`.

**Example 2:**

**Input:** radius = 1, xCenter = 1, yCenter = 1, x1 = 1, y1 = -3, x2 = 2, y2 = -1

**Output:** false

**Explanation:**

- The circle is centered at `(1, 1)` with radius `1`, while the rectangle extends from `(1, -3)` to `(2, -1)`.
- The closest point on the rectangle to the circle's center is `(1, -1)`. The distance between these points is `2`, which is greater than the circle's radius of `1`.
- Since the circle cannot reach the rectangle, they do not overlap. Therefore, return `false`.

**Example 3:**

![](https://assets.leetcode.com/uploads/2020/02/20/sample_2_1728.png)

**Input:** radius = 1, xCenter = 0, yCenter = 0, x1 = -1, y1 = 0, x2 = 0, y2 = 1

**Output:** true

**Explanation:**

- The circle is centered at `(0, 0)` with radius `1`, and the rectangle extends from `(-1, 0)` to `(0, 1)`.
- The point `(0, 0)` is both the center of the circle and the bottom-right corner of the rectangle.
- Since this point belongs to both shapes, they overlap. Therefore, return `true`.

**Constraints:**

- `1 <= radius <= 2000`
- `-104 <= xCenter, yCenter <= 104`
- `-104 <= x1 < x2 <= 104`
- `-104 <= y1 < y2 <= 104`

## Hints

- Locate the closest point of the square to the circle, you can then find the distance from this point to the center of the circle and check if this is less than or equal to the radius.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def checkOverlap(self, radius: int, xCenter: int, yCenter: int, x1: int, y1: int, x2: int, y2: int) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool checkOverlap(int radius, int xCenter, int yCenter, int x1, int y1, int x2, int y2) {
        
    }
};
```
