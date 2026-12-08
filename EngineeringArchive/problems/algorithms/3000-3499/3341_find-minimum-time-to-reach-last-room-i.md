---
id: "3341"
slug: "find-minimum-time-to-reach-last-room-i"
difficulty: "Medium"
category: "Algorithms"
tags: ["graph","array","matrix","shortest-path","heap-priority-queue"]
ac_rate: 50.33343514559153
likes: 66
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-minimum-time-to-reach-last-room-i/"
leetcode_com_url: "https://leetcode.com/problems/find-minimum-time-to-reach-last-room-i/"
---

# 3341. 到达最后一个房间的最少时间 I / Find Minimum Time to Reach Last Room I

## 中文题目

有一个地窖，地窖中有 `n x m` 个房间，它们呈网格状排布。

给你一个大小为 `n x m` 的二维数组 `moveTime` ，其中 `moveTime[i][j]` 表示房间开启并可达所需的 **最小** 秒数。你在时刻 `t = 0` 时从房间 `(0, 0)` 出发，每次可以移动到 **相邻** 的一个房间。在 **相邻** 房间之间移动需要的时间为 1 秒。

请你返回到达房间 `(n - 1, m - 1)` 所需要的 **最少** 时间。

如果两个房间有一条公共边（可以是水平的也可以是竖直的），那么我们称这两个房间是 **相邻** 的。

**示例 1：**

**输入：**moveTime = \[\[0,4\],\[4,4\]\]

**输出：**6

**解释：**

需要花费的最少时间为 6 秒。

- 在时刻 `t == 4` ，从房间 `(0, 0)` 移动到房间 `(1, 0)` ，花费 1 秒。
- 在时刻 `t == 5` ，从房间 `(1, 0)` 移动到房间 `(1, 1)` ，花费 1 秒。

**示例 2：**

**输入：**moveTime = \[\[0,0,0\],\[0,0,0\]\]

**输出：**3

**解释：**

需要花费的最少时间为 3 秒。

- 在时刻 `t == 0` ，从房间 `(0, 0)` 移动到房间 `(1, 0)` ，花费 1 秒。
- 在时刻 `t == 1` ，从房间 `(1, 0)` 移动到房间 `(1, 1)` ，花费 1 秒。
- 在时刻 `t == 2` ，从房间 `(1, 1)` 移动到房间 `(1, 2)` ，花费 1 秒。

**示例 3：**

**输入：**moveTime = \[\[0,1\],\[1,2\]\]

**输出：**3

**提示：**

- `2 <= n == moveTime.length <= 50`
- `2 <= m == moveTime[i].length <= 50`
- `0 <= moveTime[i][j] <= 109`

## English Statement

There is a dungeon with `n x m` rooms arranged as a grid.

You are given a 2D array `moveTime` of size `n x m`, where `moveTime[i][j]` represents the **minimum** time in seconds **after** which the room opens and can be moved to. You start from the room `(0, 0)` at time `t = 0` and can move to an **adjacent** room. Moving between adjacent rooms takes *exactly* one second.

Return the **minimum** time to reach the room `(n - 1, m - 1)`.

Two rooms are **adjacent** if they share a common wall, either *horizontally* or *vertically*.

**Example 1:**

**Input:** moveTime = \[\[0,4\],\[4,4\]\]

**Output:** 6

**Explanation:**

The minimum time required is 6 seconds.

- At time `t == 4`, move from room `(0, 0)` to room `(1, 0)` in one second.
- At time `t == 5`, move from room `(1, 0)` to room `(1, 1)` in one second.

**Example 2:**

**Input:** moveTime = \[\[0,0,0\],\[0,0,0\]\]

**Output:** 3

**Explanation:**

The minimum time required is 3 seconds.

- At time `t == 0`, move from room `(0, 0)` to room `(1, 0)` in one second.
- At time `t == 1`, move from room `(1, 0)` to room `(1, 1)` in one second.
- At time `t == 2`, move from room `(1, 1)` to room `(1, 2)` in one second.

**Example 3:**

**Input:** moveTime = \[\[0,1\],\[1,2\]\]

**Output:** 3

**Constraints:**

- `2 <= n == moveTime.length <= 50`
- `2 <= m == moveTime[i].length <= 50`
- `0 <= moveTime[i][j] <= 109`

## Hints

- Use shortest path algorithms.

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
