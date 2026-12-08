---
id: "面试题 16.13"
slug: "bisect-squares-lcci"
difficulty: "Medium"
category: "LCCI"
tags: ["geometry","math"]
ac_rate: 45.18155222853209
likes: 22
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/bisect-squares-lcci/"
leetcode_com_url: "https://leetcode.com/problems/bisect-squares-lcci/"
---

# 面试题 16.13. 平分正方形 / Bisect Squares LCCI

## 中文题目

给定两个正方形及一个二维平面。请找出将这两个正方形分割成两半的一条直线。假设正方形顶边和底边与 x 轴平行。

每个正方形的数据`square`包含3个数值，正方形的左下顶点坐标`[X,Y] = [square[0],square[1]]`，以及正方形的边长`square[2]`。所求直线穿过两个正方形会形成4个交点，请返回4个交点形成线段的两端点坐标（两个端点即为4个交点中距离最远的2个点，这2个点所连成的线段一定会穿过另外2个交点）。2个端点坐标`[X1,Y1]`和`[X2,Y2]`的返回格式为`{X1,Y1,X2,Y2}`，要求若`X1 != X2`，需保证`X1 < X2`，否则需保证`Y1 <= Y2`。

若同时有多条直线满足要求，则选择斜率最大的一条计算并返回（与Y轴平行的直线视为斜率无穷大）。

**示例：**

```
输入：
square1 = {-1, -1, 2}
square2 = {0, -1, 2}
输出： {-1,0,2,0}
解释： 直线 y = 0 能将两个正方形同时分为等面积的两部分，返回的两线段端点为[-1,0]和[2,0]
```

**提示：**

- `square.length == 3`
- `square[2] > 0`

## English Statement

Given two squares on a two-dimensional plane, find a line that would cut these two squares in half. Assume that the top and the bottom sides of the square run parallel to the x-axis.

Each square consists of three values, the coordinate of bottom left corner `[X,Y] = [square[0],square[1]]`, and the side length of the square `square[2]`. The line will intersect to the two squares in four points. Return the coordinates of two intersection points `[X1,Y1]` and `[X2,Y2]` that the forming segment covers the other two intersection points in format of `{X1,Y1,X2,Y2}`. If `X1 != X2`, there should be `X1 < X2`, otherwise there should be `Y1 <= Y2`.

If there are more than one line that can cut these two squares in half, return the one that has biggest slope (slope of a line parallel to the y-axis is considered as infinity).

**Example:**

```
Input: 
square1 = {-1, -1, 2}
square2 = {0, -1, 2}
Output: {-1,0,2,0}
Explanation: y = 0 is the line that can cut these two squares in half.
```

**Note:**

- `square.length == 3`
- `square[2] > 0`

## Hints

- 画一个正方形和一些把它切成两半的线。这些线位于哪里？
- 任何把正方形切成两半的直线都穿过正方形的中心。那你怎么才能找到一条把两个正方形切成两半的线呢？
- 要将两个正方形切成两半，这条线必须穿过这两个正方形的中心。
- 给定一条直线（斜率和y轴截距），你能找到它与另一条直线的交点吗?

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def cutSquares(self, square1: List[int], square2: List[int]) -> List[float]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<double> cutSquares(vector<int>& square1, vector<int>& square2) {
        
    }
};
```
