---
id: "2503"
slug: "maximum-number-of-points-from-grid-queries"
difficulty: "Hard"
category: "Algorithms"
tags: ["breadth-first-search","union-find","array","two-pointers","matrix","sorting","heap-priority-queue"]
ac_rate: 48.716784010901655
likes: 59
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-number-of-points-from-grid-queries/"
leetcode_com_url: "https://leetcode.com/problems/maximum-number-of-points-from-grid-queries/"
---

# 2503. 矩阵查询可获得的最大分数 / Maximum Number of Points From Grid Queries

## 中文题目

给你一个大小为 `m x n` 的整数矩阵 `grid` 和一个大小为 `k` 的数组 `queries` 。

找出一个大小为 `k` 的数组 `answer` ，且满足对于每个整数 `queries[i]` ，你从矩阵 **左上角** 单元格开始，重复以下过程：

- 如果 `queries[i]` **严格** 大于你当前所处位置单元格，如果该单元格是第一次访问，则获得 1 分，并且你可以移动到所有 `4` 个方向（上、下、左、右）上任一 **相邻** 单元格。
- 否则，你不能获得任何分，并且结束这一过程。

在过程结束后，`answer[i]` 是你可以获得的最大分数。注意，对于每个查询，你可以访问同一个单元格 **多次** 。

返回结果数组 `answer` 。

**示例 1：**

![](https://assets.leetcode.com/uploads/2025/03/15/image1.png)

```
输入：grid = [[1,2,3],[2,5,7],[3,5,1]], queries = [5,6,2]
输出：[5,8,1]
解释：上图展示了每个查询中访问并获得分数的单元格。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2022/10/20/yetgriddrawio-2.png)

```
输入：grid = [[5,2,1],[1,1,2]], queries = [3]
输出：[0]
解释：无法获得分数，因为左上角单元格的值大于等于 3 。
```

**提示：**

- `m == grid.length`
- `n == grid[i].length`
- `2 <= m, n <= 1000`
- `4 <= m * n <= 105`
- `k == queries.length`
- `1 <= k <= 104`
- `1 <= grid[i][j], queries[i] <= 106`

## English Statement

You are given an `m x n` integer matrix `grid` and an array `queries` of size `k`.

Find an array `answer` of size `k` such that for each integer `queries[i]` you start in the **top left** cell of the matrix and repeat the following process:

- If `queries[i]` is **strictly** greater than the value of the current cell that you are in, then you get one point if it is your first time visiting this cell, and you can move to any **adjacent** cell in all `4` directions: up, down, left, and right.
- Otherwise, you do not get any points, and you end this process.

After the process, `answer[i]` is the **maximum** number of points you can get. **Note** that for each query you are allowed to visit the same cell **multiple** times.

Return *the resulting array* `answer`.

**Example 1:**

![](https://assets.leetcode.com/uploads/2025/03/15/image1.png)

```
Input: grid = [[1,2,3],[2,5,7],[3,5,1]], queries = [5,6,2]
Output: [5,8,1]
Explanation: The diagrams above show which cells we visit to get points for each query.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2022/10/20/yetgriddrawio-2.png)

```
Input: grid = [[5,2,1],[1,1,2]], queries = [3]
Output: [0]
Explanation: We can not get any points because the value of the top left cell is already greater than or equal to 3.
```

**Constraints:**

- `m == grid.length`
- `n == grid[i].length`
- `2 <= m, n <= 1000`
- `4 <= m * n <= 105`
- `k == queries.length`
- `1 <= k <= 104`
- `1 <= grid[i][j], queries[i] <= 106`

## Hints

- The queries are all given to you beforehand so you can answer them in any order you want.
- Sort the queries knowing their original order to be able to build the answer array.
- Run a BFS on the graph and answer the queries in increasing order.

## Similar Questions

- [接雨水 II](https://leetcode.cn/problems/trapping-rain-water-ii/) (Hard)
- [逃离火灾](https://leetcode.cn/problems/escape-the-spreading-fire/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def maxPoints(self, grid: list[list[int]], queries: list[int]) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> maxPoints(vector<vector<int>>& grid, vector<int>& queries) {
        
    }
};
```
