---
id: "面试题 08.02"
slug: "robot-in-a-grid-lcci"
difficulty: "Medium"
category: "LCCI"
tags: ["array","dynamic-programming","backtracking","matrix"]
ac_rate: 35.671457371398844
likes: 134
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/robot-in-a-grid-lcci/"
leetcode_com_url: "https://leetcode.com/problems/robot-in-a-grid-lcci/"
---

# 面试题 08.02. 迷路的机器人 / Robot in a Grid LCCI

## 中文题目

设想有个机器人坐在一个网格的左上角，网格 r 行 c 列。机器人只能向下或向右移动，但不能走到一些被禁止的网格（有障碍物）。设计一种算法，寻找机器人从左上角移动到右下角的路径。

![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2018/10/22/robot_maze.png)

网格中的障碍物和空位置分别用 `1` 和 `0` 来表示。

返回一条可行的路径，路径由经过的网格的行号和列号组成。左上角为 0 行 0 列。如果没有可行的路径，返回空数组。

**示例 1：**

```
输入：[[0,0,0],[0,1,0],[0,0,0]]
输出：[[0,0],[0,1],[0,2],[1,2],[2,2]]
解释：
输入中标粗的位置即为输出表示的路径，即
0 行 0 列（左上角） -> 0 行 1 列 -> 0 行 2 列 -> 1 行 2 列 -> 2 行 2 列（右下角）
```

**说明：***r* 和 *c* 的值均不超过 100。

## English Statement

Imagine a robot sitting on the upper left corner of grid with r rows and c columns. The robot can only move in two directions, right and down, but certain cells are "off limits" such that the robot cannot step on them. Design an algorithm to find a path for the robot from the top left to the bottom right.

![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2018/10/22/robot_maze.png)

"off limits" and empty grid are represented by `1` and `0` respectively.

Return a valid path, consisting of row number and column number of grids in the path.

**Example 1:**

```
Input:
[
  [0,0,0],
  [0,1,0],
  [0,0,0]
]
Output: [[0,0],[0,1],[0,2],[1,2],[2,2]]
```

**Note:**

- `r, c <= 100`

## Hints

- 为了让机器人到最后一个格子，必须找出到倒数第二个格子的路径。为了到倒数第二个格子，必须找出到倒数第三个格子的路径。
- 首先明确是否有路径，以便稍微简化这个问题。然后，修改你的算法跟踪路径。
- 再考虑一下你算法的效率。你能优化它吗？

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def pathWithObstacles(self, obstacleGrid: List[List[int]]) -> List[List[int]]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<int>> pathWithObstacles(vector<vector<int>>& obstacleGrid) {
        
    }
};
```
