---
id: "3977"
slug: "minimum-time-to-reach-target-with-limited-power"
difficulty: "Hard"
category: "Algorithms"
tags: ["graph","array","dynamic-programming","shortest-path","heap-priority-queue"]
ac_rate: 53.656462585034014
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-time-to-reach-target-with-limited-power/"
leetcode_com_url: "https://leetcode.com/problems/minimum-time-to-reach-target-with-limited-power/"
---

# 3977. 有限电量到达目标节点的最少时间 / Minimum Time to Reach Target With Limited Power

## 中文题目

给你一个有 `n` 个节点的 **有向** 加权图，节点编号从 0 到 `n - 1`。

该图由一个二维整数数组 `edges` 表示，其中 `edges[i] = [ui, vi, ti]` 表示一条从节点 `ui` 到节点 `vi` 的有向边，通过该边需要花费 `ti` 秒。

同时给你一个整数 `power` 表示初始可用电量，以及一个长度为 `n` 的整数数组 `cost`，其中 `cost[u]` 表示从节点 `u` 通过 **任意** 一条 **出** 边转发信号所需的电量。

给你两个整数 `source` 和 `target`。

信号在时间 0 从 `source` 出发，拥有 `power` 单位的电量，并遵循以下规则：

- 只有当剩余电量 **至少** 为 `cost[u]` 时，信号才能遍历从节点 `u` 出发的有向边。
- 信号到达一个节点时不消耗任何电量，除非它稍后通过另一条边离开该节点。
- 当信号从节点 `u` 转发时，剩余电量将 **减少** `cost[u]` 个单位。
- 遍历一条边 `edges[i] = [ui, vi, ti]` 会使总时间 **增加** `ti` 秒。

返回一个大小为 2 的整数数组 `answer`，其中：

- `answer[0]` 是信号到达节点 `target` 所需的 **最小** 时间。
- `answer[1]` 是所有实现 `answer[0]` 的路径中 **最大** 的剩余电量。

如果信号无法到达 `target`，则返回 `[-1, -1]`。

**示例 1：**

![](https://assets.leetcode.com/uploads/2026/02/09/g1.png)

**输入：** n = 5, edges = \[\[0,1,1\],\[1,4,1\],\[0,2,1\],\[2,3,1\],\[3,4,1\]\], power = 4, cost = \[2,3,1,1,1\], source = 0, target = 4

**输出：** \[3,0\]

**解释：**

- 信号从节点 0 出发，拥有 4 个单位的电量。
- 路径 `0 -> 1 -> 4` 无效，因为离开节点 0 后，信号剩余 2 个单位的电量，这小于 `cost[1] = 3`。
- 有效路径 `0 -> 2 -> 3 -> 4` 总共花费时间为 3。
- 沿着这条路径消耗的总电量为 `cost[0] + cost[2] + cost[3] = 4`，剩余电量为 0。
- 因此，答案为 `[3, 0]`。

**示例 2：**

![](https://assets.leetcode.com/uploads/2026/02/09/g22.png)

**输入：** n = 3, edges = \[\[0,1,2\],\[1,2,2\],\[2,0,2\]\], power = 3, cost = \[1,1,1\], source = 1, target = 1

**输出：** \[0,3\]

**解释：**

- 由于 `source` 和 `target` 是同一个节点，不需要通过任何节点。
- 因此，花费的最小总时间为 0，并且不消耗电量。
- 因此，答案为 `[0, 3]`。

**示例 3：**

![](https://assets.leetcode.com/uploads/2026/02/09/g23.png)

**输入：** n = 4, edges = \[\[0,1,3\],\[2,3,4\]\], power = 3, cost = \[1,1,1,1\], source = 0, target = 3

**输出：** \[-1,-1\]

**解释：**

没有从 `source` 到 `target` 的有效路径，因此返回 `[-1, -1]`。

**提示：**

- `1 <= n <= 1000`
- `0 <= edges.length <= 1000​​​​​​​`
- `edges[i] = [ui, vi, ti]`
- `0 <= ui, vi​​​​​​​ <= n - 1`
- `1 <= ti <= 109`
- `1 <= power <= 1000`
- `cost.length == n`
- `1 <= cost[i] <= 2000`
- `0 <= source, target <= n - 1​​​​​​​`​​​​​​​

## English Statement

You are given a **directed** weighted graph with `n` nodes labeled from 0 to `n - 1`.

The graph is represented by a 2D integer array `edges`, where `edges[i] = [ui, vi, ti]` indicates a directed edge from node `ui` to node `vi` that takes `ti` seconds to traverse.

You are also given an integer `power` representing the initial available power, and an integer array `cost` of length `n`, where `cost[u]` represents the power required to forward the signal from node `u` through **any** one of its outgoing edges.

You are given two integers `source` and `target`.

The signal starts at `source` at time 0 with `power` units of power and follows these rules:

- The signal may traverse a directed edge from node `u` only if the remaining power is **at least** `cost[u]`.
- No power is consumed when the signal arrives at a node, unless it later leaves that node by traversing another edge.
- When the signal is forwarded from node `u`, the remaining power is **decreased** by `cost[u]` units.
- Traversing an edge `edges[i] = [ui, vi, ti]` **increases** the total time by `ti` seconds.

Return an integer array `answer` of size 2, where:

- `answer[0]` is the **minimum** time required for the signal to reach node `target`.
- `answer[1]` is the **maximum** remaining power among all paths that achieve `answer[0]`.

If the signal cannot reach `target`, return `[-1, -1]`.

**Example 1:**

![](https://assets.leetcode.com/uploads/2026/02/09/g1.png)

**Input:** n = 5, edges = \[\[0,1,1\],\[1,4,1\],\[0,2,1\],\[2,3,1\],\[3,4,1\]\], power = 4, cost = \[2,3,1,1,1\], source = 0, target = 4

**Output:** \[3,0\]

**Explanation:**

- The signal starts at node 0 with 4 units of power.
- The path `0 -> 1 -> 4` is not valid, because after leaving node 0, the signal has 2 units of power remaining, which is less than `cost[1] = 3`.
- The valid path `0 -> 2 -> 3 -> 4` takes a total time of 3.
- The total power consumed along this path is `cost[0] + cost[2] + cost[3] = 4`, leaving 0 remaining power.
- Hence, the answer is `[3, 0]`.

**Example 2:**

![](https://assets.leetcode.com/uploads/2026/02/09/g22.png)

**Input:** n = 3, edges = \[\[0,1,2\],\[1,2,2\],\[2,0,2\]\], power = 3, cost = \[1,1,1\], source = 1, target = 1

**Output:** \[0,3\]

**Explanation:**

- Since the `source` and `target` are the same node, no traversal is required.
- Hence, the minimum total time taken is 0, and no power is consumed.
- Therefore, the answer is `[0, 3]`.

**Example 3:**

![](https://assets.leetcode.com/uploads/2026/02/09/g23.png)​​​​​​​

**Input:** n = 4, edges = \[\[0,1,3\],\[2,3,4\]\], power = 3, cost = \[1,1,1,1\], source = 0, target = 3

**Output:** \[-1,-1\]

**Explanation:**

There is no valid path from `source` to `target`, therefore return `[-1, -1]`.

**Constraints:**

- `1 <= n <= 1000`
- `0 <= edges.length <= 1000`
- `edges[i] = [ui, vi, ti]`
- `0 <= ui, vi <= n - 1`
- `1 <= ti <= 109`
- `1 <= power <= 1000`
- `cost.length == n`
- `1 <= cost[i] <= 2000`
- `0 <= source, target <= n - 1`

## Hints

- Treat the remaining power as part of the state.
- Use Dijkstra's algorithm on states `(node, remainingPower)`.
- From state `(u, p)`, you may traverse outgoing edges only if `p >= cost[u]`, and the next state has remaining power `p - cost[u]`.
- After computing shortest times, among all states at `target` with minimum time, choose the one with the maximum remaining power.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minTimeMaxPower(self, n: int, edges: List[List[int]], power: int, cost: List[int], source: int, target: int) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<long long> minTimeMaxPower(int n, vector<vector<int>>& edges, int power, vector<int>& cost, int source, int target) {
        
    }
};
```
