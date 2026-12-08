---
id: "3047"
slug: "find-the-largest-area-of-square-inside-two-rectangles"
difficulty: "Medium"
category: "Algorithms"
tags: ["geometry","array","math"]
ac_rate: 63.051608077786085
likes: 31
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-largest-area-of-square-inside-two-rectangles/"
leetcode_com_url: "https://leetcode.com/problems/find-the-largest-area-of-square-inside-two-rectangles/"
---

# 3047. 求交集区域内的最大正方形面积 / Find the Largest Area of Square Inside Two Rectangles

## 中文题目

在二维平面上存在 `n` 个矩形。给你两个下标从 **0** 开始的二维整数数组 `bottomLeft` 和 `topRight`，两个数组的大小都是 `n x 2` ，其中 `bottomLeft[i]` 和 `topRight[i]` 分别代表第 `i` 个矩形的 **左下角** 和 **右上角** 坐标。

我们定义 **向右** 的方向为 x 轴正半轴（**x 坐标增加**），**向左** 的方向为 x 轴负半轴（**x 坐标减少**）。同样地，定义 **向上** 的方向为 y 轴正半轴（**y 坐标增加**）**，向下** 的方向为 y 轴负半轴（**y 坐标减少**）。

你可以选择一个区域，该区域由两个矩形的 **交集** 形成。你需要找出能够放入该区域 **内** 的 **最大** 正方形面积，并选择最优解。

返回能够放入交集区域的正方形的 **最大** 可能面积，如果矩形之间不存在任何交集区域，则返回 `0`。

**示例 1：**

![](https://assets.leetcode.com/uploads/2024/01/05/example12.png)

```
输入：bottomLeft = [[1,1],[2,2],[3,1]], topRight = [[3,3],[4,4],[6,6]]
输出：1
解释：边长为 1 的正方形可以放入矩形 0 和矩形 1 的交集区域，或矩形 1 和矩形 2 的交集区域。因此最大面积是边长 * 边长，即 1 * 1 = 1。
可以证明，边长更大的正方形无法放入任何交集区域。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2024/01/04/rectanglesexample2.png)

```
输入：bottomLeft = [[1,1],[2,2],[1,2]], topRight = [[3,3],[4,4],[3,4]]
输出：1
解释：边长为 1 的正方形可以放入矩形 0 和矩形 1，矩形 1 和矩形 2，或所有三个矩形的交集区域。因此最大面积是边长 * 边长，即 1 * 1 = 1。
可以证明，边长更大的正方形无法放入任何交集区域。
请注意，区域可以由多于两个矩形的交集构成。
```

**示例 3：**

![](https://assets.leetcode.com/uploads/2024/01/04/rectanglesexample3.png)

```
输入：bottomLeft = [[1,1],[3,3],[3,1]], topRight = [[2,2],[4,4],[4,2]]
输出：0
解释：不存在相交的矩形，因此，返回 0 。
```

**提示：**

- `n == bottomLeft.length == topRight.length`
- `2 <= n <= 103`
- `bottomLeft[i].length == topRight[i].length == 2`
- `1 <= bottomLeft[i][0], bottomLeft[i][1] <= 107`
- `1 <= topRight[i][0], topRight[i][1] <= 107`
- `bottomLeft[i][0] < topRight[i][0]`
- `bottomLeft[i][1] < topRight[i][1]`

## English Statement

There exist `n` rectangles in a 2D plane with edges parallel to the x and y axis. You are given two 2D integer arrays `bottomLeft` and `topRight` where `bottomLeft[i] = [a_i, b_i]` and `topRight[i] = [c_i, d_i]` represent the **bottom-left** and **top-right** coordinates of the `ith` rectangle, respectively.

You need to find the **maximum** area of a **square** that can fit inside the intersecting region of at least two rectangles. Return `0` if such a square does not exist.

**Example 1:**

![](https://assets.leetcode.com/uploads/2024/01/05/example12.png)

**Input:** bottomLeft = \[\[1,1\],\[2,2\],\[3,1\]\], topRight = \[\[3,3\],\[4,4\],\[6,6\]\]

**Output:** 1

**Explanation:**

A square with side length 1 can fit inside either the intersecting region of rectangles 0 and 1 or the intersecting region of rectangles 1 and 2. Hence the maximum area is 1. It can be shown that a square with a greater side length can not fit inside any intersecting region of two rectangles.

**Example 2:**

![](https://assets.leetcode.com/uploads/2024/07/15/diag.png)

**Input:** bottomLeft = \[\[1,1\],\[1,3\],\[1,5\]\], topRight = \[\[5,5\],\[5,7\],\[5,9\]\]

**Output:** 4

**Explanation:**

A square with side length 2 can fit inside either the intersecting region of rectangles 0 and 1 or the intersecting region of rectangles 1 and 2. Hence the maximum area is `2 * 2 = 4`. It can be shown that a square with a greater side length can not fit inside any intersecting region of two rectangles.

**Example 3:**

**Input:** bottomLeft = \[\[1,1\],\[2,2\],\[1,2\]\], topRight = \[\[3,3\],\[4,4\],\[3,4\]\]

**Output:** 1

**Explanation:**

A square with side length 1 can fit inside the intersecting region of any two rectangles. Also, no larger square can, so the maximum area is 1. Note that the region can be formed by the intersection of more than 2 rectangles.

**Example 4:**

**Input:** bottomLeft = \[\[1,1\],\[3,3\],\[3,1\]\], topRight = \[\[2,2\],\[4,4\],\[4,2\]\]

**Output:** 0

**Explanation:**

No pair of rectangles intersect, hence, the answer is 0.

**Constraints:**

- `n == bottomLeft.length == topRight.length`
- `2 <= n <= 103`
- `bottomLeft[i].length == topRight[i].length == 2`
- `1 <= bottomLeft[i][0], bottomLeft[i][1] <= 107`
- `1 <= topRight[i][0], topRight[i][1] <= 107`
- `bottomLeft[i][0] < topRight[i][0]`
- `bottomLeft[i][1] < topRight[i][1]`

## Hints

- Brute Force the intersection area of each pair of rectangles.
- Two rectangles will not overlap when the bottom left x coordinate of one rectangle is greater than the top right x coordinate of the other rectangle. The same is true for the y coordinate.
- The intersection area (if any) is also a rectangle. Find its corners.

## Similar Questions

- [矩形面积](https://leetcode.cn/problems/rectangle-area/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def largestSquareArea(self, bottomLeft: List[List[int]], topRight: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long largestSquareArea(vector<vector<int>>& bottomLeft, vector<vector<int>>& topRight) {
        
    }
};
```
