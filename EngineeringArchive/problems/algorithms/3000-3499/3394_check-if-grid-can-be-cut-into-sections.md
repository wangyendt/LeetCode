---
id: "3394"
slug: "check-if-grid-can-be-cut-into-sections"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","sorting"]
ac_rate: 41.875935473141524
likes: 10
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/check-if-grid-can-be-cut-into-sections/"
leetcode_com_url: "https://leetcode.com/problems/check-if-grid-can-be-cut-into-sections/"
---

# 3394. 判断网格图能否被切割成块 / Check if Grid can be Cut into Sections

## 中文题目

给你一个整数 `n` 表示一个 `n x n` 的网格图，坐标原点是这个网格图的左下角。同时给你一个二维坐标数组 `rectangles` ，其中 `rectangles[i]` 的格式为 `[startx, starty, endx, endy]` ，表示网格图中的一个矩形。每个矩形定义如下：

- `(startx, starty)`：矩形的左下角。
- `(endx, endy)`：矩形的右上角。

**注意** ，矩形相互之间不会重叠。你的任务是判断是否能找到两条 **要么都垂直要么都水平** 的 **两条切割线** ，满足：

- 切割得到的三个部分分别都 **至少** 包含一个矩形。
- 每个矩形都 **恰好仅** 属于一个切割得到的部分。

如果可以得到这样的切割，请你返回 `true` ，否则返回 `false` 。

**示例 1：**

**输入：**n = 5, rectangles = \[\[1,0,5,2\],\[0,2,2,4\],\[3,2,5,3\],\[0,4,4,5\]\]

**输出：**true

**解释：**

![](https://assets.leetcode.com/uploads/2024/10/23/tt1drawio.png)

网格图如上所示，我们可以在 `y = 2` 和 `y = 4` 处进行水平切割，所以返回 true 。

**示例 2：**

**输入：**n = 4, rectangles = \[\[0,0,1,1\],\[2,0,3,4\],\[0,2,2,3\],\[3,0,4,3\]\]

**输出：**true

**解释：**

![](https://assets.leetcode.com/uploads/2024/10/23/tc2drawio.png)

我们可以在 `x = 2` 和 `x = 3` 处进行竖直切割，所以返回 true 。

**示例 3：**

**输入：**n = 4, rectangles = \[\[0,2,2,4\],\[1,0,3,2\],\[2,2,3,4\],\[3,0,4,2\],\[3,2,4,4\]\]

**输出：**false

**解释：**

我们无法进行任何两条水平或者两条竖直切割并且满足题目要求，所以返回 false 。

**提示：**

- `3 <= n <= 109`
- `3 <= rectangles.length <= 105`
- `0 <= rectangles[i][0] < rectangles[i][2] <= n`
- `0 <= rectangles[i][1] < rectangles[i][3] <= n`
- 矩形之间两两不会有重叠。

## English Statement

You are given an integer `n` representing the dimensions of an `n x n` grid, with the origin at the bottom-left corner of the grid. You are also given a 2D array of coordinates `rectangles`, where `rectangles[i]` is in the form `[startx, starty, endx, endy]`, representing a rectangle on the grid. Each rectangle is defined as follows:

- `(startx, starty)`: The bottom-left corner of the rectangle.
- `(endx, endy)`: The top-right corner of the rectangle.

**Note** that the rectangles do not overlap. Your task is to determine if it is possible to make **either two horizontal or two vertical cuts** on the grid such that:

- Each of the three resulting sections formed by the cuts contains **at least** one rectangle.
- Every rectangle belongs to **exactly** one section.

Return `true` if such cuts can be made; otherwise, return `false`.

**Example 1:**

**Input:** n = 5, rectangles = \[\[1,0,5,2\],\[0,2,2,4\],\[3,2,5,3\],\[0,4,4,5\]\]

**Output:** true

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/10/23/tt1drawio.png)

The grid is shown in the diagram. We can make horizontal cuts at `y = 2` and `y = 4`. Hence, output is true.

**Example 2:**

**Input:** n = 4, rectangles = \[\[0,0,1,1\],\[2,0,3,4\],\[0,2,2,3\],\[3,0,4,3\]\]

**Output:** true

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/10/23/tc2drawio.png)

We can make vertical cuts at `x = 2` and `x = 3`. Hence, output is true.

**Example 3:**

**Input:** n = 4, rectangles = \[\[0,2,2,4\],\[1,0,3,2\],\[2,2,3,4\],\[3,0,4,2\],\[3,2,4,4\]\]

**Output:** false

**Explanation:**

We cannot make two horizontal or two vertical cuts that satisfy the conditions. Hence, output is false.

**Constraints:**

- `3 <= n <= 109`
- `3 <= rectangles.length <= 105`
- `0 <= rectangles[i][0] < rectangles[i][2] <= n`
- `0 <= rectangles[i][1] < rectangles[i][3] <= n`
- No two rectangles overlap.

## Hints

- For each rectangle, consider ranges `[start_x, end_x]` and `[start_y, end_y]` separately.
- For x and y directions, check whether we can split it into 3 parts.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def checkValidCuts(self, n: int, rectangles: List[List[int]]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool checkValidCuts(int n, vector<vector<int>>& rectangles) {
        
    }
};
```
