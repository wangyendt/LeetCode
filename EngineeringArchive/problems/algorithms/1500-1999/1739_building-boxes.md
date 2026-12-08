---
id: "1739"
slug: "building-boxes"
difficulty: "Hard"
category: "Algorithms"
tags: ["greedy","math","binary-search"]
ac_rate: 63.02844988035097
likes: 103
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/building-boxes/"
leetcode_com_url: "https://leetcode.com/problems/building-boxes/"
---

# 1739. 放置盒子 / Building Boxes

## 中文题目

有一个立方体房间，其长度、宽度和高度都等于 `n` 个单位。请你在房间里放置 `n` 个盒子，每个盒子都是一个单位边长的立方体。放置规则如下：

- 你可以把盒子放在地板上的任何地方。
- 如果盒子 `x` 需要放置在盒子 `y` 的顶部，那么盒子 `y` 竖直的四个侧面都 **必须** 与另一个盒子或墙相邻。

给你一个整数 `n` ，返回接触地面的盒子的 **最少** 可能数量*。*

**示例 1：**

![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2021/01/24/3-boxes.png)

```
输入：n = 3
输出：3
解释：上图是 3 个盒子的摆放位置。
这些盒子放在房间的一角，对应左侧位置。
```

**示例 2：**

![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2021/01/24/4-boxes.png)

```
输入：n = 4
输出：3
解释：上图是 3 个盒子的摆放位置。
这些盒子放在房间的一角，对应左侧位置。
```

**示例 3：**

![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2021/01/24/10-boxes.png)

```
输入：n = 10
输出：6
解释：上图是 10 个盒子的摆放位置。
这些盒子放在房间的一角，对应后方位置。
```

**提示：**

- `1 <= n <= 109`

## English Statement

You have a cubic storeroom where the width, length, and height of the room are all equal to `n` units. You are asked to place `n` boxes in this room where each box is a cube of unit side length. There are however some rules to placing the boxes:

- You can place the boxes anywhere on the floor.
- If box `x` is placed on top of the box `y`, then each side of the four vertical sides of the box `y` **must** either be adjacent to another box or to a wall.

Given an integer `n`, return *the **minimum** possible number of boxes touching the floor.*

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/01/04/3-boxes.png)

```
Input: n = 3
Output: 3
Explanation: The figure above is for the placement of the three boxes.
These boxes are placed in the corner of the room, where the corner is on the left side.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2021/01/04/4-boxes.png)

```
Input: n = 4
Output: 3
Explanation: The figure above is for the placement of the four boxes.
These boxes are placed in the corner of the room, where the corner is on the left side.
```

**Example 3:**

![](https://assets.leetcode.com/uploads/2021/01/04/10-boxes.png)

```
Input: n = 10
Output: 6
Explanation: The figure above is for the placement of the ten boxes.
These boxes are placed in the corner of the room, where the corner is on the back side.
```

**Constraints:**

- `1 <= n <= 109`

## Hints

- Suppose We can put m boxes on the floor, within all the ways to put the boxes, what’s the maximum number of boxes we can put in?
- The first box should always start in the corner

## Similar Questions

- [物块放置查询](https://leetcode.cn/problems/block-placement-queries/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def minimumBoxes(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumBoxes(int n) {
        
    }
};
```
