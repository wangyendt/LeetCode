---
id: "3419"
slug: "minimize-the-maximum-edge-weight-of-graph"
difficulty: "Medium"
category: "Algorithms"
tags: ["depth-first-search","breadth-first-search","graph","binary-search","shortest-path"]
ac_rate: 52.532228360957646
likes: 11
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimize-the-maximum-edge-weight-of-graph/"
leetcode_com_url: "https://leetcode.com/problems/minimize-the-maximum-edge-weight-of-graph/"
---

# 3419. 图的最大边权的最小值 / Minimize the Maximum Edge Weight of Graph

## 中文题目

给你两个整数 `n` 和 `threshold` ，同时给你一个 `n` 个节点的 **有向** 带权图，节点编号为 `0` 到 `n - 1` 。这个图用 **二维** 整数数组 `edges` 表示，其中 `edges[i] = [Ai, Bi, Wi]` 表示节点 `Ai` 到节点 `Bi` 之间有一条边权为 `Wi`的有向边。

你需要从这个图中删除一些边（也可能 **不** 删除任何边），使得这个图满足以下条件：

- 所有其他节点都可以到达节点 0 。
- 图中剩余边的 **最大** 边权值尽可能小。
- 每个节点都 **至多** 有 `threshold` 条出去的边。

请你返回删除必要的边后，**最大** 边权的 **最小值** 为多少。如果无法满足所有的条件，请你返回 -1 。

**示例 1：**

**输入：**n = 5, edges = \[\[1,0,1\],\[2,0,2\],\[3,0,1\],\[4,3,1\],\[2,1,1\]\], threshold = 2

**输出：**1

**解释：**

![](https://assets.leetcode.com/uploads/2024/12/09/s-1.png)

删除边 `2 -> 0` 。剩余边中的最大值为 1 。

**示例 2：**

**输入：**n = 5, edges = \[\[0,1,1\],\[0,2,2\],\[0,3,1\],\[0,4,1\],\[1,2,1\],\[1,4,1\]\], threshold = 1

**输出：**-1

**解释：**

无法从节点 2 到节点 0 。

**示例 3：**

**输入：**n = 5, edges = \[\[1,2,1\],\[1,3,3\],\[1,4,5\],\[2,3,2\],\[3,4,2\],\[4,0,1\]\], threshold = 1

**输出：**2

**解释：**

![](https://assets.leetcode.com/uploads/2024/12/09/s2-1.png)

删除边 `1 -> 3` 和 `1 -> 4` 。剩余边中的最大值为 2 。

**示例 4：**

**输入：**n = 5, edges = \[\[1,2,1\],\[1,3,3\],\[1,4,5\],\[2,3,2\],\[4,0,1\]\], threshold = 1

**输出：**-1

**提示：**

- `2 <= n <= 105`
- `1 <= threshold <= n - 1`
- `1 <= edges.length <= min(105, n * (n - 1) / 2).`
- `edges[i].length == 3`
- `0 <= Ai, Bi < n`
- `Ai != Bi`
- `1 <= Wi <= 106`
- 一对节点之间 **可能** 会有多条边，但它们的权值互不相同。

## English Statement

You are given two integers, `n` and `threshold`, as well as a **directed** weighted graph of `n` nodes numbered from 0 to `n - 1`. The graph is represented by a **2D** integer array `edges`, where `edges[i] = [Ai, Bi, Wi]` indicates that there is an edge going from node `Ai` to node `Bi` with weight `Wi`.

You have to remove some edges from this graph (possibly **none**), so that it satisfies the following conditions:

- Node 0 must be reachable from all other nodes.
- The **maximum** edge weight in the resulting graph is **minimized**.
- Each node has **at most** `threshold` outgoing edges.

Return the **minimum** possible value of the **maximum** edge weight after removing the necessary edges. If it is impossible for all conditions to be satisfied, return -1.

**Example 1:**

**Input:** n = 5, edges = \[\[1,0,1\],\[2,0,2\],\[3,0,1\],\[4,3,1\],\[2,1,1\]\], threshold = 2

**Output:** 1

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/12/09/s-1.png)

Remove the edge `2 -> 0`. The maximum weight among the remaining edges is 1.

**Example 2:**

**Input:** n = 5, edges = \[\[0,1,1\],\[0,2,2\],\[0,3,1\],\[0,4,1\],\[1,2,1\],\[1,4,1\]\], threshold = 1

**Output:** -1

**Explanation:**

It is impossible to reach node 0 from node 2.

**Example 3:**

**Input:** n = 5, edges = \[\[1,2,1\],\[1,3,3\],\[1,4,5\],\[2,3,2\],\[3,4,2\],\[4,0,1\]\], threshold = 1

**Output:** 2

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/12/09/s2-1.png)

Remove the edges `1 -> 3` and `1 -> 4`. The maximum weight among the remaining edges is 2.

**Example 4:**

**Input:** n = 5, edges = \[\[1,2,1\],\[1,3,3\],\[1,4,5\],\[2,3,2\],\[4,0,1\]\], threshold = 1

**Output:** -1

**Constraints:**

- `2 <= n <= 105`
- `1 <= threshold <= n - 1`
- `1 <= edges.length <= min(105, n * (n - 1) / 2).`
- `edges[i].length == 3`
- `0 <= Ai, Bi < n`
- `Ai != Bi`
- `1 <= Wi <= 106`
- There **may be** multiple edges between a pair of nodes, but they must have unique weights.

## Hints

- Can we use binary search?
- Invert the edges in the graph.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minMaxWeight(self, n: int, edges: List[List[int]], threshold: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minMaxWeight(int n, vector<vector<int>>& edges, int threshold) {
        
    }
};
```
