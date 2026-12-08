---
id: "3257"
slug: "maximum-value-sum-by-placing-three-rooks-ii"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","dynamic-programming","enumeration","matrix"]
ac_rate: 34.47143795141169
likes: 19
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-value-sum-by-placing-three-rooks-ii/"
leetcode_com_url: "https://leetcode.com/problems/maximum-value-sum-by-placing-three-rooks-ii/"
---

# 3257. 放三个车的价值之和最大 II / Maximum Value Sum by Placing Three Rooks II

## 中文题目

给你一个 `m x n` 的二维整数数组 `board` ，它表示一个国际象棋棋盘，其中 `board[i][j]` 表示格子 `(i, j)` 的 **价值** 。

处于 **同一行** 或者 **同一列** 车会互相 **攻击** 。你需要在棋盘上放三个车，确保它们两两之间都 **无法互相攻击** 。

请你返回满足上述条件下，三个车所在格子 **值** 之和 **最大** 为多少。

**示例 1：**

**输入：**board = \[\[-3,1,1,1\],\[-3,1,-3,1\],\[-3,2,1,1\]\]

**输出：**4

**解释：**

![](https://assets.leetcode.com/uploads/2024/08/08/rooks2.png)

我们可以将车分别放在格子 `(0, 2)` ，`(1, 3)` 和 `(2, 1)` 处，价值之和为 `1 + 1 + 2 = 4` 。

**示例 2：**

**输入：**board = \[\[1,2,3\],\[4,5,6\],\[7,8,9\]\]

**输出：**15

**解释：**

我们可以将车分别放在格子 `(0, 0)` ，`(1, 1)` 和 `(2, 2)` 处，价值之和为 `1 + 5 + 9 = 15` 。

**示例 3：**

**输入：**board = \[\[1,1,1\],\[1,1,1\],\[1,1,1\]\]

**输出：**3

**解释：**

我们可以将车分别放在格子 `(0, 2)` ，`(1, 1)` 和 `(2, 0)` 处，价值之和为 `1 + 1 + 1 = 3` 。

**提示：**

- `3 <= m == board.length <= 500`
- `3 <= n == board[i].length <= 500`
- `-109 <= board[i][j] <= 109`

## English Statement

You are given a `m x n` 2D array `board` representing a chessboard, where `board[i][j]` represents the **value** of the cell `(i, j)`.

Rooks in the **same** row or column **attack** each other. You need to place *three* rooks on the chessboard such that the rooks **do not** **attack** each other.

Return the **maximum** sum of the cell **values** on which the rooks are placed.

**Example 1:**

**Input:** board = \[\[-3,1,1,1\],\[-3,1,-3,1\],\[-3,2,1,1\]\]

**Output:** 4

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/08/08/rooks2.png)

We can place the rooks in the cells `(0, 2)`, `(1, 3)`, and `(2, 1)` for a sum of `1 + 1 + 2 = 4`.

**Example 2:**

**Input:** board = \[\[1,2,3\],\[4,5,6\],\[7,8,9\]\]

**Output:** 15

**Explanation:**

We can place the rooks in the cells `(0, 0)`, `(1, 1)`, and `(2, 2)` for a sum of `1 + 5 + 9 = 15`.

**Example 3:**

**Input:** board = \[\[1,1,1\],\[1,1,1\],\[1,1,1\]\]

**Output:** 3

**Explanation:**

We can place the rooks in the cells `(0, 2)`, `(1, 1)`, and `(2, 0)` for a sum of `1 + 1 + 1 = 3`.

**Constraints:**

- `3 <= m == board.length <= 500`
- `3 <= n == board[i].length <= 500`
- `-109 <= board[i][j] <= 109`

## Hints

- Save the top 3 largest values in each row.
- Select any row, and select any of the three values stored in it.
- Get the top 4 values from all of the other 3 largest values of the other rows, which do not share the same column as the selected value.
- Brute force the selection of 2 positions from the top 4 now.

## Similar Questions

- [可以被一步捕获的棋子数](https://leetcode.cn/problems/available-captures-for-rook/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def maximumValueSum(self, board: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maximumValueSum(vector<vector<int>>& board) {
        
    }
};
```
