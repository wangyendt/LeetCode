---
id: "836"
slug: "rectangle-overlap"
difficulty: "Easy"
category: "Algorithms"
tags: ["geometry","math"]
ac_rate: 51.42185210887501
likes: 344
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/rectangle-overlap/"
leetcode_com_url: "https://leetcode.com/problems/rectangle-overlap/"
---

# 836. 矩形重叠 / Rectangle Overlap

## 中文题目

矩形以列表 `[x1, y1, x2, y2]` 的形式表示，其中 `(x1, y1)` 为左下角的坐标，`(x2, y2)` 是右上角的坐标。矩形的上下边平行于 x 轴，左右边平行于 y 轴。

如果相交的面积为 **正** ，则称两矩形重叠。需要明确的是，只在角或边接触的两个矩形不构成重叠。

给出两个矩形 `rec1` 和 `rec2` 。如果它们重叠，返回 `true`；否则，返回 `false` 。

**示例 1：**

**输入：** rec1 = \[0,0,2,2\], rec2 = \[1,1,3,3\]

**输出：** true

**解释：**

两个矩形在由 `(1,1)`、`(2,1)`、`(1,2)` 和 `(2,2)` 四个顶点围成的区域内重叠。

该区域的面积大于零，因此两个矩形重叠。

**示例 2：**

**输入：** rec1 = \[0,0,1,1\], rec2 = \[1,0,2,1\]

**输出：** false

**解释：**

两个矩形共用 `x = 1` 处的竖直边，但它们没有任何公共的内部区域。

由于它们的交集面积为零，因此两个矩形不重叠。

**示例 3：**

**输入：** rec1 = \[0,0,1,1\], rec2 = \[2,2,3,3\]

**输出：** false

**解释：**

两个矩形完全分离。矩形 `rec1` 在 `x = 1` 和 `y = 1` 处结束，而矩形 `rec2` 从 `x = 2` 和 `y = 2` 处开始。

因此，它们没有任何公共点，也就不存在重叠。

**提示：**

- `rec1.length == 4`
- `rec2.length == 4`
- `-109 <= rec1[i], rec2[i] <= 109`
- `rec1` 和 `rec2` 表示一个面积不为零的有效矩形

## English Statement

An axis-aligned rectangle is represented as a list `[x1, y1, x2, y2]`, where `(x1, y1)` is the coordinate of its bottom-left corner, and `(x2, y2)` is the coordinate of its top-right corner. Its top and bottom edges are parallel to the X-axis, and its left and right edges are parallel to the Y-axis.

Two rectangles overlap if the area of their intersection is **positive**. To be clear, two rectangles that only touch at the corner or edges do not overlap.

Given two axis-aligned rectangles `rec1` and `rec2`, return `true` *if they overlap, otherwise return* `false`.

**Example 1:**

**Input:** rec1 = \[0,0,2,2\], rec2 = \[1,1,3,3\]

**Output:** true

**Explanation:**

The rectangles overlap in the region with corners at `(1,1)`, `(2,1)`, `(1,2)`, and `(2,2)`.

This region has positive area, so the rectangles overlap.

**Example 2:**

**Input:** rec1 = \[0,0,1,1\], rec2 = \[1,0,2,1\]

**Output:** false

**Explanation:**

The rectangles share the vertical edge where `x = 1`, but they do not have any common interior region.

Since their intersection has zero area, the rectangles do not overlap.

**Example 3:**

**Input:** rec1 = \[0,0,1,1\], rec2 = \[2,2,3,3\]

**Output:** false

**Explanation:**

The rectangles are completely separate. Rectangle `rec1` ends at `x = 1` and `y = 1`, while `rec2` starts at `x = 2` and `y = 2`.

Therefore, they have no common points and do not overlap.

**Constraints:**

- `rec1.length == 4`
- `rec2.length == 4`
- `-109 <= rec1[i], rec2[i] <= 109`
- `rec1` and `rec2` represent a valid rectangle with a non-zero area.

## Hints

_No hints available._

## Similar Questions

- [矩形面积](https://leetcode.cn/problems/rectangle-area/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def isRectangleOverlap(self, rec1: list[int], rec2: list[int]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool isRectangleOverlap(vector<int>& rec1, vector<int>& rec2) {
        
    }
};
```
