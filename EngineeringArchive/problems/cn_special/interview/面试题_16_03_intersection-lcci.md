---
id: "面试题 16.03"
slug: "intersection-lcci"
difficulty: "Hard"
category: "LCCI"
tags: ["geometry","math"]
ac_rate: 44.75408131433919
likes: 90
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/intersection-lcci/"
leetcode_com_url: "https://leetcode.com/problems/intersection-lcci/"
---

# 面试题 16.03. 交点 / Intersection LCCI

## 中文题目

给定两条线段（表示为起点`start = {X1, Y1}`和终点`end = {X2, Y2}`），如果它们有交点，请计算其交点，没有交点则返回空值。

要求浮点型误差不超过`10^-6`。若有多个交点（线段重叠）则返回 X 值最小的点，X 坐标相同则返回 Y 值最小的点。

**示例 1：**

```
输入：
line1 = {0, 0}, {1, 0}
line2 = {1, 1}, {0, -1}
输出： {0.5, 0}
```

**示例 2：**

```
输入：
line1 = {0, 0}, {3, 3}
line2 = {1, 1}, {2, 2}
输出： {1, 1}
```

**示例 3：**

```
输入：
line1 = {0, 0}, {1, 1}
line2 = {1, 0}, {2, 1}
输出： {}，两条线段没有交点
```

**提示：**

- 坐标绝对值不会超过 2^7
- 输入的坐标均是有效的二维坐标

## English Statement

Given two straight line segments (represented as a start point and an end point), compute the point of intersection, if any. If there's no intersection, return an empty array.

The absolute error should not exceed 10^-6. If there are more than one intersections, return the one with smallest X axis value. If there are more than one intersections that have same X axis value, return the one with smallest Y axis value.

**Example 1:**

```
Input: 
line1 = {0, 0}, {1, 0}
line2 = {1, 1}, {0, -1}
Output:  {0.5, 0}
```

**Example 2:**

```
Input: 
line1 = {0, 0}, {3, 3}
line2 = {1, 1}, {2, 2}
Output:  {1, 1}
```

**Example 3:**

```
Input: 
line1 = {0, 0}, {1, 1}
line2 = {1, 0}, {2, 1}
Output:  {}  (no intersection)
```

**Note:**

- The absolute value of coordinate value will not exceed 2^7.
- All coordinates are valid 2D coordinates.

## Hints

- 所有的线都会相交吗？什么决定两条线是否相交？
- 无限长的线几乎总会相交，除非它们相互平行。平行线也仍然有可能“相交”——如果它们是同一条线。这对线段来说意味着什么？
- 我们怎样才能找到两条线的交点。如果两条线相交，那么交点必须与它们的“无限”延伸处于同一点。这两条线之间是交点吗？
- 仔细考虑如何处理线段具有相同斜率和与y轴相交的情况。

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def intersection(self, start1: List[int], end1: List[int], start2: List[int], end2: List[int]) -> List[float]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<double> intersection(vector<int>& start1, vector<int>& end1, vector<int>& start2, vector<int>& end2) {
        
    }
};
```
