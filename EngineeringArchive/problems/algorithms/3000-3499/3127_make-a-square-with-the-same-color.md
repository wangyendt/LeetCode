---
id: "3127"
slug: "make-a-square-with-the-same-color"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","enumeration","matrix"]
ac_rate: 66.76452515873558
likes: 22
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/make-a-square-with-the-same-color/"
leetcode_com_url: "https://leetcode.com/problems/make-a-square-with-the-same-color/"
---

# 3127. 构造相同颜色的正方形 / Make a Square with the Same Color

## 中文题目

给你一个二维 `3 x 3` 的矩阵 `grid` ，每个格子都是一个字符，要么是 `'B'` ，要么是 `'W'` 。字符 `'W'` 表示白色，字符 `'B'` 表示黑色。

你的任务是改变 **至多一个** 格子的颜色，使得矩阵中存在一个 `2 x 2` 颜色完全相同的正方形。

如果可以得到一个相同颜色的 `2 x 2` 正方形，那么返回 `true` ，否则返回 `false` 。

**示例 1：**

**输入：**grid = \[\["B","W","B"\],\["B","W","W"\],\["B","W","B"\]\]

**输出：**true

**解释：**

修改 `grid[0][2]` 的颜色，可以满足要求。

**示例 2：**

**输入：**grid = \[\["B","W","B"\],\["W","B","W"\],\["B","W","B"\]\]

**输出：**false

**解释：**

只改变一个格子颜色无法满足要求。

**示例 3：**

**输入：**grid = \[\["B","W","B"\],\["B","W","W"\],\["B","W","W"\]\]

**输出：**true

**解释：**

`grid` 已经包含一个 `2 x 2` 颜色相同的正方形了。

**提示：**

- `grid.length == 3`
- `grid[i].length == 3`
- `grid[i][j]` 要么是 `'W'` ，要么是 `'B'` 。

## English Statement

You are given a 2D matrix `grid` of size `3 x 3` consisting only of characters `'B'` and `'W'`. Character `'W'` represents the white color, and character `'B'` represents the black color.

Your task is to change the color of **at most one** cell so that the matrix has a `2 x 2` square where all cells are of the same color.

Return `true` if it is possible to create a `2 x 2` square of the same color, otherwise, return `false`.

**Example 1:**

**Input:** grid = \[\["B","W","B"\],\["B","W","W"\],\["B","W","B"\]\]

**Output:** true

**Explanation:**

It can be done by changing the color of the `grid[0][2]`.

**Example 2:**

**Input:** grid = \[\["B","W","B"\],\["W","B","W"\],\["B","W","B"\]\]

**Output:** false

**Explanation:**

It cannot be done by changing at most one cell.

**Example 3:**

**Input:** grid = \[\["B","W","B"\],\["B","W","W"\],\["B","W","W"\]\]

**Output:** true

**Explanation:**

The `grid` already contains a `2 x 2` square of the same color.

**Constraints:**

- `grid.length == 3`
- `grid[i].length == 3`
- `grid[i][j]` is either `'W'` or `'B'`.

## Hints

- It is impossible to create `2 x 2` square with the same color by changing the color of at most one cell when the number of `‘W'` or `'B’` in all squares is 2.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def canMakeSquare(self, grid: List[List[str]]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool canMakeSquare(vector<vector<char>>& grid) {
        
    }
};
```
