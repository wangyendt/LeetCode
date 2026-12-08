---
id: "面试题 17.21"
slug: "volume-of-histogram-lcci"
difficulty: "Hard"
category: "LCCI"
tags: ["stack","array","two-pointers","dynamic-programming","monotonic-stack"]
ac_rate: 63.61774261901399
likes: 295
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/volume-of-histogram-lcci/"
leetcode_com_url: "https://leetcode.com/problems/volume-of-histogram-lcci/"
---

# 面试题 17.21. 直方图的水量 / Volume of Histogram LCCI

## 中文题目

给定一个直方图(也称柱状图)，假设有人从上面源源不断地倒水，最后直方图能存多少水量?直方图的宽度为 1。

![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2018/10/22/rainwatertrap.png)

上面是由数组 \[0,1,0,2,1,0,1,3,2,1,2,1\] 表示的直方图，在这种情况下，可以接 6 个单位的水（蓝色部分表示水）。 **感谢 Marcos** 贡献此图。

**示例：**

```
输入：[0,1,0,2,1,0,1,3,2,1,2,1]
输出：6
```

## English Statement

Imagine a histogram (bar graph). Design an algorithm to compute the volume of water it could hold if someone poured water across the top. You can assume that each histogram bar has width 1.

![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2018/10/22/rainwatertrap.png)

The above elevation map is represented by array \[0,1,0,2,1,0,1,3,2,1,2,1\]. In this case, 6 units of water (blue section) are being trapped. Thanks **Marcos** for contributing this image!

**Example:**

```
Input: [0,1,0,2,1,0,1,3,2,1,2,1]
Output: 6
```

## Hints

- 直方图中最高的长方形起什么作用?
- 想象一下最高的长方形、左边第二高的长方形和右边第二高的长方形。水会填满它们之间的区域。你能计算出其面积吗？其余的面积怎么办？
- 为了计算出整体上最高的长方形和左侧最高的长方形之间的面积，你只需遍历直方图并减去这两个长方形之间的任何长方形的面积。你可以在右侧做同样的事情。如何处理剩下的图表?
- 你可以通过重复这个过程来处理图的其余部分：找到最高的长方形和第二高的长方形，然后减去它们之间的长方形的面积。
- 怎样才能更快地找到两边的下一个最高的长方形?
- 你能通过预计算来得出每边下一个最高的长方形是哪个么？
- 作为另一种解决方案，请从每个长方形的角度来考虑。每个长方形上面都有水。每个长方形上面会有多少水？
- 每个长方形的顶部都有水，水的高度应与左侧最高长方形和右侧最高长方形的较小值相匹配，也就是说，water\_on\_top\[i\] = min(tallest\_ bar(0->i), tallest\_bar(i, n))。
- 你应该能在O(N)时间和O(N)空间中解出该题。

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def trap(self, height: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int trap(vector<int>& height) {
        
    }
};
```
