---
id: "84"
slug: "largest-rectangle-in-histogram"
difficulty: "Hard"
category: "Algorithms"
tags: ["stack","array","monotonic-stack","range-minimum-maximum-query"]
ac_rate: 50.168360688759755
likes: 3231
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/largest-rectangle-in-histogram/"
leetcode_com_url: "https://leetcode.com/problems/largest-rectangle-in-histogram/"
---

# 84. 柱状图中最大的矩形 / Largest Rectangle in Histogram

## 中文题目

给定 *n* 个非负整数，用来表示柱状图中各个柱子的高度。每个柱子彼此相邻，且宽度为 1 。

求在该柱状图中，能够勾勒出来的矩形的最大面积。

**示例 1:**

![](https://assets.leetcode.com/uploads/2021/01/04/histogram.jpg)

```
输入：heights = [2,1,5,6,2,3]
输出：10
解释：最大的矩形为图中红色区域，面积为 10
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2021/01/04/histogram-1.jpg)

```
输入： heights = [2,4]
输出： 4
```

**提示：**

- `1 <= heights.length <=105`
- `0 <= heights[i] <= 104`

## English Statement

Given an array of integers `heights` representing the histogram's bar height where the width of each bar is `1`, return *the area of the largest rectangle in the histogram*.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/01/04/histogram.jpg)

```
Input: heights = [2,1,5,6,2,3]
Output: 10
Explanation: The above is a histogram where width of each bar is 1.
The largest rectangle is shown in the red area, which has an area = 10 units.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2021/01/04/histogram-1.jpg)

```
Input: heights = [2,4]
Output: 4
```

**Constraints:**

- `1 <= heights.length <= 105`
- `0 <= heights[i] <= 104`

## Hints

_No hints available._

## Similar Questions

- [最大矩形](https://leetcode.cn/problems/maximal-rectangle/) (Hard)
- [好子数组的最大分数](https://leetcode.cn/problems/maximum-score-of-a-good-subarray/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int largestRectangleArea(vector<int>& heights) {
        
    }
};
```
