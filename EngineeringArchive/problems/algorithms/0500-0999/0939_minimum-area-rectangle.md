---
id: "939"
slug: "minimum-area-rectangle"
difficulty: "Medium"
category: "Algorithms"
tags: ["geometry","array","hash-table","math","sorting"]
ac_rate: 51.40422467594815
likes: 176
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-area-rectangle/"
leetcode_com_url: "https://leetcode.com/problems/minimum-area-rectangle/"
---

# 939. 最小面积矩形 / Minimum Area Rectangle

## 中文题目

给你一个 **X-Y** 平面上的点数组 `points`，其中 `points[i] = [xi, yi]`。

返回由这些点形成的矩形的最小面积，矩形的边与 X 轴和 Y 轴平行。如果不存在这样的矩形，则返回 `0`。

**示例 1：**

![](https://assets.leetcode.com/uploads/2021/08/03/rec1.JPG)

```
输入： points = [[1,1],[1,3],[3,1],[3,3],[2,2]]
输出： 4
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2021/08/03/rec2.JPG)

```
输入： points = [[1,1],[1,3],[3,1],[3,3],[4,1],[4,3]]
输出： 2
```

**提示：**

- `1 <= points.length <= 500`
- `points[i].length == 2`
- `0 <= xi, yi <= 4 * 104`
- 所有给定的点都是 **唯一** 的。

## English Statement

You are given an array of points in the **X-Y** plane `points` where `points[i] = [xi, yi]`.

Return *the minimum area of a rectangle formed from these points, with sides parallel to the X and Y axes*. If there is not any such rectangle, return `0`.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/08/03/rec1.JPG)

```
Input: points = [[1,1],[1,3],[3,1],[3,3],[2,2]]
Output: 4
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2021/08/03/rec2.JPG)

```
Input: points = [[1,1],[1,3],[3,1],[3,3],[4,1],[4,3]]
Output: 2
```

**Constraints:**

- `1 <= points.length <= 500`
- `points[i].length == 2`
- `0 <= xi, yi <= 4 * 104`
- All the given points are **unique**.

## Hints

_No hints available._

## Similar Questions

- [覆盖所有点的最少矩形数目](https://leetcode.cn/problems/minimum-rectangles-to-cover-points/) (Medium)
- [用点构造面积最大的矩形 I](https://leetcode.cn/problems/maximum-area-rectangle-with-point-constraints-i/) (Medium)
- [用点构造面积最大的矩形 II](https://leetcode.cn/problems/maximum-area-rectangle-with-point-constraints-ii/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def minAreaRect(self, points: list[list[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minAreaRect(vector<vector<int>>& points) {
        
    }
};
```
