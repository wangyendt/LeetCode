---
id: "963"
slug: "minimum-area-rectangle-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["geometry","array","hash-table","math"]
ac_rate: 54.08600148920328
likes: 77
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-area-rectangle-ii/"
leetcode_com_url: "https://leetcode.com/problems/minimum-area-rectangle-ii/"
---

# 963. 最小面积矩形 II / Minimum Area Rectangle II

## 中文题目

给你一个 **X-Y** 平面上的点数组 `points`，其中 `points[i] = [xi, yi]`。

返回由这些点形成的任意矩形的最小面积，矩形的边 **不一定** 平行于 X 轴和 Y 轴。如果不存在这样的矩形，则返回 `0`。

答案只需在`10-5` 的误差范围内即可被视作正确答案。

**示例 1：**

![](https://assets.leetcode.com/uploads/2018/12/21/1a.png)

```
输入： points = [[1,2],[2,1],[1,0],[0,1]]
输出： 2.00000
解释： 最小面积矩形由 [1,2]、[2,1]、[1,0]、[0,1] 组成，其面积为 2。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2018/12/22/2.png)

```
输入： points = [[0,1],[2,1],[1,1],[1,0],[2,0]]
输出： 1.00000
解释： 最小面积矩形由 [1,0]、[1,1]、[2,1]、[2,0] 组成，其面积为 1。
```

**示例 3：**

![](https://assets.leetcode.com/uploads/2018/12/22/3.png)

```
输入： points = [[0,3],[1,2],[3,1],[1,3],[2,1]]
输出： 0
解释： 无法由这些点组成任何矩形。
```

**提示：**

- `1 <= points.length <= 50`
- `points[i].length == 2`
- `0 <= xi, yi <= 4 * 104`
- 所有给定的点都是 **唯一** 的。

## English Statement

You are given an array of points in the **X-Y** plane `points` where `points[i] = [xi, yi]`.

Return *the minimum area of any rectangle formed from these points, with sides **not necessarily parallel** to the X and Y axes*. If there is not any such rectangle, return `0`.

Answers within `10-5` of the actual answer will be accepted.

**Example 1:**

![](https://assets.leetcode.com/uploads/2018/12/21/1a.png)

```
Input: points = [[1,2],[2,1],[1,0],[0,1]]
Output: 2.00000
Explanation: The minimum area rectangle occurs at [1,2],[2,1],[1,0],[0,1], with an area of 2.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2018/12/22/2.png)

```
Input: points = [[0,1],[2,1],[1,1],[1,0],[2,0]]
Output: 1.00000
Explanation: The minimum area rectangle occurs at [1,0],[1,1],[2,1],[2,0], with an area of 1.
```

**Example 3:**

![](https://assets.leetcode.com/uploads/2018/12/22/3.png)

```
Input: points = [[0,3],[1,2],[3,1],[1,3],[2,1]]
Output: 0
Explanation: There is no possible rectangle to form from these points.
```

**Constraints:**

- `1 <= points.length <= 50`
- `points[i].length == 2`
- `0 <= xi, yi <= 4 * 104`
- All the given points are **unique**.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minAreaFreeRect(self, points: List[List[int]]) -> float:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    double minAreaFreeRect(vector<vector<int>>& points) {
        
    }
};
```
