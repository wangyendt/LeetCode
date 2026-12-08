---
id: "812"
slug: "largest-triangle-area"
difficulty: "Easy"
category: "Algorithms"
tags: ["geometry","array","math","polygons"]
ac_rate: 70.2134470351733
likes: 233
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/largest-triangle-area/"
leetcode_com_url: "https://leetcode.com/problems/largest-triangle-area/"
---

# 812. 最大三角形面积 / Largest Triangle Area

## 中文题目

给你一个由 **X-Y** 平面上的点组成的数组 `points` ，其中 `points[i] = [xi, yi]` 。从其中取任意三个不同的点组成三角形，返回能组成的最大三角形的面积。与真实值误差在 `10-5` 内的答案将会视为正确答案**。**

**示例 1：**

![](https://s3-lc-upload.s3.amazonaws.com/uploads/2018/04/04/1027.png)

```
输入：points = [[0,0],[0,1],[1,0],[0,2],[2,0]]
输出：2.00000
解释：输入中的 5 个点如上图所示，红色的三角形面积最大。
```

**示例 2：**

```
输入：points = [[1,0],[0,0],[0,1]]
输出：0.50000
```

**提示：**

- `3 <= points.length <= 50`
- `-50 <= xi, yi <= 50`
- 给出的所有点 **互不相同**

## English Statement

Given an array of points on the **X-Y** plane `points` where `points[i] = [xi, yi]`, return *the area of the largest triangle that can be formed by any three different points*. Answers within `10-5` of the actual answer will be accepted.

**Example 1:**

![](https://s3-lc-upload.s3.amazonaws.com/uploads/2018/04/04/1027.png)

```
Input: points = [[0,0],[0,1],[1,0],[0,2],[2,0]]
Output: 2.00000
Explanation: The five points are shown in the above figure. The red triangle is the largest.
```

**Example 2:**

```
Input: points = [[1,0],[0,0],[0,1]]
Output: 0.50000
```

**Constraints:**

- `3 <= points.length <= 50`
- `-50 <= xi, yi <= 50`
- All the given points are **unique**.

## Hints

_No hints available._

## Similar Questions

- [三角形的最大周长](https://leetcode.cn/problems/largest-perimeter-triangle/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def largestTriangleArea(self, points: list[list[int]]) -> float:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    double largestTriangleArea(vector<vector<int>>& points) {
        
    }
};
```
