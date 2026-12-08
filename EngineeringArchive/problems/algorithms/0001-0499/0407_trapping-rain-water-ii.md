---
id: "407"
slug: "trapping-rain-water-ii"
difficulty: "Hard"
category: "Algorithms"
tags: ["breadth-first-search","array","matrix","heap-priority-queue"]
ac_rate: 59.39239260785339
likes: 846
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/trapping-rain-water-ii/"
leetcode_com_url: "https://leetcode.com/problems/trapping-rain-water-ii/"
---

# 407. 接雨水 II / Trapping Rain Water II

## 中文题目

给你一个 `m x n` 的矩阵，其中的值均为非负整数，代表二维高度图每个单元的高度，请计算图中形状最多能接多少体积的雨水。

**示例 1:**

![](https://assets.leetcode.com/uploads/2021/04/08/trap1-3d.jpg)

```
输入: heightMap = [[1,4,3,1,3,2],[3,2,1,3,2,4],[2,3,3,2,3,1]]
输出: 4
解释: 下雨后，雨水将会被上图蓝色的方块中。总的接雨水量为1+2+1=4。
```

**示例 2:**

![](https://assets.leetcode.com/uploads/2021/04/08/trap2-3d.jpg)

```
输入: heightMap = [[3,3,3,3,3],[3,2,2,2,3],[3,2,1,2,3],[3,2,2,2,3],[3,3,3,3,3]]
输出: 10
```

**提示:**

- `m == heightMap.length`
- `n == heightMap[i].length`
- `1 <= m, n <= 200`
- `0 <= heightMap[i][j] <= 2 * 104`

## English Statement

Given an `m x n` integer matrix `heightMap` representing the height of each unit cell in a 2D elevation map, return *the volume of water it can trap after raining*.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/04/08/trap1-3d.jpg)

```
Input: heightMap = [[1,4,3,1,3,2],[3,2,1,3,2,4],[2,3,3,2,3,1]]
Output: 4
Explanation: After the rain, water is trapped between the blocks.
We have two small ponds 1 and 3 units trapped.
The total volume of water trapped is 4.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2021/04/08/trap2-3d.jpg)

```
Input: heightMap = [[3,3,3,3,3],[3,2,2,2,3],[3,2,1,2,3],[3,2,2,2,3],[3,3,3,3,3]]
Output: 10
```

**Constraints:**

- `m == heightMap.length`
- `n == heightMap[i].length`
- `1 <= m, n <= 200`
- `0 <= heightMap[i][j] <= 2 * 104`

## Hints

_No hints available._

## Similar Questions

- [接雨水](https://leetcode.cn/problems/trapping-rain-water/) (Hard)
- [矩阵查询可获得的最大分数](https://leetcode.cn/problems/maximum-number-of-points-from-grid-queries/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def trapRainWater(self, heightMap: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int trapRainWater(vector<vector<int>>& heightMap) {
        
    }
};
```
