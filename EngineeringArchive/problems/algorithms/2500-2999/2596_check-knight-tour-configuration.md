---
id: "2596"
slug: "check-knight-tour-configuration"
difficulty: "Medium"
category: "Algorithms"
tags: ["depth-first-search","breadth-first-search","array","matrix","simulation"]
ac_rate: 57.72154729075054
likes: 74
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/check-knight-tour-configuration/"
leetcode_com_url: "https://leetcode.com/problems/check-knight-tour-configuration/"
---

# 2596. 检查骑士巡视方案 / Check Knight Tour Configuration

## 中文题目

骑士在一张 `n x n` 的棋盘上巡视。在 **有效** 的巡视方案中，骑士会从棋盘的 **左上角** 出发，并且访问棋盘上的每个格子 **恰好一次** 。

给你一个 `n x n` 的整数矩阵 `grid` ，由范围 `[0, n * n - 1]` 内的不同整数组成，其中 `grid[row][col]` 表示单元格 `(row, col)` 是骑士访问的第 `grid[row][col]` 个单元格。骑士的行动是从下标 **0** 开始的。

如果 `grid` 表示了骑士的有效巡视方案，返回 `true`；否则返回 `false`。

**注意**，骑士行动时可以垂直移动两个格子且水平移动一个格子，或水平移动两个格子且垂直移动一个格子。下图展示了骑士从某个格子出发可能的八种行动路线。  
 ![](https://pic.leetcode.cn/1694590028-CTMBQL-image.png)

**示例 1：**

![](https://pic.leetcode.cn/1694590044-AmhkRb-image.png)

```
输入：grid = [[0,11,16,5,20],[17,4,19,10,15],[12,1,8,21,6],[3,18,23,14,9],[24,13,2,7,22]]
输出：true
解释：grid 如上图所示，可以证明这是一个有效的巡视方案。
```

**示例 2：**

![](https://pic.leetcode.cn/1694590057-FIMBAG-image.png)

```
输入：grid = [[0,3,6],[5,8,1],[2,7,4]]
输出：false
解释：grid 如上图所示，考虑到骑士第 7 次行动后的位置，第 8 次行动是无效的。
```

**提示：**

- `n == grid.length == grid[i].length`
- `3 <= n <= 7`
- `0 <= grid[row][col] < n * n`
- `grid` 中的所有整数 **互不相同**

## English Statement

There is a knight on an `n x n` chessboard. In a valid configuration, the knight starts **at the top-left cell** of the board and visits every cell on the board **exactly once**.

You are given an `n x n` integer matrix `grid` consisting of distinct integers from the range `[0, n * n - 1]` where `grid[row][col]` indicates that the cell `(row, col)` is the `grid[row][col]th` cell that the knight visited. The moves are **0-indexed**.

Return `true` *if* `grid` *represents a valid configuration of the knight's movements or* `false` *otherwise*.

**Note** that a valid knight move consists of moving two squares vertically and one square horizontally, or two squares horizontally and one square vertically. The figure below illustrates all the possible eight moves of a knight from some cell.

![](https://assets.leetcode.com/uploads/2018/10/12/knight.png)

**Example 1:**

![](https://assets.leetcode.com/uploads/2022/12/28/yetgriddrawio-5.png)

```
Input: grid = [[0,11,16,5,20],[17,4,19,10,15],[12,1,8,21,6],[3,18,23,14,9],[24,13,2,7,22]]
Output: true
Explanation: The above diagram represents the grid. It can be shown that it is a valid configuration.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2022/12/28/yetgriddrawio-6.png)

```
Input: grid = [[0,3,6],[5,8,1],[2,7,4]]
Output: false
Explanation: The above diagram represents the grid. The 8th move of the knight is not valid considering its position after the 7th move.
```

**Constraints:**

- `n == grid.length == grid[i].length`
- `3 <= n <= 7`
- `0 <= grid[row][col] < n * n`
- All integers in `grid` are **unique**.

## Hints

- It is enough to check if each move of the knight is valid.
- Try all cases of the knight's movements to check if a move is valid.

## Similar Questions

- [进击的骑士](https://leetcode.cn/problems/minimum-knight-moves/) (Medium)
- [吃掉所有兵需要的最多移动次数](https://leetcode.cn/problems/maximum-number-of-moves-to-kill-all-pawns/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def checkValidGrid(self, grid: List[List[int]]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool checkValidGrid(vector<vector<int>>& grid) {
        
    }
};
```
