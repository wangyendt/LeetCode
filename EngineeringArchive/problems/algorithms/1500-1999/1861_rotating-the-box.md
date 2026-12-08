---
id: "1861"
slug: "rotating-the-box"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","two-pointers","matrix"]
ac_rate: 74.5698062502709
likes: 63
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/rotating-the-box/"
leetcode_com_url: "https://leetcode.com/problems/rotating-the-box/"
---

# 1861. 旋转盒子 / Rotating the Box

## 中文题目

给你一个 `m x n` 的字符矩阵 `boxGrid` ，它表示一个箱子的侧视图。箱子的每一个格子可能为：

- `'#'` 表示石头
- `'*'` 表示固定的障碍物
- `'.'` 表示空位置

这个箱子被 **顺时针旋转 90 度** ，由于重力原因，部分石头的位置会发生改变。每个石头会垂直掉落，直到它遇到障碍物，另一个石头或者箱子的底部。重力 **不会** 影响障碍物的位置，同时箱子旋转不会产生**惯性** ，也就是说石头的水平位置不会发生改变。

题目保证初始时 `boxGrid` 中的石头要么在一个障碍物上，要么在另一个石头上，要么在箱子的底部。

请你返回一个 `n x m` 的矩阵，表示按照上述旋转后，箱子内的结果。

**示例 1：**

![](https://assets.leetcode.com/uploads/2021/04/08/rotatingtheboxleetcodewithstones.png)

```
输入：box = [["#",".","#"]]
输出：[["."],
      ["#"],
      ["#"]]
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2021/04/08/rotatingtheboxleetcode2withstones.png)

```
输入：box = [["#",".","*","."],
            ["#","#","*","."]]
输出：[["#","."],
      ["#","#"],
      ["*","*"],
      [".","."]]
```

**示例 3：**

![](https://assets.leetcode.com/uploads/2021/04/08/rotatingtheboxleetcode3withstone.png)

```
输入：box = [["#","#","*",".","*","."],
            ["#","#","#","*",".","."],
            ["#","#","#",".","#","."]]
输出：[[".","#","#"],
      [".","#","#"],
      ["#","#","*"],
      ["#","*","."],
      ["#",".","*"],
      ["#",".","."]]
```

**提示：**

- `m == boxGrid.length`
- `n == boxGrid[i].length`
- `1 <= m, n <= 500`
- `boxGrid[i][j]` 只可能是 `'#'` ，`'*'` 或者 `'.'` 。

## English Statement

You are given an `m x n` matrix of characters `boxGrid` representing a side-view of a box. Each cell of the box is one of the following:

- A stone `'#'`
- A stationary obstacle `'*'`
- Empty `'.'`

The box is rotated **90 degrees clockwise**, causing some of the stones to fall due to gravity. Each stone falls down until it lands on an obstacle, another stone, or the bottom of the box. Gravity **does not** affect the obstacles' positions, and the inertia from the box's rotation **does not** affect the stones' horizontal positions.

It is **guaranteed** that each stone in `boxGrid` rests on an obstacle, another stone, or the bottom of the box.

Return *an* `n x m` *matrix representing the box after the rotation described above*.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/04/08/rotatingtheboxleetcodewithstones.png)

```
Input: boxGrid = [["#",".","#"]]
Output: [["."],
         ["#"],
         ["#"]]
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2021/04/08/rotatingtheboxleetcode2withstones.png)

```
Input: boxGrid = [["#",".","*","."],
              ["#","#","*","."]]
Output: [["#","."],
         ["#","#"],
         ["*","*"],
         [".","."]]
```

**Example 3:**

![](https://assets.leetcode.com/uploads/2021/04/08/rotatingtheboxleetcode3withstone.png)

```
Input: boxGrid = [["#","#","*",".","*","."],
              ["#","#","#","*",".","."],
              ["#","#","#",".","#","."]]
Output: [[".","#","#"],
         [".","#","#"],
         ["#","#","*"],
         ["#","*","."],
         ["#",".","*"],
         ["#",".","."]]
```

**Constraints:**

- `m == boxGrid.length`
- `n == boxGrid[i].length`
- `1 <= m, n <= 500`
- `boxGrid[i][j]` is either `'#'`, `'*'`, or `'.'`.

## Hints

- Rotate the box using the relation rotatedBox\[i\]\[j\] = box\[m - 1 - j\]\[i\].
- Start iterating from the bottom of the box and for each empty cell check if there is any stone above it with no obstacles between them.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def rotateTheBox(self, boxGrid: List[List[str]]) -> List[List[str]]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<char>> rotateTheBox(vector<vector<char>>& boxGrid) {
        
    }
};
```
