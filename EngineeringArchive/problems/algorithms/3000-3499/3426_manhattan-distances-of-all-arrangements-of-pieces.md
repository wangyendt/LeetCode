---
id: "3426"
slug: "manhattan-distances-of-all-arrangements-of-pieces"
difficulty: "Hard"
category: "Algorithms"
tags: ["math","combinatorics"]
ac_rate: 56.43879173290938
likes: 7
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/manhattan-distances-of-all-arrangements-of-pieces/"
leetcode_com_url: "https://leetcode.com/problems/manhattan-distances-of-all-arrangements-of-pieces/"
---

# 3426. 所有安放棋子方案的曼哈顿距离 / Manhattan Distances of All Arrangements of Pieces

## 中文题目

给你三个整数 `m` ，`n` 和 `k` 。

给你一个大小为 `m x n` 的矩形格子，它包含 `k` 个没有差别的棋子。请你返回所有放置棋子的 **合法方案** 中，每对棋子之间的曼哈顿距离之和。

一个 **合法方案** 指的是将所有 `k` 个棋子都放在格子中且一个格子里 **至多** 只有一个棋子。

由于答案可能很大， 请你将它对 `109 + 7` **取余** 后返回。

两个格子 `(xi, yi)` 和 `(xj, yj)` 的曼哈顿距离定义为 `|xi - xj| + |yi - yj|` 。

**示例 1：**

**输入：**m = 2, n = 2, k = 2

**输出：**8

**解释：**

放置棋子的合法方案包括：

![](https://assets.leetcode.com/uploads/2024/12/25/4040example1.drawio)![](https://assets.leetcode.com/uploads/2024/12/25/untitled-diagramdrawio.png)

- 前 4 个方案中，两个棋子的曼哈顿距离都为 1 。
- 后 2 个方案中，两个棋子的曼哈顿距离都为 2 。

所以所有方案的总曼哈顿距离之和为 `1 + 1 + 1 + 1 + 2 + 2 = 8` 。

**示例 2：**

**输入：**m = 1, n = 4, k = 3

**输出：**20

**解释：**

放置棋子的合法方案包括：

![](https://assets.leetcode.com/uploads/2024/12/25/4040example2drawio.png)

- 第一个和最后一个方案的曼哈顿距离分别为 `1 + 1 + 2 = 4` 。
- 中间两种方案的曼哈顿距离分别为 `1 + 2 + 3 = 6` 。

所以所有方案的总曼哈顿距离之和为 `4 + 6 + 6 + 4 = 20` 。

**提示：**

- `1 <= m, n <= 105`
- `2 <= m * n <= 105`
- `2 <= k <= m * n`

## English Statement

You are given three integers `m`, `n`, and `k`.

There is a rectangular grid of size `m × n` containing `k` identical pieces. Return the sum of Manhattan distances between every pair of pieces over all **valid arrangements** of pieces.

A **valid arrangement** is a placement of all `k` pieces on the grid with **at most** one piece per cell.

Since the answer may be very large, return it **modulo** `109 + 7`.

The Manhattan Distance between two cells `(xi, yi)` and `(xj, yj)` is `|xi - xj| + |yi - yj|`.

**Example 1:**

**Input:** m = 2, n = 2, k = 2

**Output:** 8

**Explanation:**

The valid arrangements of pieces on the board are:

![](https://assets.leetcode.com/uploads/2024/12/25/4040example1.drawio)![](https://assets.leetcode.com/uploads/2024/12/25/untitled-diagramdrawio.png)

- In the first 4 arrangements, the Manhattan distance between the two pieces is 1.
- In the last 2 arrangements, the Manhattan distance between the two pieces is 2.

Thus, the total Manhattan distance across all valid arrangements is `1 + 1 + 1 + 1 + 2 + 2 = 8`.

**Example 2:**

**Input:** m = 1, n = 4, k = 3

**Output:** 20

**Explanation:**

The valid arrangements of pieces on the board are:

![](https://assets.leetcode.com/uploads/2024/12/25/4040example2drawio.png)

- The first and last arrangements have a total Manhattan distance of `1 + 1 + 2 = 4`.
- The middle two arrangements have a total Manhattan distance of `1 + 2 + 3 = 6`.

The total Manhattan distance between all pairs of pieces across all arrangements is `4 + 6 + 6 + 4 = 20`.

**Constraints:**

- `1 <= m, n <= 105`
- `2 <= m * n <= 105`
- `2 <= k <= m * n`

## Hints

- Fix two pieces in two specific locations and find the number of boards where this can happen.
- A particular pair of positions will be counted exactly `C(m * n - 2, k - 2)` times. Calculate the total distance for all pairs of positions and multiply it with `C(m * n - 2, k - 2)`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def distanceSum(self, m: int, n: int, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int distanceSum(int m, int n, int k) {
        
    }
};
```
