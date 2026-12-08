---
id: "3588"
slug: "find-maximum-area-of-a-triangle"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","geometry","array","hash-table","math","enumeration"]
ac_rate: 46.86593151479977
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-maximum-area-of-a-triangle/"
leetcode_com_url: "https://leetcode.com/problems/find-maximum-area-of-a-triangle/"
---

# 3588. 找到最大三角形面积 / Find Maximum Area of a Triangle

## 中文题目

给你一个二维数组 `coords`，大小为 `n x 2`，表示一个无限笛卡尔平面上 `n` 个点的坐标。

找出一个 **最大** 三角形的 **两倍** 面积，其中三角形的三个顶点来自 `coords` 中的任意三个点，并且该三角形至少有一条边与 x 轴或 y 轴平行。严格地说，如果该三角形的最大面积为 `A`，则返回 `2 * A`。

如果不存在这样的三角形，返回 -1。

**注意**，三角形的面积 **不能** 为零。

**示例 1：**

**输入：** coords = \[\[1,1\],\[1,2\],\[3,2\],\[3,3\]\]

**输出：** 2

**解释：**

![](https://assets.leetcode.com/uploads/2025/04/19/image-20250420010047-1.png)

图中的三角形的底边为 1，高为 2。因此，它的面积为 `1/2 * 底边 * 高 = 1`。

**示例 2：**

**输入：** coords = \[\[1,1\],\[2,2\],\[3,3\]\]

**输出：** -1

**解释：**

唯一可能的三角形的顶点是 `(1, 1)`、`(2, 2)` 和 `(3, 3)`。它的任意边都不与 x 轴或 y 轴平行。

**提示：**

- `1 <= n == coords.length <= 105`
- `1 <= coords[i][0], coords[i][1] <= 106`
- 所有 `coords[i]` 都是 **唯一** 的。

## English Statement

You are given a 2D array `coords` of size `n x 2`, representing the coordinates of `n` points in an infinite Cartesian plane.

Find **twice** the **maximum** area of a triangle with its corners at *any* three elements from `coords`, such that at least one side of this triangle is **parallel** to the x-axis or y-axis. Formally, if the maximum area of such a triangle is `A`, return `2 * A`.

If no such triangle exists, return -1.

**Note** that a triangle *cannot* have zero area.

**Example 1:**

**Input:** coords = \[\[1,1\],\[1,2\],\[3,2\],\[3,3\]\]

**Output:** 2

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/04/19/image-20250420010047-1.png)

The triangle shown in the image has a base 1 and height 2. Hence its area is `1/2 * base * height = 1`.

**Example 2:**

**Input:** coords = \[\[1,1\],\[2,2\],\[3,3\]\]

**Output:** -1

**Explanation:**

The only possible triangle has corners `(1, 1)`, `(2, 2)`, and `(3, 3)`. None of its sides are parallel to the x-axis or the y-axis.

**Constraints:**

- `1 <= n == coords.length <= 105`
- `1 <= coords[i][0], coords[i][1] <= 106`
- All `coords[i]` are **unique**.

## Hints

- `area * 2 = base * height`
- Let the base be parallel to the x‑axis or y‑axis
- Sort to find the maximum base for each fixed `x` (or `y`), then the maximum height comes from the extreme values of the other coordinate.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxArea(self, coords: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maxArea(vector<vector<int>>& coords) {
        
    }
};
```
