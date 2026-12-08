---
id: "3342"
slug: "find-minimum-time-to-reach-last-room-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["graph","array","matrix","shortest-path","heap-priority-queue"]
ac_rate: 59.60541715432202
likes: 53
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-minimum-time-to-reach-last-room-ii/"
leetcode_com_url: "https://leetcode.com/problems/find-minimum-time-to-reach-last-room-ii/"
---

# 3342. 到达最后一个房间的最少时间 II / Find Minimum Time to Reach Last Room II

## 中文题目

有一个地窖，地窖中有 `n x m` 个房间，它们呈网格状排布。

给你一个大小为 `n x m` 的二维数组 `moveTime` ，其中 `moveTime[i][j]` 表示在这个时刻 **以后** 你才可以 **开始** 往这个房间 **移动** 。你在时刻 `t = 0` 时从房间 `(0, 0)` 出发，每次可以移动到 **相邻** 的一个房间。在 **相邻** 房间之间移动需要的时间为：第一次花费 1 秒，第二次花费 2 秒，第三次花费 1 秒，第四次花费 2 秒……如此 **往复** 。

请你返回到达房间 `(n - 1, m - 1)` 所需要的 **最少** 时间。

如果两个房间有一条公共边（可以是水平的也可以是竖直的），那么我们称这两个房间是 **相邻** 的。

**示例 1：**

**输入：**moveTime = \[\[0,4\],\[4,4\]\]

**输出：**7

**解释：**

需要花费的最少时间为 7 秒。

- 在时刻 `t == 4` ，从房间 `(0, 0)` 移动到房间 `(1, 0)` ，花费 1 秒。
- 在时刻 `t == 5` ，从房间 `(1, 0)` 移动到房间 `(1, 1)` ，花费 2 秒。

**示例 2：**

**输入：**moveTime = \[\[0,0,0,0\],\[0,0,0,0\]\]

**输出：**6

**解释：**

需要花费的最少时间为 6 秒。

- 在时刻 `t == 0` ，从房间 `(0, 0)` 移动到房间 `(1, 0)` ，花费 1 秒。
- 在时刻 `t == 1` ，从房间 `(1, 0)` 移动到房间 `(1, 1)` ，花费 2 秒。
- 在时刻 `t == 3` ，从房间 `(1, 1)` 移动到房间 `(1, 2)` ，花费 1 秒。
- 在时刻 `t == 4` ，从房间 `(1, 2)` 移动到房间 `(1, 3)` ，花费 2 秒。

**示例 3：**

**输入：**moveTime = \[\[0,1\],\[1,2\]\]

**输出：**4

**提示：**

- `2 <= n == moveTime.length <= 750`
- `2 <= m == moveTime[i].length <= 750`
- `0 <= moveTime[i][j] <= 109`

## English Statement

There is a dungeon with `n x m` rooms arranged as a grid.

You are given a 2D array `moveTime` of size `n x m`, where `moveTime[i][j]` represents the **minimum** time in seconds when you can **start moving** to that room. You start from the room `(0, 0)` at time `t = 0` and can move to an **adjacent** room. Moving between **adjacent** rooms takes one second for one move and two seconds for the next, **alternating** between the two.

Return the **minimum** time to reach the room `(n - 1, m - 1)`.

Two rooms are **adjacent** if they share a common wall, either *horizontally* or *vertically*.

**Example 1:**

**Input:** moveTime = \[\[0,4\],\[4,4\]\]

**Output:** 7

**Explanation:**

The minimum time required is 7 seconds.

- At time `t == 4`, move from room `(0, 0)` to room `(1, 0)` in one second.
- At time `t == 5`, move from room `(1, 0)` to room `(1, 1)` in two seconds.

**Example 2:**

**Input:** moveTime = \[\[0,0,0,0\],\[0,0,0,0\]\]

**Output:** 6

**Explanation:**

The minimum time required is 6 seconds.

- At time `t == 0`, move from room `(0, 0)` to room `(1, 0)` in one second.
- At time `t == 1`, move from room `(1, 0)` to room `(1, 1)` in two seconds.
- At time `t == 3`, move from room `(1, 1)` to room `(1, 2)` in one second.
- At time `t == 4`, move from room `(1, 2)` to room `(1, 3)` in two seconds.

**Example 3:**

**Input:** moveTime = \[\[0,1\],\[1,2\]\]

**Output:** 4

**Constraints:**

- `2 <= n == moveTime.length <= 750`
- `2 <= m == moveTime[i].length <= 750`
- `0 <= moveTime[i][j] <= 109`

## Hints

- Use shortest path algorithms with a state for the last move being odd or even indexed.

## Similar Questions

- [规定时间内到达终点的最小花费](https://leetcode.cn/problems/minimum-cost-to-reach-destination-in-time/) (Hard)
- [在网格图中访问一个格子的最少时间](https://leetcode.cn/problems/minimum-time-to-visit-a-cell-in-a-grid/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def minTimeToReach(self, moveTime: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minTimeToReach(vector<vector<int>>& moveTime) {
        
    }
};
```
