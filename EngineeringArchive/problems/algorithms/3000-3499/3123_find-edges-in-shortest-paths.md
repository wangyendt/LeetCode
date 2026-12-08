---
id: "3123"
slug: "find-edges-in-shortest-paths"
difficulty: "Hard"
category: "Algorithms"
tags: ["depth-first-search","breadth-first-search","graph","shortest-path","heap-priority-queue"]
ac_rate: 49.8860152503734
likes: 29
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-edges-in-shortest-paths/"
leetcode_com_url: "https://leetcode.com/problems/find-edges-in-shortest-paths/"
---

# 3123. 最短路径中的边 / Find Edges in Shortest Paths

## 中文题目

给你一个 `n` 个节点的无向带权图，节点编号为 `0` 到 `n - 1` 。图中总共有 `m` 条边，用二维数组 `edges` 表示，其中 `edges[i] = [ai, bi, wi]` 表示节点 `ai` 和 `bi` 之间有一条边权为 `wi` 的边。

对于节点 `0` 为出发点，节点 `n - 1` 为结束点的所有最短路，你需要返回一个长度为 `m` 的 **boolean** 数组 `answer` ，如果 `edges[i]` **至少** 在其中一条最短路上，那么 `answer[i]` 为 `true` ，否则 `answer[i]` 为 `false` 。

请你返回数组 `answer` 。

**注意**，图可能不连通。

**示例 1：**

![](https://assets.leetcode.com/uploads/2024/03/05/graph35drawio-1.png)

**输入：**n = 6, edges = \[\[0,1,4\],\[0,2,1\],\[1,3,2\],\[1,4,3\],\[1,5,1\],\[2,3,1\],\[3,5,3\],\[4,5,2\]\]

**输出：**\[true,true,true,false,true,true,true,false\]

**解释：**

以下为节点 0 出发到达节点 5 的 **所有** 最短路：

- 路径 `0 -> 1 -> 5` ：边权和为 `4 + 1 = 5` 。
- 路径 `0 -> 2 -> 3 -> 5` ：边权和为 `1 + 1 + 3 = 5` 。
- 路径 `0 -> 2 -> 3 -> 1 -> 5` ：边权和为 `1 + 1 + 2 + 1 = 5` 。

**示例 2：**

![](https://assets.leetcode.com/uploads/2024/03/05/graphhhh.png)

**输入：**n = 4, edges = \[\[2,0,1\],\[0,1,1\],\[0,3,4\],\[3,2,2\]\]

**输出：**\[true,false,false,true\]

**解释：**

只有一条从节点 0 出发到达节点 3 的最短路 `0 -> 2 -> 3` ，边权和为 `1 + 2 = 3` 。

**提示：**

- `2 <= n <= 5 * 104`
- `m == edges.length`
- `1 <= m <= min(5 * 104, n * (n - 1) / 2)`
- `0 <= ai, bi < n`
- `ai != bi`
- `1 <= wi <= 105`
- 图中没有重边。

## English Statement

You are given an undirected weighted graph of `n` nodes numbered from 0 to `n - 1`. The graph consists of `m` edges represented by a 2D array `edges`, where `edges[i] = [ai, bi, wi]` indicates that there is an edge between nodes `ai` and `bi` with weight `wi`.

Consider all the shortest paths from node 0 to node `n - 1` in the graph. You need to find a **boolean** array `answer` where `answer[i]` is `true` if the edge `edges[i]` is part of **at least** one shortest path. Otherwise, `answer[i]` is `false`.

Return the array `answer`.

**Note** that the graph may not be connected.

**Example 1:**

![](https://assets.leetcode.com/uploads/2024/03/05/graph35drawio-1.png)

**Input:** n = 6, edges = \[\[0,1,4\],\[0,2,1\],\[1,3,2\],\[1,4,3\],\[1,5,1\],\[2,3,1\],\[3,5,3\],\[4,5,2\]\]

**Output:** \[true,true,true,false,true,true,true,false\]

**Explanation:**

The following are **all** the shortest paths between nodes 0 and 5:

- The path `0 -> 1 -> 5`: The sum of weights is `4 + 1 = 5`.
- The path `0 -> 2 -> 3 -> 5`: The sum of weights is `1 + 1 + 3 = 5`.
- The path `0 -> 2 -> 3 -> 1 -> 5`: The sum of weights is `1 + 1 + 2 + 1 = 5`.

**Example 2:**

![](https://assets.leetcode.com/uploads/2024/03/05/graphhhh.png)

**Input:** n = 4, edges = \[\[2,0,1\],\[0,1,1\],\[0,3,4\],\[3,2,2\]\]

**Output:** \[true,false,false,true\]

**Explanation:**

There is one shortest path between nodes 0 and 3, which is the path `0 -> 2 -> 3` with the sum of weights `1 + 2 = 3`.

**Constraints:**

- `2 <= n <= 5 * 104`
- `m == edges.length`
- `1 <= m <= min(5 * 104, n * (n - 1) / 2)`
- `0 <= ai, bi < n`
- `ai != bi`
- `1 <= wi <= 105`
- There are no repeated edges.

## Hints

- Find all the shortest paths starting from nodes 0 and `n - 1` to all other nodes.
- How to use the above calculated shortest paths to check if an edge is part of at least one shortest path from 0 to `n - 1`?

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def findAnswer(self, n: int, edges: List[List[int]]) -> List[bool]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<bool> findAnswer(int n, vector<vector<int>>& edges) {
        
    }
};
```
