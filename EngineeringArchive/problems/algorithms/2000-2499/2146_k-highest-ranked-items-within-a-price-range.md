---
id: "2146"
slug: "k-highest-ranked-items-within-a-price-range"
difficulty: "Medium"
category: "Algorithms"
tags: ["breadth-first-search","array","matrix","sorting","heap-priority-queue"]
ac_rate: 45.470702001986304
likes: 48
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/k-highest-ranked-items-within-a-price-range/"
leetcode_com_url: "https://leetcode.com/problems/k-highest-ranked-items-within-a-price-range/"
---

# 2146. 价格范围内最高排名的 K 样物品 / K Highest Ranked Items Within a Price Range

## 中文题目

给你一个下标从 **0** 开始的二维整数数组 `grid` ，它的大小为 `m x n` ，表示一个商店中物品的分布图。数组中的整数含义为：

- `0` 表示无法穿越的一堵墙。
- `1` 表示可以自由通过的一个空格子。
- 所有其他正整数表示该格子内的一样物品的价格。你可以自由经过这些格子。

从一个格子走到上下左右相邻格子花费 `1` 步。

同时给你一个整数数组 `pricing` 和 `start` ，其中 `pricing = [low, high]` 且 `start = [row, col]` ，表示你开始位置为 `(row, col)` ，同时你只对物品价格在 **闭区间** `[low, high]` 之内的物品感兴趣。同时给你一个整数 `k` 。

你想知道给定范围 **内** 且 **排名最高** 的 `k` 件物品的 **位置** 。排名按照优先级从高到低的以下规则制定：

1. 距离：定义为从 `start` 到一件物品的最短路径需要的步数（**较近** 距离的排名更高）。
2. 价格：**较低** 价格的物品有更高优先级，但只考虑在给定范围之内的价格。
3. 行坐标：**较小** 行坐标的有更高优先级。
4. 列坐标：**较小** 列坐标的有更高优先级。

请你返回给定价格内排名最高的 `k` 件物品的坐标，将它们按照排名排序后返回。如果给定价格内少于 `k` 件物品，那么请将它们的坐标 **全部** 返回。

**示例 1：**

![](https://assets.leetcode.com/uploads/2021/12/16/example1drawio.png)

```
输入：grid = [[1,2,0,1],[1,3,0,1],[0,2,5,1]], pricing = [2,5], start = [0,0], k = 3
输出：[[0,1],[1,1],[2,1]]
解释：起点为 (0,0) 。
价格范围为 [2,5] ，我们可以选择的物品坐标为 (0,1)，(1,1)，(2,1) 和 (2,2) 。
这些物品的排名为：
- (0,1) 距离为 1
- (1,1) 距离为 2
- (2,1) 距离为 3
- (2,2) 距离为 4
所以，给定价格范围内排名最高的 3 件物品的坐标为 (0,1)，(1,1) 和 (2,1) 。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2021/12/16/example2drawio1.png)

```
输入：grid = [[1,2,0,1],[1,3,3,1],[0,2,5,1]], pricing = [2,3], start = [2,3], k = 2
输出：[[2,1],[1,2]]
解释：起点为 (2,3) 。
价格范围为 [2,3] ，我们可以选择的物品坐标为 (0,1)，(1,1)，(1,2) 和 (2,1) 。
这些物品的排名为： 
- (2,1) 距离为 2 ，价格为 2
- (1,2) 距离为 2 ，价格为 3
- (1,1) 距离为 3
- (0,1) 距离为 4
所以，给定价格范围内排名最高的 2 件物品的坐标为 (2,1) 和 (1,2) 。
```

**示例 3：**

![](https://assets.leetcode.com/uploads/2021/12/30/example3.png)

```
输入：grid = [[1,1,1],[0,0,1],[2,3,4]], pricing = [2,3], start = [0,0], k = 3
输出：[[2,1],[2,0]]
解释：起点为 (0,0) 。
价格范围为 [2,3] ，我们可以选择的物品坐标为 (2,0) 和 (2,1) 。
这些物品的排名为：
- (2,1) 距离为 5
- (2,0) 距离为 6
所以，给定价格范围内排名最高的 2 件物品的坐标为 (2,1) 和 (2,0) 。
注意，k = 3 但给定价格范围内只有 2 件物品。
```

**提示：**

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m, n <= 105`
- `1 <= m * n <= 105`
- `0 <= grid[i][j] <= 105`
- `pricing.length == 2`
- `2 <= low <= high <= 105`
- `start.length == 2`
- `0 <= row <= m - 1`
- `0 <= col <= n - 1`
- `grid[row][col] > 0`
- `1 <= k <= m * n`

## English Statement

You are given a **0-indexed** 2D integer array `grid` of size `m x n` that represents a map of the items in a shop. The integers in the grid represent the following:

- `0` represents a wall that you cannot pass through.
- `1` represents an empty cell that you can freely move to and from.
- All other positive integers represent the price of an item in that cell. You may also freely move to and from these item cells.

It takes `1` step to travel between adjacent grid cells.

You are also given integer arrays `pricing` and `start` where `pricing = [low, high]` and `start = [row, col]` indicates that you start at the position `(row, col)` and are interested only in items with a price in the range of `[low, high]` (**inclusive**). You are further given an integer `k`.

You are interested in the **positions** of the `k` **highest-ranked** items whose prices are **within** the given price range. The rank is determined by the **first** of these criteria that is different:

1. Distance, defined as the length of the shortest path from the `start` (**shorter** distance has a higher rank).
2. Price (**lower** price has a higher rank, but it must be **in the price range**).
3. The row number (**smaller** row number has a higher rank).
4. The column number (**smaller** column number has a higher rank).

Return *the* `k` *highest-ranked items within the price range **sorted** by their rank (highest to lowest)*. If there are fewer than `k` reachable items within the price range, return ***all** of them*.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/12/16/example1drawio.png)

```
Input: grid = [[1,2,0,1],[1,3,0,1],[0,2,5,1]], pricing = [2,5], start = [0,0], k = 3
Output: [[0,1],[1,1],[2,1]]
Explanation: You start at (0,0).
With a price range of [2,5], we can take items from (0,1), (1,1), (2,1) and (2,2).
The ranks of these items are:
- (0,1) with distance 1
- (1,1) with distance 2
- (2,1) with distance 3
- (2,2) with distance 4
Thus, the 3 highest ranked items in the price range are (0,1), (1,1), and (2,1).
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2021/12/16/example2drawio1.png)

```
Input: grid = [[1,2,0,1],[1,3,3,1],[0,2,5,1]], pricing = [2,3], start = [2,3], k = 2
Output: [[2,1],[1,2]]
Explanation: You start at (2,3).
With a price range of [2,3], we can take items from (0,1), (1,1), (1,2) and (2,1).
The ranks of these items are:
- (2,1) with distance 2, price 2
- (1,2) with distance 2, price 3
- (1,1) with distance 3
- (0,1) with distance 4
Thus, the 2 highest ranked items in the price range are (2,1) and (1,2).
```

**Example 3:**

![](https://assets.leetcode.com/uploads/2021/12/30/example3.png)

```
Input: grid = [[1,1,1],[0,0,1],[2,3,4]], pricing = [2,3], start = [0,0], k = 3
Output: [[2,1],[2,0]]
Explanation: You start at (0,0).
With a price range of [2,3], we can take items from (2,0) and (2,1). 
The ranks of these items are: 
- (2,1) with distance 5
- (2,0) with distance 6
Thus, the 2 highest ranked items in the price range are (2,1) and (2,0). 
Note that k = 3 but there are only 2 reachable items within the price range.
```

**Constraints:**

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m, n <= 105`
- `1 <= m * n <= 105`
- `0 <= grid[i][j] <= 105`
- `pricing.length == 2`
- `2 <= low <= high <= 105`
- `start.length == 2`
- `0 <= row <= m - 1`
- `0 <= col <= n - 1`
- `grid[row][col] > 0`
- `1 <= k <= m * n`

## Hints

- Could you determine the rank of every item efficiently?
- We can perform a breadth-first search from the starting position and know the length of the shortest path from start to every item.
- Sort all the items according to the conditions listed in the problem, and return the first k (or all if less than k exist) items as the answer.

## Similar Questions

- [数组中的第K个最大元素](https://leetcode.cn/problems/kth-largest-element-in-an-array/) (Medium)
- [地图分析](https://leetcode.cn/problems/as-far-from-land-as-possible/) (Medium)
- [奖励最顶尖的 K 名学生](https://leetcode.cn/problems/reward-top-k-students/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def highestRankedKItems(self, grid: List[List[int]], pricing: List[int], start: List[int], k: int) -> List[List[int]]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<int>> highestRankedKItems(vector<vector<int>>& grid, vector<int>& pricing, vector<int>& start, int k) {
        
    }
};
```
