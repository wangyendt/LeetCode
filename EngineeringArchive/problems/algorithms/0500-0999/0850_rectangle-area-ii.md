---
id: "850"
slug: "rectangle-area-ii"
difficulty: "Hard"
category: "Algorithms"
tags: ["segment-tree","array","ordered-set","sweep-line"]
ac_rate: 63.167485780551104
likes: 299
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/rectangle-area-ii/"
leetcode_com_url: "https://leetcode.com/problems/rectangle-area-ii/"
---

# 850. 矩形面积 II / Rectangle Area II

## 中文题目

给你一个轴对齐的二维数组 `rectangles` 。 对于 `rectangle[i] = [x1, y1, x2, y2]`，其中 `(xi1, yi1)` 是该矩形 **左下角** 的坐标， `(xi2, yi2)` 是该矩形 **右上角** 的坐标。

计算平面中所有 `rectangles` 所覆盖的 **总面积** 。任何被两个或多个矩形覆盖的区域应只计算 **一次** 。

返回 ***总面积*** 。因为答案可能太大，返回 `109 + 7` 的 **模** 。

**示例 1：**

![](https://s3-lc-upload.s3.amazonaws.com/uploads/2018/06/06/rectangle_area_ii_pic.png)

```
输入：rectangles = [[0,0,2,2],[1,0,2,3],[1,0,3,1]]
输出：6
解释：如图所示，三个矩形覆盖了总面积为 6 的区域。
从(1,1)到(2,2)，绿色矩形和红色矩形重叠。
从(1,0)到(2,3)，三个矩形都重叠。
```

**示例 2：**

```
输入：rectangles = [[0,0,1000000000,1000000000]]
输出：49
解释：答案是 1018 对 (109 + 7) 取模的结果， 即 49 。
```

**提示：**

- `1 <= rectangles.length <= 200`
- `rectanges[i].length = 4`
- `0 <= xi1, yi1, xi2, yi2 <= 109`
- `xi1 <= xi2`
- `yi1 <= yi2`
- 所有矩阵面积不为 0。

## English Statement

You are given a 2D array of axis-aligned `rectangles`. Each `rectangle[i] = [xi1, yi1, xi2, yi2]` denotes the `ith` rectangle where `(xi1, yi1)` are the coordinates of the **bottom-left corner**, and `(xi2, yi2)` are the coordinates of the **top-right corner**.

Calculate the **total area** covered by all `rectangles` in the plane. Any area covered by two or more rectangles should only be counted **once**.

Return *the **total area***. Since the answer may be too large, return it **modulo** `109 + 7`.

**Example 1:**

![](https://s3-lc-upload.s3.amazonaws.com/uploads/2018/06/06/rectangle_area_ii_pic.png)

```
Input: rectangles = [[0,0,2,2],[1,0,2,3],[1,0,3,1]]
Output: 6
Explanation: A total area of 6 is covered by all three rectangles, as illustrated in the picture.
From (1,1) to (2,2), the green and red rectangles overlap.
From (1,0) to (2,3), all three rectangles overlap.
```

**Example 2:**

```
Input: rectangles = [[0,0,1000000000,1000000000]]
Output: 49
Explanation: The answer is 1018 modulo (109 + 7), which is 49.
```

**Constraints:**

- `1 <= rectangles.length <= 200`
- `rectanges[i].length == 4`
- `0 <= xi1, yi1, xi2, yi2 <= 109`
- `xi1 <= xi2`
- `yi1 <= yi2`
- All rectangles have non zero area.

## Hints

_No hints available._

## Similar Questions

- [分割正方形 II](https://leetcode.cn/problems/separate-squares-ii/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def rectangleArea(self, rectangles: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int rectangleArea(vector<vector<int>>& rectangles) {
        
    }
};
```
