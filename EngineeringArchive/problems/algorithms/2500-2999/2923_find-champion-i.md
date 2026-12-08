---
id: "2923"
slug: "find-champion-i"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","matrix"]
ac_rate: 83.06564245810056
likes: 49
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-champion-i/"
leetcode_com_url: "https://leetcode.com/problems/find-champion-i/"
---

# 2923. 找到冠军 I / Find Champion I

## 中文题目

一场比赛中共有 `n` 支队伍，按从 `0` 到 `n - 1` 编号。

给你一个下标从 **0** 开始、大小为 `n * n` 的二维布尔矩阵 `grid` 。对于满足 `0 <= i, j <= n - 1` 且 `i != j` 的所有 `i, j` ：如果 `grid[i][j] == 1`，那么 `i` 队比 `j` 队 **强** ；否则，`j` 队比 `i` 队 **强** 。

在这场比赛中，如果不存在某支强于 `a` 队的队伍，则认为 `a` 队将会是 **冠军** 。

返回这场比赛中将会成为冠军的队伍。

**示例 1：**

```
输入：grid = [[0,1],[0,0]]
输出：0
解释：比赛中有两支队伍。
grid[0][1] == 1 表示 0 队比 1 队强。所以 0 队是冠军。
```

**示例 2：**

```
输入：grid = [[0,0,1],[1,0,1],[0,0,0]]
输出：1
解释：比赛中有三支队伍。
grid[1][0] == 1 表示 1 队比 0 队强。
grid[1][2] == 1 表示 1 队比 2 队强。
所以 1 队是冠军。
```

**提示：**

- `n == grid.length`
- `n == grid[i].length`
- `2 <= n <= 100`
- `grid[i][j]` 的值为 `0` 或 `1`
- 对于所有 `i`，`  grid[i][i] ` 等于 `0.`
- 对于满足 `i != j` 的所有 `i, j` ，`grid[i][j] != grid[j][i]` 均成立
- 生成的输入满足：如果 `a` 队比 `b` 队强，`b` 队比 `c` 队强，那么 `a` 队比 `c` 队强

## English Statement

There are `n` teams numbered from `0` to `n - 1` in a tournament.

Given a **0-indexed** 2D boolean matrix `grid` of size `n * n`. For all `i, j` that `0 <= i, j <= n - 1` and `i != j` team `i` is **stronger** than team `j` if `grid[i][j] == 1`, otherwise, team `j` is **stronger** than team `i`.

Team `a` will be the **champion** of the tournament if there is no team `b` that is stronger than team `a`.

Return *the team that will be the champion of the tournament.*

**Example 1:**

```
Input: grid = [[0,1],[0,0]]
Output: 0
Explanation: There are two teams in this tournament.
grid[0][1] == 1 means that team 0 is stronger than team 1. So team 0 will be the champion.
```

**Example 2:**

```
Input: grid = [[0,0,1],[1,0,1],[0,0,0]]
Output: 1
Explanation: There are three teams in this tournament.
grid[1][0] == 1 means that team 1 is stronger than team 0.
grid[1][2] == 1 means that team 1 is stronger than team 2.
So team 1 will be the champion.
```

**Constraints:**

- `n == grid.length`
- `n == grid[i].length`
- `2 <= n <= 100`
- `grid[i][j]` is either `0` or `1`.
- For all `i grid[i][i]` is `0.`
- For all `i, j` that `i != j`, `grid[i][j] != grid[j][i]`.
- The input is generated such that if team `a` is stronger than team `b` and team `b` is stronger than team `c`, then team `a` is stronger than team `c`.

## Hints

- The champion should be stronger than all the other teams.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def findChampion(self, grid: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int findChampion(vector<vector<int>>& grid) {
        
    }
};
```
