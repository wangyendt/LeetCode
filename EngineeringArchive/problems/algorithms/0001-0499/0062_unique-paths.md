---
id: "62"
slug: "unique-paths"
difficulty: "Medium"
category: "Algorithms"
tags: ["math","dynamic-programming","combinatorics"]
ac_rate: 70.58175281409088
likes: 2405
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/unique-paths/"
leetcode_com_url: "https://leetcode.com/problems/unique-paths/"
---

# 62. 不同路径 / Unique Paths

## 中文题目

一个机器人位于一个 `m x n` 网格的左上角 （起始点在下图中标记为 “Start” ）。

机器人每次只能向下或者向右移动一步。机器人试图达到网格的右下角（在下图中标记为 “Finish” ）。

问总共有多少条不同的路径？

**示例 1：**

![](https://pic.leetcode.cn/1697422740-adxmsI-image.png)

```
输入：m = 3, n = 7
输出：28
```

**示例 2：**

```
输入：m = 3, n = 2
输出：3
解释：
从左上角开始，总共有 3 条路径可以到达右下角。
1. 向右 -> 向下 -> 向下
2. 向下 -> 向下 -> 向右
3. 向下 -> 向右 -> 向下
```

**示例 3：**

```
输入：m = 7, n = 3
输出：28
```

**示例 4：**

```
输入：m = 3, n = 3
输出：6
```

**提示：**

- `1 <= m, n <= 100`
- 题目数据保证答案小于等于 `2 * 109`

## English Statement

There is a robot on an `m x n` grid. The robot is initially located at the **top-left corner** (i.e., `grid[0][0]`). The robot tries to move to the **bottom-right corner** (i.e., `grid[m - 1][n - 1]`). The robot can only move either down or right at any point in time.

Given the two integers `m` and `n`, return *the number of possible unique paths that the robot can take to reach the bottom-right corner*.

The test cases are generated so that the answer will be less than or equal to `2 * 109`.

**Example 1:**

![](https://assets.leetcode.com/uploads/2018/10/22/robot_maze.png)

```
Input: m = 3, n = 7
Output: 28
```

**Example 2:**

```
Input: m = 3, n = 2
Output: 3
Explanation: From the top-left corner, there are a total of 3 ways to reach the bottom-right corner:
1. Right -> Down -> Down
2. Down -> Down -> Right
3. Down -> Right -> Down
```

**Constraints:**

- `1 <= m, n <= 100`

## Hints

_No hints available._

## Similar Questions

- [不同路径 II](https://leetcode.cn/problems/unique-paths-ii/) (Medium)
- [最小路径和](https://leetcode.cn/problems/minimum-path-sum/) (Medium)
- [地下城游戏](https://leetcode.cn/problems/dungeon-game/) (Hard)
- [网格中的最小路径代价](https://leetcode.cn/problems/minimum-path-cost-in-a-grid/) (Medium)
- [网格图中机器人回家的最小代价](https://leetcode.cn/problems/minimum-cost-homecoming-of-a-robot-in-a-grid/) (Medium)
- [恰好移动 k 步到达某一位置的方法数目](https://leetcode.cn/problems/number-of-ways-to-reach-a-position-after-exactly-k-steps/) (Medium)
- [矩阵中和能被 K 整除的路径](https://leetcode.cn/problems/paths-in-matrix-whose-sum-is-divisible-by-k/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int uniquePaths(int m, int n) {
        
    }
};
```
