---
id: "4085"
slug: "find-root-of-a-colored-tree"
difficulty: "Medium"
category: "Algorithms"
tags: []
ac_rate: 49.90680335507922
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-root-of-a-colored-tree/"
leetcode_com_url: "https://leetcode.com/problems/find-root-of-a-colored-tree/"
---

# 4085. 找到颜色树的根 / Find Root of a Colored Tree

## 中文题目

给你一棵含有 `n` 个节点的无向 **树**，节点编号从 `0` 到 `n - 1`，用一个长度为 `n - 1` 的二维整数数组 `edges` 表示，其中 `edges[i] = [ui, vi]` 表示节点 `ui` 和 `vi` 之间存在一条无向边。

同时给你一个长度为 `n` 的字符串 `colors`，其中 `colors[i]` 是 `'R'`、`'B'` 或 `'W'` 之一，表示节点 `i` 的颜色。

一个被选作 **根节点** 的节点，在以它为起点将树定向（即从根向外定向）之后，必须同时满足以下两个 **条件**：

1. **二叉树性质：**每个节点最多有两个子节点。
2. **分层颜色模式：**处于相同深度的所有节点都具有相同的颜色。从深度 0 开始，这些颜色遵循以下三种循环序列之一：

   - `R → B → W → R → B → W → ...`
   - `B → W → R → B → W → R → ...`
   - `W → R → B → W → R → B → ...`

返回满足这两个条件的任意根节点的 **下标**，如果不存在这样的根节点，则返回 -1。

**树** 是一个无环的连通无向图。

节点的 **深度** 是从根节点到该节点的路径上的边数。根节点的深度为 0。一个节点的 **子节点** 是指与其相邻且深度大 1 的节点。

节点的 **度** 是指与该节点相连的边数。

**示例 1：**

**输入：** edges = \[\[3,1\],\[3,2\],\[1,4\],\[2,0\]\], colors = "BRRWB"

**输出：** 3

**解释：**

![](https://assets.leetcode.com/uploads/2025/06/15/treee.jpg)

以节点 3 为根节点时，每个节点最多有两个子节点，且每条边都向循环中的下一个颜色推进（`W → R → B`），因此返回 3。

**示例 2：**

**输入：** edges = \[\[0,1\],\[1,2\],\[2,3\]\], colors = "RBRB"

**输出：** -1

**解释：**

![](https://assets.leetcode.com/uploads/2025/06/15/treee2.jpg)

没有一个根节点能在每条边上都满足所需的颜色递进，因此返回 -1。

**提示：**

- `2 <= n <= 105`
- `edges.length == n - 1`
- `edges[i] = [ui, vi]`
- `0 <= ui, vi < n`
- `colors.length == n`
- `colors[i]` 是 `'R'`、`'B'` 或 `'W'` 之一。
- 输入图是一棵树，且每个节点的度最多为三。

## English Statement

You are given an undirected **tree** of `n` nodes labeled from `0` to `n - 1`, represented by a 2D integer array `edges` of length `n - 1`, where `edges[i] = [ui, vi]` indicates that there is an undirected edge between nodes `ui` and `vi`.

You are also given a string `colors` of length `n`, where `colors[i]` is one of `'R'`, `'B'`, or `'W'`, and denotes the color of node `i`.

A node chosen as **root** must satisfy both of the following **conditions** once the tree is oriented away from it:

1. **Binary-tree property:** Every node has at most two children.
2. **Layered color pattern:** All nodes at the same depth have the same color. Starting at depth 0, these colors follow one of the three repeating sequences:

   - `R → B → W → R → B → W → ...`
   - `B → W → R → B → W → R → ...`
   - `W → R → B → W → R → B → ...`

Return the **index** of any root that satisfies both conditions, or -1 if no such root exists.

A **tree** is a connected undirected graph with no cycles.

The **depth** of a node is the number of edges on the path from the root to that node. The root has depth 0. A **child** of a node is an adjacent node whose depth is one greater.

The **degree** of a node is the number of edges incident to it.

**Example 1:**

**Input:** edges = \[\[3,1\],\[3,2\],\[1,4\],\[2,0\]\], colors = "BRRWB"

**Output:** 3

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/06/15/treee.jpg)

Rooting at node 3 gives each node at most two children and every edge advances to the next color in the cycle (`W → R → B`), so return 3.

**Example 2:**

**Input:** edges = \[\[0,1\],\[1,2\],\[2,3\]\], colors = "RBRB"

**Output:** -1

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/06/15/treee2.jpg)

No root satisfies the required color step on every edge, so return -1.

**Constraints:**

- `2 <= n <= 105`
- `edges.length == n - 1`
- `edges[i] = [ui, vi]`
- `0 <= ui, vi < n`
- `colors.length == n`
- `colors[i]` is one of `'R'`, `'B'`, `'W'`.
- The input graph is a tree and every node has degree at most three.

## Hints

- **1a (Forced Edge Orientations)**: Every parent-to-child edge must advance one step in the cycle `R → B → W → R`. Equal-colored endpoints make a solution impossible; otherwise, each edge has exactly one permitted direction.
- **1b (Forced Edge Orientations)**: A valid root must have indegree zero, and every other node must have indegree one. On a tree, these conditions ensure that all edges point away from the root.
- **1c (Forced Edge Orientations)**: The root must also have degree at most two. Every other node already has at most two children because its degree is at most three.
- **2a (Rerooting)**: Reject equal-colored edges. Root the tree arbitrarily and count edges whose child color is not the successor of the parent color.
- **2b (Rerooting)**: Moving the root across one edge reverses only that edge's parent-child direction. The number of incorrect edges increases by one if its old direction was correct, and decreases by one otherwise.
- **2c (Rerooting)**: Compute this count for every root in linear time. Return a node with no incorrect edges and degree at most two.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def findColoredRoot(self, edges: list[list[int]], colors: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int findColoredRoot(vector<vector<int>>& edges, string colors) {
        
    }
};
```
