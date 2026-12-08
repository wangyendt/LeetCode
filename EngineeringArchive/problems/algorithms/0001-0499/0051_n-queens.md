---
id: "51"
slug: "n-queens"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","backtracking","algorithm-x"]
ac_rate: 75.15119721362632
likes: 2540
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/n-queens/"
leetcode_com_url: "https://leetcode.com/problems/n-queens/"
---

# 51. N 皇后 / N-Queens

## 中文题目

按照国际象棋的规则，皇后可以攻击与之处在同一行或同一列或同一斜线上的棋子。

**n 皇后问题** 研究的是如何将 `n` 个皇后放置在 `n×n` 的棋盘上，并且使皇后彼此之间不能相互攻击。

给你一个整数 `n` ，返回所有不同的 **n 皇后问题** 的解决方案。

每一种解法包含一个不同的 **n 皇后问题** 的棋子放置方案，该方案中 `'Q'` 和 `'.'` 分别代表了皇后和空位。

**示例 1：**

![](https://assets.leetcode.com/uploads/2020/11/13/queens.jpg)

```
输入：n = 4
输出：[[".Q..","...Q","Q...","..Q."],["..Q.","Q...","...Q",".Q.."]]
解释：如上图所示，4 皇后问题存在两个不同的解法。
```

**示例 2：**

```
输入：n = 1
输出：[["Q"]]
```

**提示：**

- `1 <= n <= 9`

## English Statement

The **n-queens** puzzle is the problem of placing `n` queens on an `n x n` chessboard such that no two queens attack each other.

Given an integer `n`, return *all distinct solutions to the **n-queens puzzle***. You may return the answer in **any order**.

Each solution contains a distinct board configuration of the n-queens' placement, where `'Q'` and `'.'` both indicate a queen and an empty space, respectively.

**Example 1:**

![](https://assets.leetcode.com/uploads/2020/11/13/queens.jpg)

```
Input: n = 4
Output: [[".Q..","...Q","Q...","..Q."],["..Q.","Q...","...Q",".Q.."]]
Explanation: There exist two distinct solutions to the 4-queens puzzle as shown above
```

**Example 2:**

```
Input: n = 1
Output: [["Q"]]
```

**Constraints:**

- `1 <= n <= 9`

## Hints

_No hints available._

## Similar Questions

- [N 皇后 II](https://leetcode.cn/problems/n-queens-ii/) (Hard)
- [网格照明](https://leetcode.cn/problems/grid-illumination/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def solveNQueens(self, n: int) -> list[list[str]]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<string>> solveNQueens(int n) {
        
    }
};
```
