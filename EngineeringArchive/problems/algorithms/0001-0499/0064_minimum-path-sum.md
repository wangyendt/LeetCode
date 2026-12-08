---
id: "64"
slug: "minimum-path-sum"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming","matrix"]
ac_rate: 72.49740890660922
likes: 1983
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-path-sum/"
leetcode_com_url: "https://leetcode.com/problems/minimum-path-sum/"
---

# 64. 最小路径和 / Minimum Path Sum

## 中文题目

给定一个包含非负整数的 `m x n` 网格 `grid` ，请找出一条从左上角到右下角的路径，使得路径上的数字总和为最小。

**说明：**每次只能向下或者向右移动一步。

**示例 1：**

![](https://assets.leetcode.com/uploads/2020/11/05/minpath.jpg)

```
输入：grid = [[1,3,1],[1,5,1],[4,2,1]]
输出：7
解释：因为路径 1→3→1→1→1 的总和最小。
```

**示例 2：**

```
输入：grid = [[1,2,3],[4,5,6]]
输出：12
```

**提示：**

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m, n <= 200`
- `0 <= grid[i][j] <= 200`

## English Statement

Given a `m x n` `grid` filled with non-negative numbers, find a path from top left to bottom right, which minimizes the sum of all numbers along its path.

**Note:** You can only move either down or right at any point in time.

**Example 1:**

![](https://assets.leetcode.com/uploads/2020/11/05/minpath.jpg)

```
Input: grid = [[1,3,1],[1,5,1],[4,2,1]]
Output: 7
Explanation: Because the path 1 → 3 → 1 → 1 → 1 minimizes the sum.
```

**Example 2:**

```
Input: grid = [[1,2,3],[4,5,6]]
Output: 12
```

**Constraints:**

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m, n <= 200`
- `0 <= grid[i][j] <= 200`

## Hints

_No hints available._

## Similar Questions

- [不同路径](https://leetcode.cn/problems/unique-paths/) (Medium)
- [地下城游戏](https://leetcode.cn/problems/dungeon-game/) (Hard)
- [摘樱桃](https://leetcode.cn/problems/cherry-pickup/) (Hard)
- [网格中的最小路径代价](https://leetcode.cn/problems/minimum-path-cost-in-a-grid/) (Medium)
- [扣分后的最大得分](https://leetcode.cn/problems/maximum-number-of-points-with-cost/) (Medium)
- [网格图中机器人回家的最小代价](https://leetcode.cn/problems/minimum-cost-homecoming-of-a-robot-in-a-grid/) (Medium)
- [矩阵中和能被 K 整除的路径](https://leetcode.cn/problems/paths-in-matrix-whose-sum-is-divisible-by-k/) (Hard)
- [检查是否有路径经过相同数量的 0 和 1](https://leetcode.cn/problems/check-if-there-is-a-path-with-equal-number-of-0s-and-1s/) (Medium)
- [前往目标的最小代价](https://leetcode.cn/problems/minimum-cost-of-a-path-with-special-roads/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minPathSum(vector<vector<int>>& grid) {
        
    }
};
```
