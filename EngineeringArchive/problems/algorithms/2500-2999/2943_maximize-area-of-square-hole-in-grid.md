---
id: "2943"
slug: "maximize-area-of-square-hole-in-grid"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","sorting"]
ac_rate: 54.95668501685657
likes: 31
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximize-area-of-square-hole-in-grid/"
leetcode_com_url: "https://leetcode.com/problems/maximize-area-of-square-hole-in-grid/"
---

# 2943. 最大化网格图中正方形空洞的面积 / Maximize Area of Square Hole in Grid

## 中文题目

给你两个整数 `n` 和 `m`，以及两个整数数组 `hBars` 和 `vBars`。网格由 `n + 2` 条水平线和 `m + 2` 条竖直线组成，形成 1x1 的单元格。网格中的线条从 `1` 开始编号。

你可以从 `hBars` 中 **删除** 一些水平线条，并从 `vBars` 中删除一些竖直线条。注意，其他线条是固定的，无法删除。

返回一个整数表示移除一些线条（可以不移除任何线条）后，网格中 **正方形空洞的最大面积** 。

**示例 1：**

![](https://assets.leetcode.com/uploads/2023/11/05/screenshot-from-2023-11-05-22-40-25.png)

**输入:** n = 2, m = 1, hBars = \[2,3\], vBars = \[2\]

**输出:** 4

**解释:**

左侧图片展示了网格的初始状态。水平线是 `[1,2,3,4]`，竖直线是 `[1,2,3]`。

构造最大正方形空洞的一种方法是移除水平线 2 和竖直线 2。

**示例 2：**

![](https://assets.leetcode.com/uploads/2023/11/04/screenshot-from-2023-11-04-17-01-02.png)

**输入:** n = 1, m = 1, hBars = \[2\], vBars = \[2\]

**输出:** 4

**解释:**

移除水平线 2 和竖直线 2，可以得到最大正方形空洞。

**示例 3：**

![](https://assets.leetcode.com/uploads/2024/03/12/unsaved-image-2.png)

**输入:** n = 2, m = 3, hBars = \[2,3\], vBars = \[2,4\]

**输出:** 4

**解释:**

构造最大正方形空洞的一种方法是移除水平线 3 和竖直线 4。

**提示：**

- `1 <= n <= 109`
- `1 <= m <= 109`
- `1 <= hBars.length <= 100`
- `2 <= hBars[i] <= n + 1`
- `1 <= vBars.length <= 100`
- `2 <= vBars[i] <= m + 1`
- `hBars` 中所有值互不相同。
- `vBars` 中所有值互不相同。

## English Statement

You are given the two integers, `n` and `m` and two integer arrays, `hBars` and `vBars`. The grid has `n + 2` horizontal and `m + 2` vertical bars, creating 1 x 1 unit cells. The bars are indexed starting from `1`.

You can **remove** some of the bars in `hBars` from horizontal bars and some of the bars in `vBars` from vertical bars. Note that other bars are fixed and cannot be removed.

Return an integer denoting the **maximum area** of a *square-shaped* hole in the grid, after removing some bars (possibly none).

**Example 1:**

![](https://assets.leetcode.com/uploads/2023/11/05/screenshot-from-2023-11-05-22-40-25.png)

**Input:** n = 2, m = 1, hBars = \[2,3\], vBars = \[2\]

**Output:** 4

**Explanation:**

The left image shows the initial grid formed by the bars. The horizontal bars are `[1,2,3,4]`, and the vertical bars are `[1,2,3]`.

One way to get the maximum square-shaped hole is by removing horizontal bar 2 and vertical bar 2.

**Example 2:**

![](https://assets.leetcode.com/uploads/2023/11/04/screenshot-from-2023-11-04-17-01-02.png)

**Input:** n = 1, m = 1, hBars = \[2\], vBars = \[2\]

**Output:** 4

**Explanation:**

To get the maximum square-shaped hole, we remove horizontal bar 2 and vertical bar 2.

**Example 3:**

![](https://assets.leetcode.com/uploads/2024/03/12/unsaved-image-2.png)

**Input:** n = 2, m = 3, hBars = \[2,3\], vBars = \[2,4\]

**Output:** 4

**Explanation:**

One way to get the maximum square-shaped hole is by removing horizontal bar 3, and vertical bar 4.

**Constraints:**

- `1 <= n <= 109`
- `1 <= m <= 109`
- `1 <= hBars.length <= 100`
- `2 <= hBars[i] <= n + 1`
- `1 <= vBars.length <= 100`
- `2 <= vBars[i] <= m + 1`
- All values in `hBars` are distinct.
- All values in `vBars` are distinct.

## Hints

- Sort `hBars` and `vBars` and consider them separately.
- Compute the longest sequence of consecutive integer values in each array, denoted as `[hx, hy]` and `[vx, vy]`, respectively.
- The maximum square length we can get is `min(hy - hx + 2, vy - vx + 2)`.
- Square the maximum square length to get the area.

## Similar Questions

- [最大正方形](https://leetcode.cn/problems/maximal-square/) (Medium)
- [移除栅栏得到的正方形田地的最大面积](https://leetcode.cn/problems/maximum-square-area-by-removing-fences-from-a-field/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maximizeSquareHoleArea(self, n: int, m: int, hBars: List[int], vBars: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maximizeSquareHoleArea(int n, int m, vector<int>& hBars, vector<int>& vBars) {
        
    }
};
```
