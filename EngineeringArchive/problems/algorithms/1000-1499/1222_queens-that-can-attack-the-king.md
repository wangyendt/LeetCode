---
id: "1222"
slug: "queens-that-can-attack-the-king"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","matrix","simulation"]
ac_rate: 74.07157478012462
likes: 130
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/queens-that-can-attack-the-king/"
leetcode_com_url: "https://leetcode.com/problems/queens-that-can-attack-the-king/"
---

# 1222. 可以攻击国王的皇后 / Queens That Can Attack the King

## 中文题目

在一个 **下标从 0 开始** 的 `8 x 8` 棋盘上，可能有多个黑皇后和一个白国王。

给你一个二维整数数组 `queens`，其中 `queens[i] = [xQueeni, yQueeni]` 表示第 `i` 个黑皇后在棋盘上的位置。还给你一个长度为 `2` 的整数数组 `king`，其中 `king = [xKing, yKing]` 表示白国王的位置。

返回 *能够直接攻击国王的黑皇后的坐标*。你可以以 **任何顺序** 返回答案。

**示例 1：**

![](https://pic.leetcode.cn/1703052515-HqjAJq-chess1.jpg)

```
输入：queens = [[0,1],[1,0],[4,0],[0,4],[3,3],[2,4]], king = [0,0]
输出：[[0,1],[1,0],[3,3]]
解释：上面的图示显示了三个可以直接攻击国王的皇后和三个不能攻击国王的皇后（用红色虚线标记）。
```

**示例 2：**

**![](https://pic.leetcode.cn/1703052660-bPPflt-chess2.jpg)**

```
输入：queens = [[0,0],[1,1],[2,2],[3,4],[3,5],[4,4],[4,5]], king = [3,3]
输出：[[2,2],[3,4],[4,4]]
解释：上面的图示显示了三个能够直接攻击国王的黑皇后和三个不能攻击国王的黑皇后（用红色虚线标记）。
```

**提示：**

- `1 <= queens.length < 64`
- `queens[i].length == king.length == 2`
- `0 <= xQueeni, yQueeni, xKing, yKing < 8`
- 所有给定的位置都是 **唯一** 的。

## English Statement

On a **0-indexed** `8 x 8` chessboard, there can be multiple black queens and one white king.

You are given a 2D integer array `queens` where `queens[i] = [xQueeni, yQueeni]` represents the position of the `ith` black queen on the chessboard. You are also given an integer array `king` of length `2` where `king = [xKing, yKing]` represents the position of the white king.

Return *the coordinates of the black queens that can directly attack the king*. You may return the answer in **any order**.

**Example 1:**

![](https://assets.leetcode.com/uploads/2022/12/21/chess1.jpg)

```
Input: queens = [[0,1],[1,0],[4,0],[0,4],[3,3],[2,4]], king = [0,0]
Output: [[0,1],[1,0],[3,3]]
Explanation: The diagram above shows the three queens that can directly attack the king and the three queens that cannot attack the king (i.e., marked with red dashes).
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2022/12/21/chess2.jpg)

```
Input: queens = [[0,0],[1,1],[2,2],[3,4],[3,5],[4,4],[4,5]], king = [3,3]
Output: [[2,2],[3,4],[4,4]]
Explanation: The diagram above shows the three queens that can directly attack the king and the three queens that cannot attack the king (i.e., marked with red dashes).
```

**Constraints:**

- `1 <= queens.length < 64`
- `queens[i].length == king.length == 2`
- `0 <= xQueeni, yQueeni, xKing, yKing < 8`
- All the given positions are **unique**.

## Hints

- Check 8 directions around the King.
- Find the nearest queen in each direction.

## Similar Questions

- [捕获黑皇后需要的最少移动次数](https://leetcode.cn/problems/minimum-moves-to-capture-the-queen/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def queensAttacktheKing(self, queens: List[List[int]], king: List[int]) -> List[List[int]]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<int>> queensAttacktheKing(vector<vector<int>>& queens, vector<int>& king) {
        
    }
};
```
