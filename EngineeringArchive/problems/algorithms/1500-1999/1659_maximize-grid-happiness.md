---
id: "1659"
slug: "maximize-grid-happiness"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","memoization","dynamic-programming","bitmask"]
ac_rate: 63.94181520180291
likes: 116
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximize-grid-happiness/"
leetcode_com_url: "https://leetcode.com/problems/maximize-grid-happiness/"
---

# 1659. 最大化网格幸福感 / Maximize Grid Happiness

## 中文题目

给你四个整数 `m`、`n`、`introvertsCount` 和 `extrovertsCount` 。有一个 `m x n` 网格，和两种类型的人：内向的人和外向的人。总共有 `introvertsCount` 个内向的人和 `extrovertsCount` 个外向的人。

请你决定网格中应当居住多少人，并为每个人分配一个网格单元。 注意，**不必** 让所有人都生活在网格中。

每个人的 **幸福感** 计算如下：

- 内向的人 **开始** 时有 `120` 个幸福感，但每存在一个邻居（内向的或外向的）他都会 **失去** `30` 个幸福感。
- 外向的人 **开始** 时有 `40` 个幸福感，每存在一个邻居（内向的或外向的）他都会 **得到** `20` 个幸福感。

邻居是指居住在一个人所在单元的上、下、左、右四个直接相邻的单元中的其他人。

**网格幸福感** 是每个人幸福感的 **总和** 。 返回 **最大可能的网格幸福感** 。

**示例 1：**

![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/11/15/grid_happiness.png)

```
输入：m = 2, n = 3, introvertsCount = 1, extrovertsCount = 2
输出：240
解释：假设网格坐标 (row, column) 从 1 开始编号。
将内向的人放置在单元 (1,1) ，将外向的人放置在单元 (1,3) 和 (2,3) 。
- 位于 (1,1) 的内向的人的幸福感：120（初始幸福感）- (0 * 30)（0 位邻居）= 120
- 位于 (1,3) 的外向的人的幸福感：40（初始幸福感）+ (1 * 20)（1 位邻居）= 60
- 位于 (2,3) 的外向的人的幸福感：40（初始幸福感）+ (1 * 20)（1 位邻居）= 60
网格幸福感为：120 + 60 + 60 = 240
上图展示该示例对应网格中每个人的幸福感。内向的人在浅绿色单元中，而外向的人在浅紫色单元中。
```

**示例 2：**

```
输入：m = 3, n = 1, introvertsCount = 2, extrovertsCount = 1
输出：260
解释：将内向的人放置在单元 (1,1) 和 (3,1) ，将外向的人放置在单元 (2,1) 。
- 位于 (1,1) 的内向的人的幸福感：120（初始幸福感）- (1 * 30)（1 位邻居）= 90
- 位于 (2,1) 的外向的人的幸福感：40（初始幸福感）+ (2 * 20)（2 位邻居）= 80
- 位于 (3,1) 的内向的人的幸福感：120（初始幸福感）- (1 * 30)（1 位邻居）= 90
网格幸福感为 90 + 80 + 90 = 260
```

**示例 3：**

```
输入：m = 2, n = 2, introvertsCount = 4, extrovertsCount = 0
输出：240
```

**提示：**

- `1 <= m, n <= 5`
- `0 <= introvertsCount, extrovertsCount <= min(m * n, 6)`

## English Statement

You are given four integers, `m`, `n`, `introvertsCount`, and `extrovertsCount`. You have an `m x n` grid, and there are two types of people: introverts and extroverts. There are `introvertsCount` introverts and `extrovertsCount` extroverts.

You should decide how many people you want to live in the grid and assign each of them one grid cell. Note that you **do not** have to have all the people living in the grid.

The **happiness** of each person is calculated as follows:

- Introverts **start** with `120` happiness and **lose** `30` happiness for each neighbor (introvert or extrovert).
- Extroverts **start** with `40` happiness and **gain** `20` happiness for each neighbor (introvert or extrovert).

Neighbors live in the directly adjacent cells north, east, south, and west of a person's cell.

The **grid happiness** is the **sum** of each person's happiness. Return *the **maximum possible grid happiness**.*

**Example 1:**

![](https://assets.leetcode.com/uploads/2020/11/05/grid_happiness.png)

```
Input: m = 2, n = 3, introvertsCount = 1, extrovertsCount = 2
Output: 240
Explanation: Assume the grid is 1-indexed with coordinates (row, column).
We can put the introvert in cell (1,1) and put the extroverts in cells (1,3) and (2,3).
- Introvert at (1,1) happiness: 120 (starting happiness) - (0 * 30) (0 neighbors) = 120
- Extrovert at (1,3) happiness: 40 (starting happiness) + (1 * 20) (1 neighbor) = 60
- Extrovert at (2,3) happiness: 40 (starting happiness) + (1 * 20) (1 neighbor) = 60
The grid happiness is 120 + 60 + 60 = 240.
The above figure shows the grid in this example with each person's happiness. The introvert stays in the light green cell while the extroverts live on the light purple cells.
```

**Example 2:**

```
Input: m = 3, n = 1, introvertsCount = 2, extrovertsCount = 1
Output: 260
Explanation: Place the two introverts in (1,1) and (3,1) and the extrovert at (2,1).
- Introvert at (1,1) happiness: 120 (starting happiness) - (1 * 30) (1 neighbor) = 90
- Extrovert at (2,1) happiness: 40 (starting happiness) + (2 * 20) (2 neighbors) = 80
- Introvert at (3,1) happiness: 120 (starting happiness) - (1 * 30) (1 neighbor) = 90
The grid happiness is 90 + 80 + 90 = 260.
```

**Example 3:**

```
Input: m = 2, n = 2, introvertsCount = 4, extrovertsCount = 0
Output: 240
```

**Constraints:**

- `1 <= m, n <= 5`
- `0 <= introvertsCount, extrovertsCount <= min(m * n, 6)`

## Hints

- For each cell, it has 3 options, either it is empty, or contains an introvert, or an extrovert.
- You can do DP where you maintain the state of the previous row, the number of remaining introverts and extroverts, the current row and column, and try the 3 options for each cell.
- Assume that the previous columns in the current row already belong to the previous row.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def getMaxGridHappiness(self, m: int, n: int, introvertsCount: int, extrovertsCount: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int getMaxGridHappiness(int m, int n, int introvertsCount, int extrovertsCount) {
        
    }
};
```
