---
id: "861"
slug: "score-after-flipping-matrix"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","bit-manipulation","array","matrix"]
ac_rate: 80.80114335622693
likes: 275
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/score-after-flipping-matrix/"
leetcode_com_url: "https://leetcode.com/problems/score-after-flipping-matrix/"
---

# 861. 翻转矩阵后的得分 / Score After Flipping Matrix

## 中文题目

给你一个大小为 `m x n` 的二元矩阵 `grid` ，矩阵中每个元素的值为 `0` 或 `1` 。

一次 **移动** 是指选择任一行或列，并转换该行或列中的每一个值：将所有 `0` 都更改为 `1`，将所有 `1` 都更改为 `0`。

在做出任意次数的移动后，将该矩阵的每一行都按照二进制数来解释，矩阵的 **得分** 就是这些数字的总和。

在执行任意次 **移动** 后（含 0 次），返回可能的最高分数。

**示例 1：**

![](https://assets.leetcode.com/uploads/2021/07/23/lc-toogle1.jpg)

```
输入：grid = [[0,0,1,1],[1,0,1,0],[1,1,0,0]]
输出：39
解释：0b1111 + 0b1001 + 0b1111 = 15 + 9 + 15 = 39
```

**示例 2：**

```
输入：grid = [[0]]
输出：1
```

**提示：**

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m, n <= 20`
- `grid[i][j]` 为 `0` 或 `1`

## English Statement

You are given an `m x n` binary matrix `grid`.

A **move** consists of choosing any row or column and toggling each value in that row or column (i.e., changing all `0`'s to `1`'s, and all `1`'s to `0`'s).

Every row of the matrix is interpreted as a binary number, and the **score** of the matrix is the sum of these numbers.

Return *the highest possible **score** after making any number of **moves** (including zero moves)*.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/07/23/lc-toogle1.jpg)

```
Input: grid = [[0,0,1,1],[1,0,1,0],[1,1,0,0]]
Output: 39
Explanation: 0b1111 + 0b1001 + 0b1111 = 15 + 9 + 15 = 39
```

**Example 2:**

```
Input: grid = [[0]]
Output: 1
```

**Constraints:**

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m, n <= 20`
- `grid[i][j]` is either `0` or `1`.

## Hints

_No hints available._

## Similar Questions

- [通过翻转行或列来去除所有的 1](https://leetcode.cn/problems/remove-all-ones-with-row-and-column-flips/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def matrixScore(self, grid: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int matrixScore(vector<vector<int>>& grid) {
        
    }
};
```
