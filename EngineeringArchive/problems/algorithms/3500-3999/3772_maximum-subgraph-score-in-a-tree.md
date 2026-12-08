---
id: "3772"
slug: "maximum-subgraph-score-in-a-tree"
difficulty: "Hard"
category: "Algorithms"
tags: ["tree","depth-first-search","array","dynamic-programming"]
ac_rate: 74.70651013874067
likes: 5
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-subgraph-score-in-a-tree/"
leetcode_com_url: "https://leetcode.com/problems/maximum-subgraph-score-in-a-tree/"
---

# 3772. 树中子图的最大得分 / Maximum Subgraph Score in a Tree

## 中文题目

给你一个 **无向树** ，它包含 `n` 个节点，编号从 0 到 `n - 1`。树由一个长度为 `n - 1` 的二维整数数组 `edges` 描述，其中 `edges[i] = [ai, bi]` 表示在节点 `ai` 和节点 `bi` 之间有一条边。

另给你一个长度为 `n` 的整数数组 `good`，其中 `good[i]` 为 1 表示第 `i` 个节点是好节点，为 0 表示它是坏节点。

定义 **子图** 的 **得分** 为子图中好节点的数量减去坏节点的数量。

对于每个节点 `i`，找到包含节点 `i` 的所有 **连通子图** 中可能的最大得分。

返回一个长度为 `n` 的整数数组，其中第 `i` 个元素是节点 `i` 的 **最大得分** 。

**子图** 是原图的一个子集，其顶点和边均来自原图。

**连通子图** 是一个子图，其中每一对顶点都可以通过该子图的边相互到达。

**示例 1：**

![Tree Example 1](https://assets.leetcode.com/uploads/2025/11/17/tree1fixed.png)

**输入：** n = 3, edges = \[\[0,1\],\[1,2\]\], good = \[1,0,1\]

**输出：** \[1,1,1\]

**解释：**

- 绿色节点是好节点，红色节点是坏节点。
- 对于每个节点，包含它的最佳连通子图是整棵树，该树有 2 个好节点和 1 个坏节点，得分为 1。
- 包含某个节点的其他连通子图可能有相同的得分。

**示例 2：**

![Tree Example 2](https://assets.leetcode.com/uploads/2025/11/17/tree2.png)

**输入：** n = 5, edges = \[\[1,0\],\[1,2\],\[1,3\],\[3,4\]\], good = \[0,1,0,1,1\]

**输出：** \[2,3,2,3,3\]

**解释：**

- 节点 0：最佳连通子图由节点 `0, 1, 3, 4` 组成，其中有 3 个好节点和 1 个坏节点，得分为 `3 - 1 = 2`。
- 节点 1、3 和 4：最佳连通子图由节点 `1, 3, 4` 组成，其中有 3 个好节点，得分为 3。
- 节点 2：最佳连通子图由节点 `1, 2, 3, 4` 组成，其中有 3 个好节点和 1 个坏节点，得分为 `3 - 1 = 2`。

**示例 3：**

![Tree Example 3](https://assets.leetcode.com/uploads/2025/11/17/tree3.png)

**输入：** n = 2, edges = \[\[0,1\]\], good = \[0,0\]

**输出：** \[-1,-1\]

**解释：**

对于每个节点，包含另一节点只会增加一个坏节点，因此每个节点的最佳得分为 -1。

**提示：**

- `2 <= n <= 105`
- `edges.length == n - 1`
- `edges[i] = [ai, bi]`
- `0 <= ai, bi < n`
- `good.length == n`
- `0 <= good[i] <= 1`
- 输入保证 `edges` 表示一棵有效树。

## English Statement

You are given an **undirected tree** with `n` nodes, numbered from 0 to `n - 1`. It is represented by a 2D integer array `edges`​​​​​​​ of length `n - 1`, where `edges[i] = [ai, bi]` indicates that there is an edge between nodes `ai` and `bi` in the tree.

You are also given an integer array `good` of length `n`, where `good[i]` is 1 if the `ith` node is good, and 0 if it is bad.

Define the **score** of a **subgraph** as the number of good nodes minus the number of bad nodes in that subgraph.

For each node `i`, find the **maximum** possible score among all **connected subgraphs** that contain node `i`.

Return an array of `n` integers where the `ith` element is the **maximum** score for node `i`.

A **subgraph** is a graph whose vertices and edges are subsets of the original graph.

A **connected subgraph** is a subgraph in which every pair of its vertices is reachable from one another using only its edges.

**Example 1:**

![Tree Example 1](https://assets.leetcode.com/uploads/2025/11/17/tree1fixed.png)

**Input:** n = 3, edges = \[\[0,1\],\[1,2\]\], good = \[1,0,1\]

**Output:** \[1,1,1\]

**Explanation:**

- Green nodes are good and red nodes are bad.
- For each node, the best connected subgraph containing it is the whole tree, which has 2 good nodes and 1 bad node, resulting in a score of 1.
- Other connected subgraphs containing a node may have the same score.

**Example 2:**

![Tree Example 2](https://assets.leetcode.com/uploads/2025/11/17/tree2.png)

**Input:** n = 5, edges = \[\[1,0\],\[1,2\],\[1,3\],\[3,4\]\], good = \[0,1,0,1,1\]

**Output:** \[2,3,2,3,3\]

**Explanation:**

- Node 0: The best connected subgraph consists of nodes `0, 1, 3, 4`, which has 3 good nodes and 1 bad node, resulting in a score of `3 - 1 = 2`.
- Nodes 1, 3, and 4: The best connected subgraph consists of nodes `1, 3, 4`, which has 3 good nodes, resulting in a score of 3.
- Node 2: The best connected subgraph consists of nodes `1, 2, 3, 4`, which has 3 good nodes and 1 bad node, resulting in a score of `3 - 1 = 2`.

**Example 3:**

![Tree Example 3](https://assets.leetcode.com/uploads/2025/11/17/tree3.png)

**Input:** n = 2, edges = \[\[0,1\]\], good = \[0,0\]

**Output:** \[-1,-1\]

**Explanation:**

For each node, including the other node only adds another bad node, so the best score for both nodes is -1.

**Constraints:**

- `2 <= n <= 105`
- `edges.length == n - 1`
- `edges[i] = [ai, bi]`
- `0 <= ai, bi < n`
- `good.length == n`
- `0 <= good[i] <= 1`
- The input is generated such that `edges` represents a valid tree.

## Hints

- Use rerooting dynamic programming

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxSubgraphScore(self, n: int, edges: List[List[int]], good: List[int]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> maxSubgraphScore(int n, vector<vector<int>>& edges, vector<int>& good) {
        
    }
};
```
