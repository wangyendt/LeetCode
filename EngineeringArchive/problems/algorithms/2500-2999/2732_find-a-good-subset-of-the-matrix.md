---
id: "2732"
slug: "find-a-good-subset-of-the-matrix"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","array","hash-table","matrix"]
ac_rate: 71.08248640983219
likes: 51
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/find-a-good-subset-of-the-matrix/"
leetcode_com_url: "https://leetcode.com/problems/find-a-good-subset-of-the-matrix/"
---

# 2732. 找到矩阵中的好子集 / Find a Good Subset of the Matrix

## 中文题目

给你一个下标从 **0** 开始大小为 `m x n` 的二进制矩阵 `grid` 。

从原矩阵中选出若干行构成一个行的 **非空** 子集，如果子集中任何一列的和至多为子集大小的一半，那么我们称这个子集是 **好子集**。

更正式的，如果选出来的行子集大小（即行的数量）为 k，那么每一列的和至多为 `floor(k / 2)` 。

请你返回一个整数数组，它包含好子集的行下标，请你将其 **升序** 返回。

如果有多个好子集，你可以返回任意一个。如果没有好子集，请你返回一个空数组。

一个矩阵 `grid` 的行 **子集** ，是删除 `grid` 中某些（也可能不删除）行后，剩余行构成的元素集合。

**示例 1：**

```
输入：grid = [[0,1,1,0],[0,0,0,1],[1,1,1,1]]
输出：[0,1]
解释：我们可以选择第 0 和第 1 行构成一个好子集。
选出来的子集大小为 2 。
- 第 0 列的和为 0 + 0 = 0 ，小于等于子集大小的一半。
- 第 1 列的和为 1 + 0 = 1 ，小于等于子集大小的一半。
- 第 2 列的和为 1 + 0 = 1 ，小于等于子集大小的一半。
- 第 3 列的和为 0 + 1 = 1 ，小于等于子集大小的一半。
```

**示例 2：**

```
输入：grid = [[0]]
输出：[0]
解释：我们可以选择第 0 行构成一个好子集。
选出来的子集大小为 1 。
- 第 0 列的和为 0 ，小于等于子集大小的一半。
```

**示例 3：**

```
输入：grid = [[1,1,1],[1,1,1]]
输出：[]
解释：没有办法得到一个好子集。
```

**提示：**

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m <= 104`
- `1 <= n <= 5`
- `grid[i][j]` 要么是 `0` ，要么是 `1` 。

## English Statement

You are given a **0-indexed** `m x n` binary matrix `grid`.

Let us call a **non-empty** subset of rows **good** if the sum of each column of the subset is at most half of the length of the subset.

More formally, if the length of the chosen subset of rows is `k`, then the sum of each column should be at most `floor(k / 2)`.

Return *an integer array that contains row indices of a good subset sorted in **ascending** order.*

If there are multiple good subsets, you can return any of them. If there are no good subsets, return an empty array.

A **subset** of rows of the matrix `grid` is any matrix that can be obtained by deleting some (possibly none or all) rows from `grid`.

**Example 1:**

```
Input: grid = [[0,1,1,0],[0,0,0,1],[1,1,1,1]]
Output: [0,1]
Explanation: We can choose the 0th and 1st rows to create a good subset of rows.
The length of the chosen subset is 2.
- The sum of the 0th column is 0 + 0 = 0, which is at most half of the length of the subset.
- The sum of the 1st column is 1 + 0 = 1, which is at most half of the length of the subset.
- The sum of the 2nd column is 1 + 0 = 1, which is at most half of the length of the subset.
- The sum of the 3rd column is 0 + 1 = 1, which is at most half of the length of the subset.
```

**Example 2:**

```
Input: grid = [[0]]
Output: [0]
Explanation: We can choose the 0th row to create a good subset of rows.
The length of the chosen subset is 1.
- The sum of the 0th column is 0, which is at most half of the length of the subset.
```

**Example 3:**

```
Input: grid = [[1,1,1],[1,1,1]]
Output: []
Explanation: It is impossible to choose any subset of rows to create a good subset.
```

**Constraints:**

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m <= 104`
- `1 <= n <= 5`
- `grid[i][j]` is either `0` or `1`.

## Hints

- It can be proven, that if there exists a good subset of rows then there exists a good subset of rows with the size of either 1 or 2.
- To check if there exists a good subset of rows of size 1, we check if there exists a row containing only zeros, if it does, we return its index as a good subset.
- To check if there exists a good subset of rows of size 2, we iterate over two bit-masks, check if both are presented in the array and if they form a good subset, if they do, return their indices as a good subset.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def goodSubsetofBinaryMatrix(self, grid: List[List[int]]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> goodSubsetofBinaryMatrix(vector<vector<int>>& grid) {
        
    }
};
```
