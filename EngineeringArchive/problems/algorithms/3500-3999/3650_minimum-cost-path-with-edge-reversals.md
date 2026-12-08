---
id: "3650"
slug: "minimum-cost-path-with-edge-reversals"
difficulty: "Medium"
category: "Algorithms"
tags: ["graph","shortest-path","heap-priority-queue"]
ac_rate: 58.55489843147339
likes: 29
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-cost-path-with-edge-reversals/"
leetcode_com_url: "https://leetcode.com/problems/minimum-cost-path-with-edge-reversals/"
---

# 3650. 边反转的最小路径总成本 / Minimum Cost Path with Edge Reversals

## 中文题目

给你一个包含 `n` 个节点的有向带权图，节点编号从 `0` 到 `n - 1`。同时给你一个数组 `edges`，其中 `edges[i] = [ui, vi, wi]` 表示一条从节点 `ui` 到节点 `vi` 的有向边，其成本为 `wi`。

每个节点 `ui` 都有一个 **最多可使用一次** 的开关：当你到达 `ui` 且尚未使用其开关时，你可以对其一条入边 `vi` → `ui` 激活开关，将该边反转为 `ui` → `vi` 并 **立即** 穿过它。

反转仅对那一次移动有效，使用反转边的成本为 `2 * wi`。

返回从节点 `0` 到达节点 `n - 1` 的 **最小** 总成本。如果无法到达，则返回 -1。

**示例 1:**

**输入:** n = 4, edges = \[\[0,1,3\],\[3,1,1\],\[2,3,4\],\[0,2,2\]\]

**输出:** 5

**解释:**

**![](https://assets.leetcode.com/uploads/2025/05/07/e1drawio.png)**

- 使用路径 `0 → 1` (成本 3)。
- 在节点 1，将原始边 `3 → 1` 反转为 `1 → 3` 并穿过它，成本为 `2 * 1 = 2`。
- 总成本为 `3 + 2 = 5`。

**示例 2:**

**输入:** n = 4, edges = \[\[0,2,1\],\[2,1,1\],\[1,3,1\],\[2,3,3\]\]

**输出:** 3

**解释:**

- 不需要反转。走路径 `0 → 2` (成本 1)，然后 `2 → 1` (成本 1)，再然后 `1 → 3` (成本 1)。
- 总成本为 `1 + 1 + 1 = 3`。

**提示:**

- `2 <= n <= 5 * 104`
- `1 <= edges.length <= 105`
- `edges[i] = [ui, vi, wi]`
- `0 <= ui, vi <= n - 1`
- `1 <= wi <= 1000`

## English Statement

You are given a directed, weighted graph with `n` nodes labeled from 0 to `n - 1`, and an array `edges` where `edges[i] = [ui, vi, wi]` represents a directed edge from node `ui` to node `vi` with cost `wi`.

Each node `ui` has a switch that can be used **at most once**: when you arrive at `ui` and have not yet used its switch, you may activate it on one of its incoming edges `vi → ui` reverse that edge to `ui → vi` and **immediately** traverse it.

The reversal is only valid for that single move, and using a reversed edge costs `2 * wi`.

Return the **minimum** total cost to travel from node 0 to node `n - 1`. If it is not possible, return -1.

**Example 1:**

**Input:** n = 4, edges = \[\[0,1,3\],\[3,1,1\],\[2,3,4\],\[0,2,2\]\]

**Output:** 5

**Explanation:**

**![](https://assets.leetcode.com/uploads/2025/05/07/e1drawio.png)**

- Use the path `0 → 1` (cost 3).
- At node 1 reverse the original edge `3 → 1` into `1 → 3` and traverse it at cost `2 * 1 = 2`.
- Total cost is `3 + 2 = 5`.

**Example 2:**

**Input:** n = 4, edges = \[\[0,2,1\],\[2,1,1\],\[1,3,1\],\[2,3,3\]\]

**Output:** 3

**Explanation:**

- No reversal is needed. Take the path `0 → 2` (cost 1), then `2 → 1` (cost 1), then `1 → 3` (cost 1).
- Total cost is `1 + 1 + 1 = 3`.

**Constraints:**

- `2 <= n <= 5 * 104`
- `1 <= edges.length <= 105`
- `edges[i] = [ui, vi, wi]`
- `0 <= ui, vi <= n - 1`
- `1 <= wi <= 1000`

## Hints

- Do we only need to reverse at most one edge for each node? If so, can we add reversed edges for each node and use the one that helps in the shortest path?
- Add reverse edges: `{u, v, w}` -> `{v, u, 2 * w}`, and use Dijkstra.

## Similar Questions

- [规定时间内到达终点的最小花费](https://leetcode.cn/problems/minimum-cost-to-reach-destination-in-time/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def minCost(self, n: int, edges: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minCost(int n, vector<vector<int>>& edges) {
        
    }
};
```
