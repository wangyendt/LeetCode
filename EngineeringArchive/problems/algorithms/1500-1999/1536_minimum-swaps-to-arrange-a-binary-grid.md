---
id: "1536"
slug: "minimum-swaps-to-arrange-a-binary-grid"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","matrix"]
ac_rate: 57.48413077605624
likes: 100
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-swaps-to-arrange-a-binary-grid/"
leetcode_com_url: "https://leetcode.com/problems/minimum-swaps-to-arrange-a-binary-grid/"
---

# 1536. 排布二进制网格的最少交换次数 / Minimum Swaps to Arrange a Binary Grid

## 中文题目

给你一个 `n x n` 的二进制网格 `grid`，每一次操作中，你可以选择网格的 **相邻两行** 进行交换。

一个符合要求的网格需要满足主对角线以上的格子全部都是 **0** 。

请你返回使网格满足要求的最少操作次数，如果无法使网格符合要求，请你返回 **-1** 。

主对角线指的是从 `(1, 1)` 到 `(n, n)` 的这些格子。

**示例 1：**

![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/08/02/fw.jpg)

```
输入：grid = [[0,0,1],[1,1,0],[1,0,0]]
输出：3
```

**示例 2：**

![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/08/02/e2.jpg)

```
输入：grid = [[0,1,1,0],[0,1,1,0],[0,1,1,0],[0,1,1,0]]
输出：-1
解释：所有行都是一样的，交换相邻行无法使网格符合要求。
```

**示例 3：**

![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/08/02/e3.jpg)

```
输入：grid = [[1,0,0],[1,1,0],[1,1,1]]
输出：0
```

**提示：**

- `n == grid.length`
- `n == grid[i].length`
- `1 <= n <= 200`
- `grid[i][j]` 要么是 `0` 要么是 `1` 。

## English Statement

Given an `n x n` binary `grid`, in one step you can choose two **adjacent rows** of the grid and swap them.

A grid is said to be **valid** if all the cells above the main diagonal are **zeros**.

Return *the minimum number of steps* needed to make the grid valid, or **-1** if the grid cannot be valid.

The main diagonal of a grid is the diagonal that starts at cell `(1, 1)` and ends at cell `(n, n)`.

**Example 1:**

![](https://assets.leetcode.com/uploads/2020/07/28/fw.jpg)

```
Input: grid = [[0,0,1],[1,1,0],[1,0,0]]
Output: 3
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2020/07/16/e2.jpg)

```
Input: grid = [[0,1,1,0],[0,1,1,0],[0,1,1,0],[0,1,1,0]]
Output: -1
Explanation: All rows are similar, swaps have no effect on the grid.
```

**Example 3:**

![](https://assets.leetcode.com/uploads/2020/07/16/e3.jpg)

```
Input: grid = [[1,0,0],[1,1,0],[1,1,1]]
Output: 0
```

**Constraints:**

- `n == grid.length` `== grid[i].length`
- `1 <= n <= 200`
- `grid[i][j]` is either `0` or `1`

## Hints

- For each row of the grid calculate the most right 1 in the grid in the array maxRight.
- To check if there exist answer, sort maxRight and check if maxRight\[i\] ≤ i for all possible i's.
- If there exist an answer, simulate the swaps.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minSwaps(self, grid: list[list[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minSwaps(vector<vector<int>>& grid) {
        
    }
};
```
