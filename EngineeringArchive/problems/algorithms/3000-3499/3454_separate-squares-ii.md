---
id: "3454"
slug: "separate-squares-ii"
difficulty: "Hard"
category: "Algorithms"
tags: ["segment-tree","array","binary-search","sweep-line"]
ac_rate: 61.23672490578966
likes: 24
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/separate-squares-ii/"
leetcode_com_url: "https://leetcode.com/problems/separate-squares-ii/"
---

# 3454. 分割正方形 II / Separate Squares II

## 中文题目

给你一个二维整数数组 `squares` ，其中 `squares[i] = [xi, yi, li]` 表示一个与 x 轴平行的正方形的左下角坐标和正方形的边长。

找到一个**最小的** y 坐标，它对应一条水平线，该线需要满足它以上正方形的总面积 **等于** 该线以下正方形的总面积。

答案如果与实际答案的误差在 `10-5` 以内，将视为正确答案。

**注意**：正方形 **可能会** 重叠。重叠区域只 **统计一次** 。

**示例 1：**

**输入：** squares = \[\[0,0,1\],\[2,2,1\]\]

**输出：** 1.00000

**解释：**

![](https://pic.leetcode.cn/1739609602-zhNmeC-4065example1drawio.png)

任何在 `y = 1` 和 `y = 2` 之间的水平线都会有 1 平方单位的面积在其上方，1 平方单位的面积在其下方。最小的 y 坐标是 1。

**示例 2：**

**输入：** squares = \[\[0,0,2\],\[1,1,1\]\]

**输出：** 1.00000

**解释：**

![](https://pic.leetcode.cn/1739609605-ezeVgk-4065example2drawio.png)

由于蓝色正方形和红色正方形有重叠区域且重叠区域只统计一次。所以直线 `y = 1` 将正方形分割成两部分且面积相等。

**提示：**

- `1 <= squares.length <= 5 * 104`
- `squares[i] = [xi, yi, li]`
- `squares[i].length == 3`
- `0 <= xi, yi <= 109`
- `1 <= li <= 109`
- 所有正方形的总面积不超过 `1015`。

## English Statement

You are given a 2D integer array `squares`. Each `squares[i] = [xi, yi, li]` represents the coordinates of the bottom-left point and the side length of a square parallel to the x-axis.

Find the **minimum** y-coordinate value of a horizontal line such that the total area covered by squares above the line *equals* the total area covered by squares below the line.

Answers within `10-5` of the actual answer will be accepted.

**Note**: Squares **may** overlap. Overlapping areas should be counted **only once** in this version.

**Example 1:**

**Input:** squares = \[\[0,0,1\],\[2,2,1\]\]

**Output:** 1.00000

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/01/15/4065example1drawio.png)

Any horizontal line between `y = 1` and `y = 2` results in an equal split, with 1 square unit above and 1 square unit below. The minimum y-value is 1.

**Example 2:**

**Input:** squares = \[\[0,0,2\],\[1,1,1\]\]

**Output:** 1.00000

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/01/15/4065example2drawio.png)

Since the blue square overlaps with the red square, it will not be counted again. Thus, the line `y = 1` splits the squares into two equal parts.

**Constraints:**

- `1 <= squares.length <= 5 * 104`
- `squares[i] = [xi, yi, li]`
- `squares[i].length == 3`
- `0 <= xi, yi <= 109`
- `1 <= li <= 109`
- The total area of all the squares will not exceed `1015`.

## Hints

- Use a line sweep and a segment tree.
- The line must lie in one of the squares.

## Similar Questions

- [矩形面积 II](https://leetcode.cn/problems/rectangle-area-ii/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def separateSquares(self, squares: List[List[int]]) -> float:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    double separateSquares(vector<vector<int>>& squares) {
        
    }
};
```
