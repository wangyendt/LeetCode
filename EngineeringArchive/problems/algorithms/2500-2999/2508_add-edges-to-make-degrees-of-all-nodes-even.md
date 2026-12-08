---
id: "2508"
slug: "add-edges-to-make-degrees-of-all-nodes-even"
difficulty: "Hard"
category: "Algorithms"
tags: ["graph","hash-table"]
ac_rate: 33.322838612178074
likes: 29
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/add-edges-to-make-degrees-of-all-nodes-even/"
leetcode_com_url: "https://leetcode.com/problems/add-edges-to-make-degrees-of-all-nodes-even/"
---

# 2508. 添加边使所有节点度数都为偶数 / Add Edges to Make Degrees of All Nodes Even

## 中文题目

给你一个有 `n` 个节点的 **无向** 图，节点编号为 `1` 到 `n` 。再给你整数 `n` 和一个二维整数数组 `edges` ，其中 `edges[i] = [ai, bi]` 表示节点 `ai` 和 `bi` 之间有一条边。图不一定连通。

你可以给图中添加 **至多** 两条额外的边（也可以一条边都不添加），使得图中没有重边也没有自环。

如果添加额外的边后，可以使得图中所有点的度数都是偶数，返回 `true` ，否则返回 `false` 。

点的度数是连接一个点的边的数目。

**示例 1：**

![](https://assets.leetcode.com/uploads/2022/10/26/agraphdrawio.png)

```
输入：n = 5, edges = [[1,2],[2,3],[3,4],[4,2],[1,4],[2,5]]
输出：true
解释：上图展示了添加一条边的合法方案。
最终图中每个节点都连接偶数条边。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2022/10/26/aagraphdrawio.png)

```
输入：n = 4, edges = [[1,2],[3,4]]
输出：true
解释：上图展示了添加两条边的合法方案。
```

**示例 3：**

![](https://assets.leetcode.com/uploads/2022/10/26/aaagraphdrawio.png)

```
输入：n = 4, edges = [[1,2],[1,3],[1,4]]
输出：false
解释：无法添加至多 2 条边得到一个符合要求的图。
```

**提示：**

- `3 <= n <= 105`
- `2 <= edges.length <= 105`
- `edges[i].length == 2`
- `1 <= ai, bi <= n`
- `ai != bi`
- 图中不会有重边

## English Statement

There is an **undirected** graph consisting of `n` nodes numbered from `1` to `n`. You are given the integer `n` and a **2D** array `edges` where `edges[i] = [ai, bi]` indicates that there is an edge between nodes `ai` and `bi`. The graph can be disconnected.

You can add **at most** two additional edges (possibly none) to this graph so that there are no repeated edges and no self-loops.

Return `true` *if it is possible to make the degree of each node in the graph even, otherwise return* `false`*.*

The degree of a node is the number of edges connected to it.

**Example 1:**

![](https://assets.leetcode.com/uploads/2022/10/26/agraphdrawio.png)

```
Input: n = 5, edges = [[1,2],[2,3],[3,4],[4,2],[1,4],[2,5]]
Output: true
Explanation: The above diagram shows a valid way of adding an edge.
Every node in the resulting graph is connected to an even number of edges.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2022/10/26/aagraphdrawio.png)

```
Input: n = 4, edges = [[1,2],[3,4]]
Output: true
Explanation: The above diagram shows a valid way of adding two edges.
```

**Example 3:**

![](https://assets.leetcode.com/uploads/2022/10/26/aaagraphdrawio.png)

```
Input: n = 4, edges = [[1,2],[1,3],[1,4]]
Output: false
Explanation: It is not possible to obtain a valid graph with adding at most 2 edges.
```

**Constraints:**

- `3 <= n <= 105`
- `2 <= edges.length <= 105`
- `edges[i].length == 2`
- `1 <= ai, bi <= n`
- `ai != bi`
- There are no repeated edges.

## Hints

- Notice that each edge that we add changes the degree of exactly 2 nodes.
- The number of nodes with an odd degree in the original graph should be either 0, 2, or 4. Try to work on each of these cases.

## Similar Questions

- [一个图中连通三元组的最小度数](https://leetcode.cn/problems/minimum-degree-of-a-connected-trio-in-a-graph/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def isPossible(self, n: int, edges: list[list[int]]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool isPossible(int n, vector<vector<int>>& edges) {
        
    }
};
```
