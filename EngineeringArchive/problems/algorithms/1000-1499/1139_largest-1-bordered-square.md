---
id: "1139"
slug: "largest-1-bordered-square"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming","matrix"]
ac_rate: 56.23283191628516
likes: 240
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/largest-1-bordered-square/"
leetcode_com_url: "https://leetcode.com/problems/largest-1-bordered-square/"
---

# 1139. 最大的以 1 为边界的正方形 / Largest 1-Bordered Square

## 中文题目

给你一个由若干 `0` 和 `1` 组成的二维网格 `grid`，请你找出边界全部由 `1` 组成的最大 **正方形** 子网格，并返回该子网格中的元素数量。如果不存在，则返回 `0`。

**示例 1：**

```
输入：grid = [[1,1,1],[1,0,1],[1,1,1]]
输出：9
```

**示例 2：**

```
输入：grid = [[1,1,0,0]]
输出：1
```

**提示：**

- `1 <= grid.length <= 100`
- `1 <= grid[0].length <= 100`
- `grid[i][j]` 为 `0` 或 `1`

## English Statement

Given a 2D `grid` of `0`s and `1`s, return the number of elements in the largest **square** subgrid that has all `1`s on its **border**, or `0` if such a subgrid doesn't exist in the `grid`.

**Example 1:**

```
Input: grid = [[1,1,1],[1,0,1],[1,1,1]]
Output: 9
```

**Example 2:**

```
Input: grid = [[1,1,0,0]]
Output: 1
```

**Constraints:**

- `1 <= grid.length <= 100`
- `1 <= grid[0].length <= 100`
- `grid[i][j]` is `0` or `1`

## Hints

- For each square, know how many ones are up, left, down, and right of this square. You can find it in O(N^2) using dynamic programming.
- Now for each square ( O(N^3) ), we can evaluate whether that square is 1-bordered in O(1).

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def largest1BorderedSquare(self, grid: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int largest1BorderedSquare(vector<vector<int>>& grid) {
        
    }
};
```
