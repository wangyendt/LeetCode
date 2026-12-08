---
id: "2249"
slug: "count-lattice-points-inside-a-circle"
difficulty: "Medium"
category: "Algorithms"
tags: ["geometry","array","hash-table","math","enumeration"]
ac_rate: 56.6151054268925
likes: 32
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/count-lattice-points-inside-a-circle/"
leetcode_com_url: "https://leetcode.com/problems/count-lattice-points-inside-a-circle/"
---

# 2249. 统计圆内格点数目 / Count Lattice Points Inside a Circle

## 中文题目

给你一个二维整数数组 `circles` ，其中 `circles[i] = [xi, yi, ri]` 表示网格上圆心为 `(xi, yi)` 且半径为 `ri` 的第 `i` 个圆，返回出现在 **至少一个** 圆内的 **格点数目** 。

**注意：**

- **格点** 是指整数坐标对应的点。
- **圆周上的点** 也被视为出现在圆内的点。

**示例 1：**

![](https://assets.leetcode.com/uploads/2022/03/02/exa-11.png)

```
输入：circles = [[2,2,1]]
输出：5
解释：
给定的圆如上图所示。
出现在圆内的格点为 (1, 2)、(2, 1)、(2, 2)、(2, 3) 和 (3, 2)，在图中用绿色标识。
像 (1, 1) 和 (1, 3) 这样用红色标识的点，并未出现在圆内。
因此，出现在至少一个圆内的格点数目是 5 。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2022/03/02/exa-22.png)

```
输入：circles = [[2,2,2],[3,4,1]]
输出：16
解释：
给定的圆如上图所示。
共有 16 个格点出现在至少一个圆内。
其中部分点的坐标是 (0, 2)、(2, 0)、(2, 4)、(3, 2) 和 (4, 4) 。
```

**提示：**

- `1 <= circles.length <= 200`
- `circles[i].length == 3`
- `1 <= xi, yi <= 100`
- `1 <= ri <= min(xi, yi)`

## English Statement

Given a 2D integer array `circles` where `circles[i] = [xi, yi, ri]` represents the center `(xi, yi)` and radius `ri` of the `ith` circle drawn on a grid, return *the **number of lattice points*** *that are present inside **at least one** circle*.

**Note:**

- A **lattice point** is a point with integer coordinates.
- Points that lie **on the circumference of a circle** are also considered to be inside it.

**Example 1:**

![](https://assets.leetcode.com/uploads/2022/03/02/exa-11.png)

```
Input: circles = [[2,2,1]]
Output: 5
Explanation:
The figure above shows the given circle.
The lattice points present inside the circle are (1, 2), (2, 1), (2, 2), (2, 3), and (3, 2) and are shown in green.
Other points such as (1, 1) and (1, 3), which are shown in red, are not considered inside the circle.
Hence, the number of lattice points present inside at least one circle is 5.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2022/03/02/exa-22.png)

```
Input: circles = [[2,2,2],[3,4,1]]
Output: 16
Explanation:
The figure above shows the given circles.
There are exactly 16 lattice points which are present inside at least one circle. 
Some of them are (0, 2), (2, 0), (2, 4), (3, 2), and (4, 4).
```

**Constraints:**

- `1 <= circles.length <= 200`
- `circles[i].length == 3`
- `1 <= xi, yi <= 100`
- `1 <= ri <= min(xi, yi)`

## Hints

- For each circle, how can you check whether or not a lattice point lies inside it?
- Since you need to reduce the search space, consider the minimum and maximum possible values of the coordinates of a lattice point contained in any circle.

## Similar Questions

- [统计一个圆中点的数目](https://leetcode.cn/problems/queries-on-number-of-points-inside-a-circle/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def countLatticePoints(self, circles: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countLatticePoints(vector<vector<int>>& circles) {
        
    }
};
```
