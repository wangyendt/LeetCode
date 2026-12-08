---
id: "2493"
slug: "divide-nodes-into-the-maximum-number-of-groups"
difficulty: "Hard"
category: "Algorithms"
tags: ["depth-first-search","breadth-first-search","union-find","graph"]
ac_rate: 47.09986916703009
likes: 37
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/divide-nodes-into-the-maximum-number-of-groups/"
leetcode_com_url: "https://leetcode.com/problems/divide-nodes-into-the-maximum-number-of-groups/"
---

# 2493. 将节点分成尽可能多的组 / Divide Nodes Into the Maximum Number of Groups

## 中文题目

给你一个正整数 `n` ，表示一个 **无向** 图中的节点数目，节点编号从 `1` 到 `n` 。

同时给你一个二维整数数组 `edges` ，其中 `edges[i] = [ai, bi]` 表示节点 `ai` 和 `bi`<sub> </sub>之间有一条 **双向** 边。注意给定的图可能是不连通的。

请你将图划分为 `m` 个组（编号从 **1** 开始），满足以下要求：

- 图中每个节点都只属于一个组。
- 图中每条边连接的两个点 `[ai, bi]` ，如果 `ai` 属于编号为 `x` 的组，`bi` 属于编号为 `y` 的组，那么 `|y - x| = 1` 。

请你返回最多可以将节点分为多少个组（也就是最大的 `m` ）。如果没办法在给定条件下分组，请你返回 `-1` 。

**示例 1：**

![](https://assets.leetcode.com/uploads/2022/10/13/example1.png)

```
输入：n = 6, edges = [[1,2],[1,4],[1,5],[2,6],[2,3],[4,6]]
输出：4
解释：如上图所示，
- 节点 5 在第一个组。
- 节点 1 在第二个组。
- 节点 2 和节点 4 在第三个组。
- 节点 3 和节点 6 在第四个组。
所有边都满足题目要求。
如果我们创建第五个组，将第三个组或者第四个组中任何一个节点放到第五个组，至少有一条边连接的两个节点所属的组编号不符合题目要求。
```

**示例 2：**

```
输入：n = 3, edges = [[1,2],[2,3],[3,1]]
输出：-1
解释：如果我们将节点 1 放入第一个组，节点 2 放入第二个组，节点 3 放入第三个组，前两条边满足题目要求，但第三条边不满足题目要求。
没有任何符合题目要求的分组方式。
```

**提示：**

- `1 <= n <= 500`
- `1 <= edges.length <= 104`
- `edges[i].length == 2`
- `1 <= ai, bi <= n`
- `ai != bi`
- 两个点之间至多只有一条边。

## English Statement

You are given a positive integer `n` representing the number of nodes in an **undirected** graph. The nodes are labeled from `1` to `n`.

You are also given a 2D integer array `edges`, where `edges[i] = [ai, bi]` indicates that there is a **bidirectional** edge between nodes `ai` and `bi`. **Notice** that the given graph may be disconnected.

Divide the nodes of the graph into `m` groups (**1-indexed**) such that:

- Each node in the graph belongs to exactly one group.
- For every pair of nodes in the graph that are connected by an edge `[ai, bi]`, if `ai` belongs to the group with index `x`, and `bi` belongs to the group with index `y`, then `|y - x| = 1`.

Return *the maximum number of groups (i.e., maximum* `m`*) into which you can divide the nodes*. Return `-1` *if it is impossible to group the nodes with the given conditions*.

**Example 1:**

![](https://assets.leetcode.com/uploads/2022/10/13/example1.png)

```
Input: n = 6, edges = [[1,2],[1,4],[1,5],[2,6],[2,3],[4,6]]
Output: 4
Explanation: As shown in the image we:
- Add node 5 to the first group.
- Add node 1 to the second group.
- Add nodes 2 and 4 to the third group.
- Add nodes 3 and 6 to the fourth group.
We can see that every edge is satisfied.
It can be shown that that if we create a fifth group and move any node from the third or fourth group to it, at least on of the edges will not be satisfied.
```

**Example 2:**

```
Input: n = 3, edges = [[1,2],[2,3],[3,1]]
Output: -1
Explanation: If we add node 1 to the first group, node 2 to the second group, and node 3 to the third group to satisfy the first two edges, we can see that the third edge will not be satisfied.
It can be shown that no grouping is possible.
```

**Constraints:**

- `1 <= n <= 500`
- `1 <= edges.length <= 104`
- `edges[i].length == 2`
- `1 <= ai, bi <= n`
- `ai != bi`
- There is at most one edge between any pair of vertices.

## Hints

- If the graph is not bipartite, it is not possible to group the nodes.
- Notice that we can solve the problem for each connected component independently, and the final answer will be just the sum of the maximum number of groups in each component.
- Finally, to solve the problem for each connected component, we can notice that if for some node v we fix its position to be in the leftmost group, then we can also evaluate the position of every other node. That position is the depth of the node in a bfs tree after rooting at node v.

## Similar Questions

- [二叉树的层序遍历](https://leetcode.cn/problems/binary-tree-level-order-traversal/) (Medium)
- [判断二分图](https://leetcode.cn/problems/is-graph-bipartite/) (Medium)
- [图中的最短环](https://leetcode.cn/problems/shortest-cycle-in-a-graph/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def magnificentSets(self, n: int, edges: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int magnificentSets(int n, vector<vector<int>>& edges) {
        
    }
};
```
