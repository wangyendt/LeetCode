---
id: "2360"
slug: "longest-cycle-in-a-graph"
difficulty: "Hard"
category: "Algorithms"
tags: ["depth-first-search","breadth-first-search","graph","topological-sort","kosarajus-algorithm","tarjans-scc-algorithm"]
ac_rate: 47.808137215795774
likes: 85
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/longest-cycle-in-a-graph/"
leetcode_com_url: "https://leetcode.com/problems/longest-cycle-in-a-graph/"
---

# 2360. 图中的最长环 / Longest Cycle in a Graph

## 中文题目

给你一个 `n` 个节点的 **有向图** ，节点编号为 `0` 到 `n - 1` ，其中每个节点 **至多** 有一条出边。

图用一个大小为 `n` 下标从 **0** 开始的数组 `edges` 表示，节点 `i` 到节点 `edges[i]` 之间有一条有向边。如果节点 `i` 没有出边，那么 `edges[i] == -1` 。

请你返回图中的 **最长** 环，如果没有任何环，请返回 `-1` 。

一个环指的是起点和终点是 **同一个** 节点的路径。

**示例 1：**

![](https://assets.leetcode.com/uploads/2022/06/08/graph4drawio-5.png)

```
输入：edges = [3,3,4,2,3]
输出去：3
解释：图中的最长环是：2 -> 4 -> 3 -> 2 。
这个环的长度为 3 ，所以返回 3 。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2022/06/07/graph4drawio-1.png)

```
输入：edges = [2,-1,3,1]
输出：-1
解释：图中没有任何环。
```

**提示：**

- `n == edges.length`
- `2 <= n <= 105`
- `-1 <= edges[i] < n`
- `edges[i] != i`

## English Statement

You are given a **directed** graph of `n` nodes numbered from `0` to `n - 1`, where each node has **at most one** outgoing edge.

The graph is represented with a given **0-indexed** array `edges` of size `n`, indicating that there is a directed edge from node `i` to node `edges[i]`. If there is no outgoing edge from node `i`, then `edges[i] == -1`.

Return *the length of the **longest** cycle in the graph*. If no cycle exists, return `-1`.

A cycle is a path that starts and ends at the **same** node.

**Example 1:**

![](https://assets.leetcode.com/uploads/2022/06/08/graph4drawio-5.png)

```
Input: edges = [3,3,4,2,3]
Output: 3
Explanation: The longest cycle in the graph is the cycle: 2 -> 4 -> 3 -> 2.
The length of this cycle is 3, so 3 is returned.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2022/06/07/graph4drawio-1.png)

```
Input: edges = [2,-1,3,1]
Output: -1
Explanation: There are no cycles in this graph.
```

**Constraints:**

- `n == edges.length`
- `2 <= n <= 105`
- `-1 <= edges[i] < n`
- `edges[i] != i`

## Hints

- How many cycles can each node at most be part of?
- Each node can be part of at most one cycle. Start from each node and find the cycle that it is part of if there is any. Save the already visited nodes to not repeat visiting the same cycle multiple times.

## Similar Questions

- [奇怪的打印机 II](https://leetcode.cn/problems/strange-printer-ii/) (Hard)
- [逐层排序二叉树所需的最少操作数目](https://leetcode.cn/problems/minimum-number-of-operations-to-sort-a-binary-tree-by-level/) (Medium)
- [图中的最短环](https://leetcode.cn/problems/shortest-cycle-in-a-graph/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def longestCycle(self, edges: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int longestCycle(vector<int>& edges) {
        
    }
};
```
