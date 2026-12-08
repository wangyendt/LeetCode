---
id: "3547"
slug: "maximum-sum-of-edge-values-in-a-graph"
difficulty: "Hard"
category: "Algorithms"
tags: ["greedy","graph","math"]
ac_rate: 49.70659302726959
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-sum-of-edge-values-in-a-graph/"
leetcode_com_url: "https://leetcode.com/problems/maximum-sum-of-edge-values-in-a-graph/"
---

# 3547. 图中边值的最大和 / Maximum Sum of Edge Values in a Graph

## 中文题目

给你一个包含 `n` 个节点的 **无向连通图**，节点按从 `0` 到 `n - 1` 编号。每个节点 **最多** 与其他两个节点相连。

图中包含 `m` 条边，使用一个二维数组 `edges` 表示，其中 `edges[i] = [ai, bi]` 表示节点 `ai` 和节点 `bi` 之间有一条边。

你需要为每个节点分配一个从 `1` 到 `n` 的 **唯一** 值。边的值定义为其两端节点值的 **乘积** 。

你的得分是图中所有边值的总和。

返回你可以获得的 **最大** 得分。

**示例 1：**

![](https://assets.leetcode.com/uploads/2025/05/12/screenshot-from-2025-05-13-01-27-52.png)

**输入：**n = 4, edges = \[\[0,1\],\[1,2\],\[2,3\]\]

**输出：**23

**解释：**

上图展示了一个最优的节点值分配方式。边值的总和为：`(1 * 3) + (3 * 4) + (4 * 2) = 23`。

**示例 2：**

![](https://assets.leetcode.com/uploads/2025/03/23/graphproblemex2drawio.png)

**输入：** n = 6, edges = \[\[0,3\],\[4,5\],\[2,0\],\[1,3\],\[2,4\],\[1,5\]\]

**输出：** 82

**解释：**

上图展示了一个最优的节点值分配方式。边值的总和为：`(1 * 2) + (2 * 4) + (4 * 6) + (6 * 5) + (5 * 3) + (3 * 1) = 82`。

**提示：**

- `1 <= n <= 5 * 104`
- `m == edges.length`
- `1 <= m <= n`
- `edges[i].length == 2`
- `0 <= ai, bi < n`
- `ai != bi`
- 图中不存在重复边。
- 图是连通的。
- 每个节点最多与其他两个节点相连。

## English Statement

You are given an **undirected connected** graph of `n` nodes, numbered from `0` to `n - 1`. Each node is connected to **at most** 2 other nodes.

The graph consists of `m` edges, represented by a 2D array `edges`, where `edges[i] = [ai, bi]` indicates that there is an edge between nodes `ai` and `bi`.

You have to assign a **unique** value from `1` to `n` to each node. The value of an edge will be the **product** of the values assigned to the two nodes it connects.

Your score is the sum of the values of all edges in the graph.

Return the **maximum** score you can achieve.

**Example 1:**

![](https://assets.leetcode.com/uploads/2025/05/12/screenshot-from-2025-05-13-01-27-52.png)

**Input:** n = 4, edges = \[\[0,1\],\[1,2\],\[2,3\]\]

**Output:** 23

**Explanation:**

The diagram above illustrates an optimal assignment of values to nodes. The sum of the values of the edges is: `(1 * 3) + (3 * 4) + (4 * 2) = 23`.

**Example 2:**

![](https://assets.leetcode.com/uploads/2025/03/23/graphproblemex2drawio.png)

**Input:** n = 6, edges = \[\[0,3\],\[4,5\],\[2,0\],\[1,3\],\[2,4\],\[1,5\]\]

**Output:** 82

**Explanation:**

The diagram above illustrates an optimal assignment of values to nodes. The sum of the values of the edges is: `(1 * 2) + (2 * 4) + (4 * 6) + (6 * 5) + (5 * 3) + (3 * 1) = 82`.

**Constraints:**

- `1 <= n <= 5 * 104`
- `m == edges.length`
- `1 <= m <= n`
- `edges[i].length == 2`
- `0 <= ai, bi < n`
- `ai != bi`
- There are no repeated edges.
- The graph is connected.
- Each node is connected to at most 2 other nodes.

## Hints

- The graph is either a simple path or a cycle.
- Greedily assign values to the nodes.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxScore(self, n: int, edges: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maxScore(int n, vector<vector<int>>& edges) {
        
    }
};
```
