---
id: "1453"
slug: "maximum-number-of-darts-inside-of-a-circular-dartboard"
difficulty: "Hard"
category: "Algorithms"
tags: ["geometry","array","math"]
ac_rate: 40.569033405309284
likes: 46
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-number-of-darts-inside-of-a-circular-dartboard/"
leetcode_com_url: "https://leetcode.com/problems/maximum-number-of-darts-inside-of-a-circular-dartboard/"
---

# 1453. 圆形靶内的最大飞镖数量 / Maximum Number of Darts Inside of a Circular Dartboard

## 中文题目

Alice 向一面非常大的墙上掷出 `n` 支飞镖。给你一个数组 `darts` ，其中 `darts[i] = [xi, yi]` 表示 Alice 掷出的第 `i` 支飞镖落在墙上的位置。

Bob 知道墙上所有 `n` 支飞镖的位置。他想要往墙上放置一个半径为 `r` 的圆形靶。使 Alice 掷出的飞镖尽可能多地落在靶上。

给你整数 `r` ，请返回能够落在 **任意** 半径为 `r` 的圆形靶内或靶上的最大飞镖数。

**示例 1 ：**

![](https://assets.leetcode.com/uploads/2020/04/29/sample_1_1806.png)

```
输入：darts = [[-2,0],[2,0],[0,2],[0,-2]], r = 2
输出：4
解释：如果圆形靶的圆心为 (0,0) ，半径为 2 ，所有的飞镖都落在靶上，此时落在靶上的飞镖数最大，值为 4 。
```

**示例 2 ：**

![](https://assets.leetcode.com/uploads/2020/04/29/sample_2_1806.png)

```
输入：darts = [[-3,0],[3,0],[2,6],[5,4],[0,9],[7,8]], r = 5
输出：5
解释：如果圆形靶的圆心为 (0,4) ，半径为 5 ，则除了 (7,8) 之外的飞镖都落在靶上，此时落在靶上的飞镖数最大，值为 5 。
```

**提示：**

- `1 <= darts.length <= 100`
- `darts[i].length == 2`
- `-104 <= xi, yi <= 104`
- `darts` 中的元素互不相同
- `1 <= r <= 5000`

## English Statement

Alice is throwing `n` darts on a very large wall. You are given an array `darts` where `darts[i] = [xi, yi]` is the position of the `ith` dart that Alice threw on the wall.

Bob knows the positions of the `n` darts on the wall. He wants to place a dartboard of radius `r` on the wall so that the maximum number of darts that Alice throws lie on the dartboard.

Given the integer `r`, return *the maximum number of darts that can lie on the dartboard*.

**Example 1:**

![](https://assets.leetcode.com/uploads/2020/04/29/sample_1_1806.png)

```
Input: darts = [[-2,0],[2,0],[0,2],[0,-2]], r = 2
Output: 4
Explanation: Circle dartboard with center in (0,0) and radius = 2 contain all points.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2020/04/29/sample_2_1806.png)

```
Input: darts = [[-3,0],[3,0],[2,6],[5,4],[0,9],[7,8]], r = 5
Output: 5
Explanation: Circle dartboard with center in (0,4) and radius = 5 contain all points except the point (7,8).
```

**Constraints:**

- `1 <= darts.length <= 100`
- `darts[i].length == 2`
- `-104 <= xi, yi <= 104`
- All the `darts` are unique
- `1 <= r <= 5000`

## Hints

- If there is an optimal solution, you can always move the circle so that two points lie on the boundary of the circle.
- When the radius is fixed, you can find either 0 or 1 or 2 circles that pass two given points at the same time.
- Loop for each pair of points and find the center of the circle, after that count the number of points inside the circle.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def numPoints(self, darts: list[list[int]], r: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numPoints(vector<vector<int>>& darts, int r) {
        
    }
};
```
