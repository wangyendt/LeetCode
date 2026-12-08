---
id: "3613"
slug: "minimize-maximum-component-cost"
difficulty: "Medium"
category: "Algorithms"
tags: ["union-find","graph","binary-search","sorting"]
ac_rate: 48.74365317016014
likes: 15
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimize-maximum-component-cost/"
leetcode_com_url: "https://leetcode.com/problems/minimize-maximum-component-cost/"
---

# 3613. 最小化连通分量的最大成本 / Minimize Maximum Component Cost

## 中文题目

给你一个无向连通图，包含 `n` 个节点，节点编号从 0 到 `n - 1`，以及一个二维整数数组 `edges`，其中 `edges[i] = [ui, vi, wi]` 表示一条连接节点 `ui` 和节点 `vi` 的无向边，边权为 `wi`，另有一个整数 `k`。

你可以从图中移除任意数量的边，使得最终的图中 **最多** 只包含 `k` 个连通分量。

连通分量的 **成本** 定义为该分量中边权的 **最大值** 。如果一个连通分量没有边，则其代价为 0。

请返回在移除这些边之后，在所有连通分量之中的 **最大成本** 的 **最小可能值** 。

**示例 1：**

**输入：** n = 5, edges = \[\[0,1,4\],\[1,2,3\],\[1,3,2\],\[3,4,6\]\], k = 2

**输出：** 4

**解释：**

![](https://assets.leetcode.com/uploads/2025/04/19/minimizemaximumm.jpg)

- 移除节点 3 和节点 4 之间的边（权值为 6）。
- 最终的连通分量成本分别为 0 和 4，因此最大代价为 4。

**示例 2：**

**输入：** n = 4, edges = \[\[0,1,5\],\[1,2,5\],\[2,3,5\]\], k = 1

**输出：** 5

**解释：**

![](https://assets.leetcode.com/uploads/2025/04/19/minmax2.jpg)

- 无法移除任何边，因为只允许一个连通分量（`k = 1`），图必须保持完全连通。
- 该连通分量的成本等于其最大边权，即 5。

**提示：**

- `1 <= n <= 5 * 104`
- `0 <= edges.length <= 105`
- `edges[i].length == 3`
- `0 <= ui, vi < n`
- `1 <= wi <= 106`
- `1 <= k <= n`
- 输入图是连通图。

## English Statement

You are given an undirected connected graph with `n` nodes labeled from 0 to `n - 1` and a 2D integer array `edges` where `edges[i] = [ui, vi, wi]` denotes an undirected edge between node `ui` and node `vi` with weight `wi`, and an integer `k`.

You are allowed to remove any number of edges from the graph such that the resulting graph has **at most** `k` connected components.

The **cost** of a component is defined as the **maximum** edge weight in that component. If a component has no edges, its cost is 0.

Return the **minimum** possible value of the **maximum** cost among all components **after such removals**.

**Example 1:**

**Input:** n = 5, edges = \[\[0,1,4\],\[1,2,3\],\[1,3,2\],\[3,4,6\]\], k = 2

**Output:** 4

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/04/19/minimizemaximumm.jpg)

- Remove the edge between nodes 3 and 4 (weight 6).
- The resulting components have costs of 0 and 4, so the overall maximum cost is 4.

**Example 2:**

**Input:** n = 4, edges = \[\[0,1,5\],\[1,2,5\],\[2,3,5\]\], k = 1

**Output:** 5

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/04/19/minmax2.jpg)

- No edge can be removed, since allowing only one component (`k = 1`) requires the graph to stay fully connected.
- That single component’s cost equals its largest edge weight, which is 5.

**Constraints:**

- `1 <= n <= 5 * 104`
- `0 <= edges.length <= 105`
- `edges[i].length == 3`
- `0 <= ui, vi < n`
- `1 <= wi <= 106`
- `1 <= k <= n`
- The input graph is connected.

## Hints

- Sort the `edges` and do binary search on the candidate maximum weight
- Use `DFS` or `DSU` to count the number of connected components when keeping only edges with weight <= mid

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minCost(self, n: int, edges: List[List[int]], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minCost(int n, vector<vector<int>>& edges, int k) {
        
    }
};
```
