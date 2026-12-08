---
id: "3620"
slug: "network-recovery-pathways"
difficulty: "Hard"
category: "Algorithms"
tags: ["graph","topological-sort","array","binary-search","dynamic-programming","shortest-path","heap-priority-queue"]
ac_rate: 51.19070420736768
likes: 24
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/network-recovery-pathways/"
leetcode_com_url: "https://leetcode.com/problems/network-recovery-pathways/"
---

# 3620. 恢复网络路径 / Network Recovery Pathways

## 中文题目

给你一个包含 `n` 个节点（编号从 0 到 `n - 1`）的有向无环图。图由长度为 `m` 的二维数组 `edges` 表示，其中 `edges[i] = [ui, vi, costi]` 表示从节点 `ui` 到节点 `vi` 的单向通信，恢复成本为 `costi`。

一些节点可能处于离线状态。给定一个布尔数组 `online`，其中 `online[i] = true` 表示节点 `i` 在线。节点 0 和 `n - 1` 始终在线。

从 0 到 `n - 1` 的路径如果满足以下条件，那么它是 **有效** 的：

- 路径上的所有中间节点都在线。
- 路径上所有边的总恢复成本不超过 `k`。

对于每条有效路径，其 **分数** 定义为该路径上的最小边成本。

返回所有有效路径中的 **最大** 路径分数（即最大 **最小** 边成本）。如果没有有效路径，则返回 -1。

**示例 1:**

**输入:** edges = \[\[0,1,5\],\[1,3,10\],\[0,2,3\],\[2,3,4\]\], online = \[true,true,true,true\], k = 10

**输出:** 3

**解释:**

![](https://assets.leetcode.com/uploads/2025/06/06/graph-10.png)

- 图中有两条从节点 0 到节点 3 的可能路线：

  1. 路径 `0 → 1 → 3`

     - 总成本 = `5 + 10 = 15`，超过了 k (`15 > 10`)，因此此路径无效。
  2. 路径 `0 → 2 → 3`

     - 总成本 = `3 + 4 = 7 <= k`，因此此路径有效。
     - 此路径上的最小边成本为 `min(3, 4) = 3`。
- 没有其他有效路径。因此，所有有效路径分数中的最大值为 3。

**示例 2:**

**输入:** edges = \[\[0,1,7\],\[1,4,5\],\[0,2,6\],\[2,3,6\],\[3,4,2\],\[2,4,6\]\], online = \[true,true,true,false,true\], k = 12

**输出:** 6

**解释:**

![](https://assets.leetcode.com/uploads/2025/06/06/graph-11.png)

- 节点 3 离线，因此任何通过 3 的路径都是无效的。
- 考虑从 0 到 4 的其余路线：

  1. 路径 `0 → 1 → 4`

     - 总成本 = `7 + 5 = 12 <= k`，因此此路径有效。
     - 此路径上的最小边成本为 `min(7, 5) = 5`。
  2. 路径 `0 → 2 → 3 → 4`

     - 节点 3 离线，因此无论成本多少，此路径无效。
  3. 路径 `0 → 2 → 4`

     - 总成本 = `6 + 6 = 12 <= k`，因此此路径有效。
     - 此路径上的最小边成本为 `min(6, 6) = 6`。
- 在两条有效路径中，它们的分数分别为 5 和 6。因此，答案是 6。

**提示:**

- `n == online.length`
- `2 <= n <= 5 * 104`
- `0 <= m == edges.length <= min(105, n * (n - 1) / 2)`
- `edges[i] = [ui, vi, costi]`
- `0 <= ui, vi < n`
- `ui != vi`
- `0 <= costi <= 109`
- `0 <= k <= 5 * 1013`
- `online[i]` 是 `true` 或 `false`，且 `online[0]` 和 `online[n - 1]` 均为 `true`。
- 给定的图是一个有向无环图。

## English Statement

You are given a directed acyclic graph of `n` nodes numbered from 0 to `n − 1`. This is represented by a 2D array `edges` of length `m`, where `edges[i] = [ui, vi, costi]` indicates a one‑way communication from node `ui` to node `vi` with a recovery cost of `costi`.

Some nodes may be offline. You are given a boolean array `online` where `online[i] = true` means node `i` is online. Nodes 0 and `n − 1` are always online.

A path from 0 to `n − 1` is **valid** if:

- All intermediate nodes on the path are online.
- The total recovery cost of all edges on the path does not exceed `k`.

For each valid path, define its **score** as the minimum edge‑cost along that path.

Return the **maximum** path score (i.e., the largest **minimum**-edge cost) among all valid paths. If no valid path exists, return -1.

**Example 1:**

**Input:** edges = \[\[0,1,5\],\[1,3,10\],\[0,2,3\],\[2,3,4\]\], online = \[true,true,true,true\], k = 10

**Output:** 3

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/06/06/graph-10.png)

- The graph has two possible routes from node 0 to node 3:

  1. Path `0 → 1 → 3`

     - Total cost = `5 + 10 = 15`, which exceeds k (`15 > 10`), so this path is invalid.
  2. Path `0 → 2 → 3`

     - Total cost = `3 + 4 = 7 <= k`, so this path is valid.
     - The minimum edge‐cost along this path is `min(3, 4) = 3`.
- There are no other valid paths. Hence, the maximum among all valid path‐scores is 3.

**Example 2:**

**Input:** edges = \[\[0,1,7\],\[1,4,5\],\[0,2,6\],\[2,3,6\],\[3,4,2\],\[2,4,6\]\], online = \[true,true,true,false,true\], k = 12

**Output:** 6

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/06/06/graph-11.png)

- Node 3 is offline, so any path passing through 3 is invalid.
- Consider the remaining routes from 0 to 4:

  1. Path `0 → 1 → 4`

     - Total cost = `7 + 5 = 12 <= k`, so this path is valid.
     - The minimum edge‐cost along this path is `min(7, 5) = 5`.
  2. Path `0 → 2 → 3 → 4`

     - Node 3 is offline, so this path is invalid regardless of cost.
  3. Path `0 → 2 → 4`

     - Total cost = `6 + 6 = 12 <= k`, so this path is valid.
     - The minimum edge‐cost along this path is `min(6, 6) = 6`.
- Among the two valid paths, their scores are 5 and 6. Therefore, the answer is 6.

**Constraints:**

- `n == online.length`
- `2 <= n <= 5 * 104`
- ` 0 <= m == edges.length <=  ``min(105, n * (n - 1) / 2)`
- `edges[i] = [ui, vi, costi]`
- `0 <= ui, vi < n`
- `ui != vi`
- `0 <= costi <= 109`
- `0 <= k <= 5 * 1013`
- `online[i]` is either `true` or `false`, and both `online[0]` and `online[n − 1]` are `true`.
- The given graph is a directed acyclic graph.

## Hints

- Use binary search on `ans`.
- Check if a particular `ans` is possible by including only the edges with weights ≥ `mid` (the current binary‐search pivot).
- Implement the check function using either `Dijkstra` or DP (via topological sorting, since the graph is a DAG).

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def findMaxPathScore(self, edges: List[List[int]], online: List[bool], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int findMaxPathScore(vector<vector<int>>& edges, vector<bool>& online, long long k) {
        
    }
};
```
