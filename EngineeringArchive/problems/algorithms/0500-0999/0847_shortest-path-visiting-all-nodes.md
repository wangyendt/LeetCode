---
id: "847"
slug: "shortest-path-visiting-all-nodes"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","breadth-first-search","graph","dynamic-programming","bitmask"]
ac_rate: 67.66689832795062
likes: 442
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/shortest-path-visiting-all-nodes/"
leetcode_com_url: "https://leetcode.com/problems/shortest-path-visiting-all-nodes/"
---

# 847. 访问所有节点的最短路径 / Shortest Path Visiting All Nodes

## 中文题目

存在一个由 `n` 个节点组成的无向连通图，图中的节点按从 `0` 到 `n - 1` 编号。

给你一个数组 `graph` 表示这个图。其中，`graph[i]` 是一个列表，由所有与节点 `i` 直接相连的节点组成。

返回能够访问所有节点的最短路径的长度。你可以在任一节点开始和停止，也可以多次重访节点，并且可以重用边。

**示例 1：**

![](https://assets.leetcode.com/uploads/2021/05/12/shortest1-graph.jpg)

```
输入：graph = [[1,2,3],[0],[0],[0]]
输出：4
解释：一种可能的路径为 [1,0,2,0,3]
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2021/05/12/shortest2-graph.jpg)

```
输入：graph = [[1],[0,2,4],[1,3,4],[2],[1,2]]
输出：4
解释：一种可能的路径为 [0,1,4,2,3]
```

**提示：**

- `n == graph.length`
- `1 <= n <= 12`
- `0 <= graph[i].length < n`
- `graph[i]` 不包含 `i`
- 如果 `graph[a]` 包含 `b` ，那么 `graph[b]` 也包含 `a`
- 输入的图总是连通图

## English Statement

You have an undirected, connected graph of `n` nodes labeled from `0` to `n - 1`. You are given an array `graph` where `graph[i]` is a list of all the nodes connected with node `i` by an edge.

Return *the length of the shortest path that visits every node*. You may start and stop at any node, you may revisit nodes multiple times, and you may reuse edges.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/05/12/shortest1-graph.jpg)

```
Input: graph = [[1,2,3],[0],[0],[0]]
Output: 4
Explanation: One possible path is [1,0,2,0,3]
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2021/05/12/shortest2-graph.jpg)

```
Input: graph = [[1],[0,2,4],[1,3,4],[2],[1,2]]
Output: 4
Explanation: One possible path is [0,1,4,2,3]
```

**Constraints:**

- `n == graph.length`
- `1 <= n <= 12`
- `0 <= graph[i].length < n`
- `graph[i]` does not contain `i`.
- If `graph[a]` contains `b`, then `graph[b]` contains `a`.
- The input graph is always connected.

## Hints

_No hints available._

## Similar Questions

- [找出分数最低的排列](https://leetcode.cn/problems/find-the-minimum-cost-array-permutation/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def shortestPathLength(self, graph: list[list[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int shortestPathLength(vector<vector<int>>& graph) {
        
    }
};
```
