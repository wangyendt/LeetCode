---
id: "3661"
slug: "maximum-walls-destroyed-by-robots"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","binary-search","dynamic-programming","sorting"]
ac_rate: 60.23721399730821
likes: 24
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-walls-destroyed-by-robots/"
leetcode_com_url: "https://leetcode.com/problems/maximum-walls-destroyed-by-robots/"
---

# 3661. 可以被机器人摧毁的最大墙壁数目 / Maximum Walls Destroyed by Robots

## 中文题目

一条无限长的直线上分布着一些机器人和墙壁。给你整数数组 `robots` ，`distance` 和 `walls`：

- `robots[i]` 是第 `i` 个机器人的位置。
- `distance[i]` 是第 `i` 个机器人的子弹可以行进的 **最大** 距离。
- `walls[j]` 是第 `j` 堵墙的位置。

每个机器人有 **一颗** 子弹，可以向左或向右发射，最远距离为 `distance[i]` 米。

子弹会摧毁其射程内路径上的每一堵墙。机器人是固定的障碍物：如果子弹在到达墙壁前击中另一个机器人，它会 **立即** 在该机器人处停止，无法继续前进。

返回机器人可以摧毁墙壁的 **最大** 数量。

注意：

- 墙壁和机器人可能在同一位置；该位置的墙壁可以被该位置的机器人摧毁。
- 机器人不会被子弹摧毁。

**示例 1:**

**输入:** robots = \[4\], distance = \[3\], walls = \[1,10\]

**输出:** 1

**解释:**

- `robots[0] = 4` 向 **左** 发射，`distance[0] = 3`，覆盖范围 `[1, 4]`，摧毁了 `walls[0] = 1`。
- 因此，答案是 1。

**示例 2:**

**输入:** robots = \[10,2\], distance = \[5,1\], walls = \[5,2,7\]

**输出:** 3

**解释:**

- `robots[0] = 10` 向 **左** 发射，`distance[0] = 5`，覆盖范围 `[5, 10]`，摧毁了 `walls[0] = 5` 和 `walls[2] = 7`。
- `robots[1] = 2` 向 **左** 发射，`distance[1] = 1`，覆盖范围 `[1, 2]`，摧毁了 `walls[1] = 2`。
- 因此，答案是 3。

**示例 3:**

**输入:** robots = \[1,2\], distance = \[100,1\], walls = \[10\]

**输出:** 0

**解释:**

在这个例子中，只有 `robots[0]` 能够到达墙壁，但它向 **右** 的射击被 `robots[1]` 挡住了，因此答案是 0。

**提示:**

- `1 <= robots.length == distance.length <= 105`
- `1 <= walls.length <= 105`
- `1 <= robots[i], walls[j] <= 109`
- `1 <= distance[i] <= 105`
- `robots` 中的所有值都是 **互不相同** 的
- `walls` 中的所有值都是 **互不相同** 的

## English Statement

There is an endless straight line populated with some robots and walls. You are given integer arrays `robots`, `distance`, and `walls`:

- `robots[i]` is the position of the `ith` robot.
- `distance[i]` is the **maximum** distance the `ith` robot's bullet can travel.
- `walls[j]` is the position of the `jth` wall.

Every robot has **one** bullet that can either fire to the left or the right **at most** `distance[i]` meters.

A bullet destroys every wall in its path that lies within its range. Robots are fixed obstacles: if a bullet hits another robot before reaching a wall, it **immediately stops** at that robot and cannot continue.

Return the **maximum** number of **unique** walls that can be destroyed by the robots.

Notes:

- A wall and a robot may share the same position; the wall can be destroyed by the robot at that position.
- Robots are not destroyed by bullets.

**Example 1:**

**Input:** robots = \[4\], distance = \[3\], walls = \[1,10\]

**Output:** 1

**Explanation:**

- `robots[0] = 4` fires **left** with `distance[0] = 3`, covering `[1, 4]` and destroys `walls[0] = 1`.
- Thus, the answer is 1.

**Example 2:**

**Input:** robots = \[10,2\], distance = \[5,1\], walls = \[5,2,7\]

**Output:** 3

**Explanation:**

- `robots[0] = 10` fires **left** with `distance[0] = 5`, covering `[5, 10]` and destroys `walls[0] = 5` and `walls[2] = 7`.
- `robots[1] = 2` fires **left** with `distance[1] = 1`, covering `[1, 2]` and destroys `walls[1] = 2`.
- Thus, the answer is 3.

**Example 3:**

**Input:** robots = \[1,2\], distance = \[100,1\], walls = \[10\]

**Output:** 0

**Explanation:**

In this example, only `robots[0]` can reach the wall, but its shot to the **right** is blocked by `robots[1]`; thus the answer is 0.

**Constraints:**

- `1 <= robots.length == distance.length <= 105`
- `1 <= walls.length <= 105`
- `1 <= robots[i], walls[j] <= 109`
- `1 <= distance[i] <= 105`
- All values in `robots` are **unique**
- All values in `walls` are **unique**

## Hints

- Sort both the robots and walls arrays. This will help in efficiently processing positions and performing range queries.
- Each robot can shoot either left or right. However, if a robot fires and another robot is in its path, the bullet stops. You need to use the positions of neighboring robots to limit the shooting range.
- Use binary search (lower\_bound and upper\_bound) to count how many walls fall within a certain range.
- You can use dynamic programming to keep track of the maximum number of walls destroyed so far, depending on the direction the previous robot shot.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxWalls(self, robots: List[int], distance: List[int], walls: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxWalls(vector<int>& robots, vector<int>& distance, vector<int>& walls) {
        
    }
};
```
