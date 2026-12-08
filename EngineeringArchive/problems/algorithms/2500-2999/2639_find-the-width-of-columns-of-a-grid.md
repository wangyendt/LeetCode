---
id: "2639"
slug: "find-the-width-of-columns-of-a-grid"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","matrix"]
ac_rate: 78.52886587867539
likes: 34
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/find-the-width-of-columns-of-a-grid/"
leetcode_com_url: "https://leetcode.com/problems/find-the-width-of-columns-of-a-grid/"
---

# 2639. 查询网格图中每一列的宽度 / Find the Width of Columns of a Grid

## 中文题目

给你一个下标从 **0** 开始的 `m x n` 整数矩阵 `grid` 。矩阵中某一列的宽度是这一列数字的最大 **字符串长度** 。

- 比方说，如果 `grid = [[-10], [3], [12]]` ，那么唯一一列的宽度是 `3` ，因为 `-10` 的字符串长度为 `3` 。

请你返回一个大小为 `n` 的整数数组 `ans` ，其中 `ans[i]` 是第 `i` 列的宽度。

一个有 `len` 个数位的整数 `x` ，如果是非负数，那么 **字符串****长度** 为 `len` ，否则为 `len + 1` 。

**示例 1：**

```
输入：grid = [[1],[22],[333]]
输出：[3]
解释：第 0 列中，333 字符串长度为 3 。
```

**示例 2：**

```
输入：grid = [[-15,1,3],[15,7,12],[5,6,-2]]
输出：[3,1,2]
解释：
第 0 列中，只有 -15 字符串长度为 3 。
第 1 列中，所有整数的字符串长度都是 1 。
第 2 列中，12 和 -2 的字符串长度都为 2 。
```

**提示：**

- `m == grid.length`
- `n == grid[i].length`
- ` 1 <= m, n <= 100  `
- `-109 <= grid[r][c] <= 109`

## English Statement

You are given a **0-indexed** `m x n` integer matrix `grid`. The width of a column is the maximum **length** of its integers.

- For example, if `grid = [[-10], [3], [12]]`, the width of the only column is `3` since `-10` is of length `3`.

Return *an integer array* `ans` *of size* `n` *where* `ans[i]` *is the width of the* `ith` *column*.

The **length** of an integer `x` with `len` digits is equal to `len` if `x` is non-negative, and `len + 1` otherwise.

**Example 1:**

```
Input: grid = [[1],[22],[333]]
Output: [3]
Explanation: In the 0th column, 333 is of length 3.
```

**Example 2:**

```
Input: grid = [[-15,1,3],[15,7,12],[5,6,-2]]
Output: [3,1,2]
Explanation: 
In the 0th column, only -15 is of length 3.
In the 1st column, all integers are of length 1. 
In the 2nd column, both 12 and -2 are of length 2.
```

**Constraints:**

- `m == grid.length`
- `n == grid[i].length`
- ` 1 <= m, n <= 100  `
- `-109 <= grid[r][c] <= 109`

## Hints

- You can find the length of a number by dividing it by 10 and then rounding it down again and again until this number becomes equal to 0. Add 1 if this number is negative.
- Traverse the matrix column-wise to find the maximum length in each column.

## Similar Questions

- [下一个更大的数值平衡数](https://leetcode.cn/problems/next-greater-numerically-balanced-number/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def findColumnWidth(self, grid: List[List[int]]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> findColumnWidth(vector<vector<int>>& grid) {
        
    }
};
```
