---
id: "3604"
slug: "minimum-time-to-reach-destination-in-directed-graph"
difficulty: "Medium"
category: "Algorithms"
tags: ["graph","shortest-path","heap-priority-queue"]
ac_rate: 48.91975308641975
likes: 10
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-time-to-reach-destination-in-directed-graph/"
leetcode_com_url: "https://leetcode.com/problems/minimum-time-to-reach-destination-in-directed-graph/"
---

# 3604. 有向图中到达终点的最少时间 / Minimum Time to Reach Destination in Directed Graph

## 中文题目

给你一个整数 `n` 和一个 **有向** 图，图中有 `n` 个节点，编号从 0 到 `n - 1`。图由一个二维数组 `edges` 表示，其中 `edges[i] = [ui, vi, starti, endi]` 表示从节点 `ui` 到 `vi` 的一条边，该边 **只能** 在满足 `starti <= t <= endi` 的整数时间 `t` 使用。

你在时间 0 从在节点 0 出发。

在一个时间单位内，你可以：

- 停留在当前节点不动，或者
- 如果当前时间 `t` 满足 `starti <= t <= endi`，则从当前节点沿着出边的方向移动。

返回到达节点 `n - 1` 所需的 **最小** 时间。如果不可能，返回 `-1`。

**示例 1：**

**输入：**n = 3, edges = \[\[0,1,0,1\],\[1,2,2,5\]\]

**输出：**3

**解释：**

![](https://assets.leetcode.com/uploads/2025/06/05/screenshot-2025-06-06-at-004535.png)

最佳路径为：

- 在时间 `t = 0`，走边 `(0 → 1)`，该边在 0 到 1 的时间段内可用。你在时间 `t = 1` 到达节点 1，然后等待直到 `t = 2`。
- 在时间 `t = 2`，走边 `(1 → 2)`，该边在 2 到 5 的时间段内可用。你在时间 3 到达节点 2。

因此，到达节点 2 的最小时间是 3。

**示例 2:**

**输入:** n = 4, edges = \[\[0,1,0,3\],\[1,3,7,8\],\[0,2,1,5\],\[2,3,4,7\]\]

**输出:** 5

**解释:**

![](https://assets.leetcode.com/uploads/2025/06/05/screenshot-2025-06-06-at-004757.png)

最佳路径为：

- 在节点 0 等待直到时间 `t = 1`，然后走边 `(0 → 2)`，该边在 1 到 5 的时间段内可用。你在 `t = 2` 到达节点 2。
- 在节点 2 等待直到时间 `t = 4`，然后走边 `(2 → 3)`，该边在 4 到 7 的时间段内可用。你在 `t = 5` 到达节点 3。

因此，到达节点 3 的最小时间是 5。

**示例 3:**

**输入:** n = 3, edges = \[\[1,0,1,3\],\[1,2,3,5\]\]

**输出:** -1

**解释:**

![](https://assets.leetcode.com/uploads/2025/06/05/screenshot-2025-06-06-at-004914.png)

- 由于节点 0 没有出边，因此无法到达节点 2。输出为 -1。

**提示:**

- `1 <= n <= 105`
- `0 <= edges.length <= 105`
- `edges[i] == [ui, vi, starti, endi]`
- `0 <= ui, vi <= n - 1`
- `ui != vi`
- `0 <= starti <= endi <= 109`

## English Statement

You are given an integer `n` and a **directed** graph with `n` nodes labeled from 0 to `n - 1`. This is represented by a 2D array `edges`, where `edges[i] = [ui, vi, starti, endi]` indicates an edge from node `ui` to `vi` that can **only** be used at any integer time `t` such that `starti <= t <= endi`.

You start at node 0 at time 0.

In one unit of time, you can either:

- Wait at your current node without moving, or
- Travel along an outgoing edge from your current node if the current time `t` satisfies `starti <= t <= endi`.

Return the **minimum** time required to reach node `n - 1`. If it is impossible, return `-1`.

**Example 1:**

**Input:** n = 3, edges = \[\[0,1,0,1\],\[1,2,2,5\]\]

**Output:** 3

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/06/05/screenshot-2025-06-06-at-004535.png)

The optimal path is:

- At time `t = 0`, take the edge `(0 → 1)` which is available from 0 to 1. You arrive at node 1 at time `t = 1`, then wait until `t = 2`.
- At time `t = 2`, take the edge `(1 → 2)` which is available from 2 to 5. You arrive at node 2 at time 3.

Hence, the minimum time to reach node 2 is 3.

**Example 2:**

**Input:** n = 4, edges = \[\[0,1,0,3\],\[1,3,7,8\],\[0,2,1,5\],\[2,3,4,7\]\]

**Output:** 5

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/06/05/screenshot-2025-06-06-at-004757.png)

The optimal path is:

- Wait at node 0 until time `t = 1`, then take the edge `(0 → 2)` which is available from 1 to 5. You arrive at node 2 at `t = 2`.
- Wait at node 2 until time `t = 4`, then take the edge `(2 → 3)` which is available from 4 to 7. You arrive at node 3 at `t = 5`.

Hence, the minimum time to reach node 3 is 5.

**Example 3:**

**Input:** n = 3, edges = \[\[1,0,1,3\],\[1,2,3,5\]\]

**Output:** -1

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/06/05/screenshot-2025-06-06-at-004914.png)

- Since there is no outgoing edge from node 0, it is impossible to reach node 2. Hence, the output is -1.

**Constraints:**

- `1 <= n <= 105`
- `0 <= edges.length <= 105`
- `edges[i] == [ui, vi, starti, endi]`
- `0 <= ui, vi <= n - 1`
- `ui != vi`
- `0 <= starti <= endi <= 109`

## Hints

- Use the `Dijkstra` algorithm over states (node, time).
- At node `u` with current time `t`, you can only use an edge `[u, v, start, end]` if `t <= end`.
- If `t < start`, wait until `start`, then traverse (arriving at `start + 1`).

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minTime(self, n: int, edges: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minTime(int n, vector<vector<int>>& edges) {
        
    }
};
```
