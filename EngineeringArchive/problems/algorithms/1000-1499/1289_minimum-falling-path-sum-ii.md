---
id: "1289"
slug: "minimum-falling-path-sum-ii"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","dynamic-programming","matrix"]
ac_rate: 62.67011908335835
likes: 239
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-falling-path-sum-ii/"
leetcode_com_url: "https://leetcode.com/problems/minimum-falling-path-sum-ii/"
---

# 1289. 下降路径最小和  II / Minimum Falling Path Sum II

## 中文题目

给你一个 `n x n` 整数矩阵 `grid` ，请你返回 **非零偏移下降路径** 数字和的最小值。

**非零偏移下降路径** 定义为：从 `grid` 数组中的每一行选择一个数字，且按顺序选出来的数字中，相邻数字不在原数组的同一列。

**示例 1：**

![](https://assets.leetcode.com/uploads/2021/08/10/falling-grid.jpg)

```
输入：grid = [[1,2,3],[4,5,6],[7,8,9]]
输出：13
解释：
所有非零偏移下降路径包括：
[1,5,9], [1,5,7], [1,6,7], [1,6,8],
[2,4,8], [2,4,9], [2,6,7], [2,6,8],
[3,4,8], [3,4,9], [3,5,7], [3,5,9]
下降路径中数字和最小的是 [1,5,7] ，所以答案是 13 。
```

**示例 2：**

```
输入：grid = [[7]]
输出：7
```

**提示：**

- `n == grid.length == grid[i].length`
- `1 <= n <= 200`
- `-99 <= grid[i][j] <= 99`

## English Statement

Given an `n x n` integer matrix `grid`, return *the minimum sum of a **falling path with non-zero shifts***.

A **falling path with non-zero shifts** is a choice of exactly one element from each row of `grid` such that no two elements chosen in adjacent rows are in the same column.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/08/10/falling-grid.jpg)

```
Input: grid = [[1,2,3],[4,5,6],[7,8,9]]
Output: 13
Explanation: 
The possible falling paths are:
[1,5,9], [1,5,7], [1,6,7], [1,6,8],
[2,4,8], [2,4,9], [2,6,7], [2,6,8],
[3,4,8], [3,4,9], [3,5,7], [3,5,9]
The falling path with the smallest sum is [1,5,7], so the answer is 13.
```

**Example 2:**

```
Input: grid = [[7]]
Output: 7
```

**Constraints:**

- `n == grid.length == grid[i].length`
- `1 <= n <= 200`
- `-99 <= grid[i][j] <= 99`

## Hints

- Use dynamic programming.
- Let dp\[i\]\[j\] be the answer for the first i rows such that column j is chosen from row i.
- Use the concept of cumulative array to optimize the complexity of the solution.

## Similar Questions

- [下降路径最小和](https://leetcode.cn/problems/minimum-falling-path-sum/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minFallingPathSum(self, grid: list[list[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minFallingPathSum(vector<vector<int>>& grid) {
        
    }
};
```
