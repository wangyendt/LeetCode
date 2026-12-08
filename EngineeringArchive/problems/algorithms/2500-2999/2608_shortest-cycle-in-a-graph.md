---
id: "2608"
slug: "shortest-cycle-in-a-graph"
difficulty: "Hard"
category: "Algorithms"
tags: ["breadth-first-search","graph"]
ac_rate: 47.46231581324451
likes: 45
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/shortest-cycle-in-a-graph/"
leetcode_com_url: "https://leetcode.com/problems/shortest-cycle-in-a-graph/"
---

# 2608. 图中的最短环 / Shortest Cycle in a Graph

## 中文题目

现有一个含 `n` 个顶点的 **双向** 图，每个顶点按从 `0` 到 `n - 1` 标记。图中的边由二维整数数组 `edges` 表示，其中 `edges[i] = [ui, vi]` 表示顶点 `ui` 和 `vi` 之间存在一条边。每对顶点最多通过一条边连接，并且不存在与自身相连的顶点。

返回图中 **最短** 环的长度。如果不存在环，则返回 `-1` 。

**环** 是指以同一节点开始和结束，并且路径中的每条边仅使用一次。

**示例 1：**

![](https://assets.leetcode.com/uploads/2023/01/04/cropped.png)

```
输入：n = 7, edges = [[0,1],[1,2],[2,0],[3,4],[4,5],[5,6],[6,3]]
输出：3
解释：长度最小的循环是：0 -> 1 -> 2 -> 0 
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2023/01/04/croppedagin.png)

```
输入：n = 4, edges = [[0,1],[0,2]]
输出：-1
解释：图中不存在循环
```

**提示：**

- `2 <= n <= 1000`
- `1 <= edges.length <= 1000`
- `edges[i].length == 2`
- `0 <= ui, vi < n`
- `ui != vi`
- 不存在重复的边

## English Statement

There is a **bi-directional** graph with `n` vertices, where each vertex is labeled from `0` to `n - 1`. The edges in the graph are represented by a given 2D integer array `edges`, where `edges[i] = [ui, vi]` denotes an edge between vertex `ui` and vertex `vi`. Every vertex pair is connected by at most one edge, and no vertex has an edge to itself.

Return *the length of the **shortest** cycle in the graph*. If no cycle exists, return `-1`.

A cycle is a path that starts and ends at the same node, and each edge in the path is used only once.

**Example 1:**

![](https://assets.leetcode.com/uploads/2023/01/04/cropped.png)

```
Input: n = 7, edges = [[0,1],[1,2],[2,0],[3,4],[4,5],[5,6],[6,3]]
Output: 3
Explanation: The cycle with the smallest length is : 0 -> 1 -> 2 -> 0 
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2023/01/04/croppedagin.png)

```
Input: n = 4, edges = [[0,1],[0,2]]
Output: -1
Explanation: There are no cycles in this graph.
```

**Constraints:**

- `2 <= n <= 1000`
- `1 <= edges.length <= 1000`
- `edges[i].length == 2`
- `0 <= ui, vi < n`
- `ui != vi`
- There are no repeated edges.

## Hints

- How can BFS be used?
- For each vertex u, calculate the length of the shortest cycle that contains vertex u using BFS

## Similar Questions

- [冗余连接](https://leetcode.cn/problems/redundant-connection/) (Medium)
- [图中的最长环](https://leetcode.cn/problems/longest-cycle-in-a-graph/) (Hard)
- [将节点分成尽可能多的组](https://leetcode.cn/problems/divide-nodes-into-the-maximum-number-of-groups/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def findShortestCycle(self, n: int, edges: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int findShortestCycle(int n, vector<vector<int>>& edges) {
        
    }
};
```
