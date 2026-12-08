---
id: "3558"
slug: "number-of-ways-to-assign-edge-weights-i"
difficulty: "Medium"
category: "Algorithms"
tags: ["tree","depth-first-search","math"]
ac_rate: 58.68187579214195
likes: 31
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/number-of-ways-to-assign-edge-weights-i/"
leetcode_com_url: "https://leetcode.com/problems/number-of-ways-to-assign-edge-weights-i/"
---

# 3558. 给边赋权值的方案数 I / Number of Ways to Assign Edge Weights I

## 中文题目

给你一棵 `n` 个节点的无向树，节点从 1 到 `n` 编号，树以节点 1 为根。树由一个长度为 `n - 1` 的二维整数数组 `edges` 表示，其中 `edges[i] = [ui, vi]` 表示在节点 `ui` 和 `vi` 之间有一条边。

一开始，所有边的权重为 0。你可以将每条边的权重设为 **1** 或 **2**。

两个节点 `u` 和 `v` 之间路径的 **代价** 是连接它们路径上所有边的权重之和。

选择任意一个 **深度最大** 的节点 `x`。返回从节点 1 到 `x` 的路径中，边权重之和为 **奇数** 的赋值方式数量。

由于答案可能很大，返回它对 `109 + 7` 取模的结果。

**注意：** 忽略从节点 1 到节点 `x` 的路径外的所有边。

**示例 1：**

![](https://pic.leetcode.cn/1748074049-lsGWuV-screenshot-2025-03-24-at-060006.png)

**输入：** edges = \[\[1,2\]\]

**输出：** 1

**解释：**

- 从节点 1 到节点 2 的路径有一条边（`1 → 2`）。
- 将该边赋权为 1 会使代价为奇数，赋权为 2 则为偶数。因此，合法的赋值方式有 1 种。

**示例 2：**

![](https://pic.leetcode.cn/1748074095-sRyffx-screenshot-2025-03-24-at-055820.png)

**输入：** edges = \[\[1,2\],\[1,3\],\[3,4\],\[3,5\]\]

**输出：** 2

**解释：**

- 最大深度为 2，节点 4 和节点 5 都在该深度，可以选择任意一个。
- 例如，从节点 1 到节点 4 的路径包括两条边（`1 → 3` 和 `3 → 4`）。
- 将两条边赋权为 (1,2) 或 (2,1) 会使代价为奇数，因此合法赋值方式有 2 种。

**提示：**

- `2 <= n <= 105`
- `edges.length == n - 1`
- `edges[i] == [ui, vi]`
- `1 <= ui, vi <= n`
- `edges` 表示一棵合法的树。

## English Statement

There is an undirected tree with `n` nodes labeled from 1 to `n`, rooted at node 1. The tree is represented by a 2D integer array `edges` of length `n - 1`, where `edges[i] = [ui, vi]` indicates that there is an edge between nodes `ui` and `vi`.

Initially, all edges have a weight of 0. You must assign each edge a weight of either **1** or **2**.

The **cost** of a path between any two nodes `u` and `v` is the total weight of all edges in the path connecting them.

Select any one node `x` at the **maximum** depth. Return the number of ways to assign edge weights in the path from node 1 to `x` such that its total cost is **odd**.

Since the answer may be large, return it **modulo** `109 + 7`.

**Note:** Ignore all edges **not** in the path from node 1 to `x`.

**Example 1:**

![](https://assets.leetcode.com/uploads/2025/03/23/screenshot-2025-03-24-at-060006.png)

**Input:** edges = \[\[1,2\]\]

**Output:** 1

**Explanation:**

- The path from Node 1 to Node 2 consists of one edge (`1 → 2`).
- Assigning weight 1 makes the cost odd, while 2 makes it even. Thus, the number of valid assignments is 1.

**Example 2:**

![](https://assets.leetcode.com/uploads/2025/03/23/screenshot-2025-03-24-at-055820.png)

**Input:** edges = \[\[1,2\],\[1,3\],\[3,4\],\[3,5\]\]

**Output:** 2

**Explanation:**

- The maximum depth is 2, with nodes 4 and 5 at the same depth. Either node can be selected for processing.
- For example, the path from Node 1 to Node 4 consists of two edges (`1 → 3` and `3 → 4`).
- Assigning weights (1,2) or (2,1) results in an odd cost. Thus, the number of valid assignments is 2.

**Constraints:**

- `2 <= n <= 105`
- `edges.length == n - 1`
- `edges[i] == [ui, vi]`
- `1 <= ui, vi <= n`
- `edges` represents a valid tree.

## Hints

- Depth‑First Search (DFS) to compute the depth of each node from the root.
- Find the maximum depth, `max_depth`.
- The number of `2`s doesn’t affect parity; we only need an odd number of `1`s along the path.
- The number of ways to choose an odd count of 1s among `max_depth` edges is `2^(max_depth-1)`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def assignEdgeWeights(self, edges: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int assignEdgeWeights(vector<vector<int>>& edges) {
        
    }
};
```
