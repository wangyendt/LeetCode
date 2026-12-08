---
id: "223"
slug: "rectangle-area"
difficulty: "Medium"
category: "Algorithms"
tags: ["geometry","math"]
ac_rate: 54.830569574621485
likes: 279
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/rectangle-area/"
leetcode_com_url: "https://leetcode.com/problems/rectangle-area/"
---

# 223. 矩形面积 / Rectangle Area

## 中文题目

给你 **二维** 平面上两个 **由直线构成且边与坐标轴平行/垂直** 的矩形，请你计算并返回两个矩形覆盖的总面积。

每个矩形由其 **左下** 顶点和 **右上** 顶点坐标表示：

- 第一个矩形由其左下顶点 `(ax1, ay1)` 和右上顶点 `(ax2, ay2)` 定义。
- 第二个矩形由其左下顶点 `(bx1, by1)` 和右上顶点 `(bx2, by2)` 定义。

**示例 1：**

![Rectangle Area](https://assets.leetcode.com/uploads/2021/05/08/rectangle-plane.png)

```
输入：ax1 = -3, ay1 = 0, ax2 = 3, ay2 = 4, bx1 = 0, by1 = -1, bx2 = 9, by2 = 2
输出：45
```

**示例 2：**

```
输入：ax1 = -2, ay1 = -2, ax2 = 2, ay2 = 2, bx1 = -2, by1 = -2, bx2 = 2, by2 = 2
输出：16
```

**提示：**

- `-104 <= ax1 <= ax2 <= 104`
- `-104 <= ay1 <= ay2 <= 104`
- `-104 <= bx1 <= bx2 <= 104`
- `-104 <= by1 <= by2 <= 104`

## English Statement

Given the coordinates of two **rectilinear** rectangles in a 2D plane, return *the total area covered by the two rectangles*.

The first rectangle is defined by its **bottom-left** corner `(ax1, ay1)` and its **top-right** corner `(ax2, ay2)`.

The second rectangle is defined by its **bottom-left** corner `(bx1, by1)` and its **top-right** corner `(bx2, by2)`.

**Example 1:**

![Rectangle Area](https://assets.leetcode.com/uploads/2021/05/08/rectangle-plane.png)

```
Input: ax1 = -3, ay1 = 0, ax2 = 3, ay2 = 4, bx1 = 0, by1 = -1, bx2 = 9, by2 = 2
Output: 45
```

**Example 2:**

```
Input: ax1 = -2, ay1 = -2, ax2 = 2, ay2 = 2, bx1 = -2, by1 = -2, bx2 = 2, by2 = 2
Output: 16
```

**Constraints:**

- `-104 <= ax1 <= ax2 <= 104`
- `-104 <= ay1 <= ay2 <= 104`
- `-104 <= bx1 <= bx2 <= 104`
- `-104 <= by1 <= by2 <= 104`

## Hints

_No hints available._

## Similar Questions

- [矩形重叠](https://leetcode.cn/problems/rectangle-overlap/) (Easy)
- [人员站位的方案数 II](https://leetcode.cn/problems/find-the-number-of-ways-to-place-people-ii/) (Hard)
- [人员站位的方案数 I](https://leetcode.cn/problems/find-the-number-of-ways-to-place-people-i/) (Medium)
- [求交集区域内的最大正方形面积](https://leetcode.cn/problems/find-the-largest-area-of-square-inside-two-rectangles/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def computeArea(self, ax1: int, ay1: int, ax2: int, ay2: int, bx1: int, by1: int, bx2: int, by2: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int computeArea(int ax1, int ay1, int ax2, int ay2, int bx1, int by1, int bx2, int by2) {
        
    }
};
```
