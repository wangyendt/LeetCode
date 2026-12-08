---
id: "3887"
slug: "incremental-even-weighted-cycle-queries"
difficulty: "Hard"
category: "Algorithms"
tags: []
ac_rate: 58.169291338582674
likes: 5
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/incremental-even-weighted-cycle-queries/"
leetcode_com_url: "https://leetcode.com/problems/incremental-even-weighted-cycle-queries/"
---

# 3887. 增量偶权环查询 / Incremental Even-Weighted Cycle Queries

## 中文题目

给你一个正整数 `n`。

有一个由 `n` 个节点组成的 **无向图**，节点的编号从 0 到 `n - 1`。最初，这个图没有任何边。

你还得到一个二维整数数组 `edges`，其中 `edges[i] = [ui, vi, wi]` 表示一条连接节点 `ui` 和 `vi` 的边，边的权重为 `wi`。权重 `wi` 要么是 0，要么是 1。

按照给定顺序处理 `edges` 中的每一条边。对于每条边，如果将其添加到图中后，图中的 **每个环** 的边权和依然是 **偶数**，那么将这条边添加到图中。

返回一个整数，表示最终成功添加到图中的边的数量。

**示例 1：**

**输入：** n = 3, edges = \[\[0,1,1\],\[1,2,1\],\[0,2,1\]\]

**输出：** 2

**解释：**

![](https://assets.leetcode.com/uploads/2026/03/21/hmadizgovu.png)

- `[0, 1, 1]`：添加节点 0 和节点 1 之间的边，权重为 1。
- `[1, 2, 1]`：添加节点 1 和节点 2 之间的边，权重为 1。
- `[0, 2, 1]`：节点 0 和节点 2 之间的边（图中的虚线）不被添加，因为环 `0 - 1 - 2 - 0` 的边权和为 `1 + 1 + 1 = 3`（奇数）。

**示例 2：**

**输入：** n = 3, edges = \[\[0,1,1\],\[1,2,1\],\[0,2,0\]\]

**输出：** 3

**解释：**

![](https://assets.leetcode.com/uploads/2026/03/21/rbdgrefwok.png)

- `[0, 1, 1]`：添加节点 0 和节点 1 之间的边，权重为 1。
- `[1, 2, 1]`：添加节点 1 和节点 2 之间的边，权重为 1。
- `[0, 2, 0]`：添加节点 0 和节点 2 之间的边，权重为 0。
- 注意，环 `0 - 1 - 2 - 0` 的边权和为 `1 + 1 + 0 = 2`（偶数）。

**提示：**

- `3 <= n <= 5 * 104`
- `1 <= edges.length <= 5 * 104`
- `edges[i] = [ui, vi, wi]`
- `0 <= ui < vi < n`
- 所有边都是唯一的。
- `wi = 0` 或 `wi = 1`

## English Statement

You are given a positive integer `n`.

There is an **undirected** graph with `n` nodes labeled from 0 to `n - 1`. Initially, the graph has no edges.

You are also given a 2D integer array `edges`, where `edges[i] = [ui, vi, wi]` represents an edge between nodes `ui` and `vi` with weight `wi`. The weight `wi` is either 0 or 1.

Process the edges in `edges` in the given order. For each edge, add it to the graph only if, after adding it, the sum of the weights of the edges in **every** cycle in the resulting graph is **even**.

Return an integer denoting the number of edges that are successfully added to the graph.

**Example 1:**

**Input:** n = 3, edges = \[\[0,1,1\],\[1,2,1\],\[0,2,1\]\]

**Output:** 2

**Explanation:**

![](https://assets.leetcode.com/uploads/2026/03/21/hmadizgovu.png)

- `[0, 1, 1]`: We add the edge between vertex 0 and vertex 1 with weight 1.
- `[1, 2, 1]`: We add the edge between vertex 1 and vertex 2 with weight 1.
- `[0, 2, 1]`: The edge between vertex 0 and vertex 2 (the dashed edge in the diagram) is not added because the cycle `0 - 1 - 2 - 0` has total edge weight `1 + 1 + 1 = 3`, which is an odd number.

**Example 2:**

**Input:** n = 3, edges = \[\[0,1,1\],\[1,2,1\],\[0,2,0\]\]

**Output:** 3

**Explanation:**

![](https://assets.leetcode.com/uploads/2026/03/21/rbdgrefwok.png)

- `[0, 1, 1]`: We add the edge between vertex 0 and vertex 1 with weight 1.
- `[1, 2, 1]`: We add the edge between vertex 1 and vertex 2 with weight 1.
- `[0, 2, 0]`: We add the edge between vertex 0 and vertex 2 with weight 0.
- Note that the cycle `0 - 1 - 2 - 0` has total edge weight `1 + 1 + 0 = 2`, which is an even number.

**Constraints:**

- `3 <= n <= 5 * 104`
- `1 <= edges.length <= 5 * 104`
- `edges[i] = [ui, vi, wi]`
- `0 <= ui < vi < n`
- All edges are distinct.
- `wi = 0 or wi = 1`

## Hints

- Model as parity constraints: assign bits to nodes, 0-edge requires same bit, 1-edge different.
- Use DSU to track connected components and relative parities; reject if contradiction on add.
- Adding edge merges or checks existing path parity matches new edge weight.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def numberOfEdgesAdded(self, n: int, edges: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numberOfEdgesAdded(int n, vector<vector<int>>& edges) {
        
    }
};
```
