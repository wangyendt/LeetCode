---
id: "面试题 08.12"
slug: "eight-queens-lcci"
difficulty: "Hard"
category: "LCCI"
tags: ["array","backtracking"]
ac_rate: 76.45200949635408
likes: 201
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/eight-queens-lcci/"
leetcode_com_url: "https://leetcode.com/problems/eight-queens-lcci/"
---

# 面试题 08.12. 八皇后 / Eight Queens LCCI

## 中文题目

设计一种算法，打印 N 皇后在 N × N 棋盘上的各种摆法，其中每个皇后都不同行、不同列，也不在对角线上。这里的“对角线”指的是所有的对角线，不只是平分整个棋盘的那两条对角线。

**注意：**本题相对原题做了扩展

**示例：**

```
 输入：4
 输出：[[".Q..","...Q","Q...","..Q."],["..Q.","Q...","...Q",".Q.."]]
 解释：4 皇后问题存在如下两个不同的解法。
[
 [".Q..",  // 解法 1
  "...Q",
  "Q...",
  "..Q."],

 ["..Q.",  // 解法 2
  "Q...",
  "...Q",
  ".Q.."]
]
```

## English Statement

Write an algorithm to print all ways of arranging n queens on an n x n chess board so that none of them share the same row, column, or diagonal. In this case, "diagonal" means all diagonals, not just the two that bisect the board.

**Notes:** This problem is a generalization of the original one in the book.

**Example:**

```
 Input: 4
 Output: [[".Q..","...Q","Q...","..Q."],["..Q.","Q...","...Q",".Q.."]]
 Explanation: 4 queens has following two solutions
[
 [".Q..",  // solution 1
  "...Q",
  "Q...",
  "..Q."],

 ["..Q.",  // solution 2
  "Q...",
  "...Q",
  ".Q.."]
]
```

## Hints

- 我们知道每一行都有一个皇后。你能试试所有的可能性吗？
- 每行都必须有个皇后。从最后一行开始。有8个不同的列你可以放皇后。你能挨个试试吗？
- 把它拆分成更小的子问题。第8行的皇后必定在第1、2、3、4、5、6、7或8列。当一个皇后在第8行第3列，你能输出所有可能的八皇后位置吗？然后你需要做的就是检查将一个皇后放在第7行的所有情况。

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<string>> solveNQueens(int n) {
        
    }
};
```
