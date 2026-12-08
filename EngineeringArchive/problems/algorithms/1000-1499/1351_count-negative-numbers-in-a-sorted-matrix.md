---
id: "1351"
slug: "count-negative-numbers-in-a-sorted-matrix"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","binary-search","matrix"]
ac_rate: 75.67149955125417
likes: 220
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/count-negative-numbers-in-a-sorted-matrix/"
leetcode_com_url: "https://leetcode.com/problems/count-negative-numbers-in-a-sorted-matrix/"
---

# 1351. 统计有序矩阵中的负数 / Count Negative Numbers in a Sorted Matrix

## 中文题目

给你一个 `m * n` 的矩阵 `grid`，矩阵中的元素无论是按行还是按列，都以非严格递减顺序排列。 请你统计并返回 `grid` 中 **负数** 的数目。

**示例 1：**

```
输入：grid = [[4,3,2,-1],[3,2,1,-1],[1,1,-1,-2],[-1,-1,-2,-3]]
输出：8
解释：矩阵中共有 8 个负数。
```

**示例 2：**

```
输入：grid = [[3,2],[1,0]]
输出：0
```

**提示：**

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m, n <= 100`
- `-100 <= grid[i][j] <= 100`

**进阶：**你可以设计一个时间复杂度为 `O(n + m)` 的解决方案吗？

## English Statement

Given a `m x n` matrix `grid` which is sorted in non-increasing order both row-wise and column-wise, return *the number of **negative** numbers in* `grid`.

**Example 1:**

```
Input: grid = [[4,3,2,-1],[3,2,1,-1],[1,1,-1,-2],[-1,-1,-2,-3]]
Output: 8
Explanation: There are 8 negatives number in the matrix.
```

**Example 2:**

```
Input: grid = [[3,2],[1,0]]
Output: 0
```

**Constraints:**

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m, n <= 100`
- `-100 <= grid[i][j] <= 100`

**Follow up:** Could you find an `O(n + m)` solution?

## Hints

- Use binary search for optimization or simply brute force.

## Similar Questions

- [正整数和负整数的最大计数](https://leetcode.cn/problems/maximum-count-of-positive-integer-and-negative-integer/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def countNegatives(self, grid: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countNegatives(vector<vector<int>>& grid) {
        
    }
};
```
