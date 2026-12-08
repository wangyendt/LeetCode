---
id: "2509"
slug: "cycle-length-queries-in-a-tree"
difficulty: "Hard"
category: "Algorithms"
tags: ["tree","array","binary-tree","lowest-common-ancestor","binary-lifting"]
ac_rate: 67.26694915254237
likes: 36
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/cycle-length-queries-in-a-tree/"
leetcode_com_url: "https://leetcode.com/problems/cycle-length-queries-in-a-tree/"
---

# 2509. 查询树中环的长度 / Cycle Length Queries in a Tree

## 中文题目

给你一个整数 `n` ，表示你有一棵含有 `2n - 1` 个节点的 **完全二叉树** 。根节点的编号是 `1` ，树中编号在`[1, 2n - 1 - 1]` 之间，编号为 `val` 的节点都有两个子节点，满足：

- 左子节点的编号为 `2 * val`
- 右子节点的编号为 `2 * val + 1`

给你一个长度为 `m` 的查询数组 `queries` ，它是一个二维整数数组，其中 `queries[i] = [ai, bi]` 。对于每个查询，求出以下问题的解：

1. 在节点编号为 `ai` 和 `bi` 之间添加一条边。
2. 求出图中环的长度。
3. 删除节点编号为 `ai` 和 `bi` 之间新添加的边。

**注意：**

- **环** 是开始和结束于同一节点的一条路径，路径中每条边都只会被访问一次。
- 环的长度是环中边的数目。
- 在树中添加额外的边后，两个点之间可能会有多条边。

请你返回一个长度为 `m` 的数组 `answer` ，其中 `answer[i]` 是第 `i` 个查询的结果*。*

**示例 1：**

![](https://assets.leetcode.com/uploads/2022/10/25/bexample1.png)

```
输入：n = 3, queries = [[5,3],[4,7],[2,3]]
输出：[4,5,3]
解释：上图是一棵有 23 - 1 个节点的树。红色节点表示添加额外边后形成环的节点。
- 在节点 3 和节点 5 之间添加边后，环为 [5,2,1,3] ，所以第一个查询的结果是 4 。删掉添加的边后处理下一个查询。
- 在节点 4 和节点 7 之间添加边后，环为 [4,2,1,3,7] ，所以第二个查询的结果是 5 。删掉添加的边后处理下一个查询。
- 在节点 2 和节点 3 之间添加边后，环为 [2,1,3] ，所以第三个查询的结果是 3 。删掉添加的边。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2022/10/25/aexample2.png)

```
输入：n = 2, queries = [[1,2]]
输出：[2]
解释：上图是一棵有 22 - 1 个节点的树。红色节点表示添加额外边后形成环的节点。
- 在节点 1 和节点 2 之间添加边后，环为 [2,1] ，所以第一个查询的结果是 2 。删掉添加的边。
```

**提示：**

- `2 <= n <= 30`
- `m == queries.length`
- `1 <= m <= 105`
- `queries[i].length == 2`
- `1 <= ai, bi <= 2n - 1`
- `ai != bi`

## English Statement

You are given an integer `n`. There is a **complete binary tree** with `2n - 1` nodes. The root of that tree is the node with the value `1`, and every node with a value `val` in the range `[1, 2n - 1 - 1]` has two children where:

- The left node has the value `2 * val`, and
- The right node has the value `2 * val + 1`.

You are also given a 2D integer array `queries` of length `m`, where `queries[i] = [ai, bi]`. For each query, solve the following problem:

1. Add an edge between the nodes with values `ai` and `bi`.
2. Find the length of the cycle in the graph.
3. Remove the added edge between nodes with values `ai` and `bi`.

**Note** that:

- A **cycle** is a path that starts and ends at the same node, and each edge in the path is visited only once.
- The length of a cycle is the number of edges visited in the cycle.
- There could be multiple edges between two nodes in the tree after adding the edge of the query.

Return *an array* `answer` *of length* `m` *where* `answer[i]` *is the answer to the* `ith` *query.*

**Example 1:**

![](https://assets.leetcode.com/uploads/2022/10/25/bexample1.png)

```
Input: n = 3, queries = [[5,3],[4,7],[2,3]]
Output: [4,5,3]
Explanation: The diagrams above show the tree of 23 - 1 nodes. Nodes colored in red describe the nodes in the cycle after adding the edge.
- After adding the edge between nodes 3 and 5, the graph contains a cycle of nodes [5,2,1,3]. Thus answer to the first query is 4. We delete the added edge and process the next query.
- After adding the edge between nodes 4 and 7, the graph contains a cycle of nodes [4,2,1,3,7]. Thus answer to the second query is 5. We delete the added edge and process the next query.
- After adding the edge between nodes 2 and 3, the graph contains a cycle of nodes [2,1,3]. Thus answer to the third query is 3. We delete the added edge.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2022/10/25/aexample2.png)

```
Input: n = 2, queries = [[1,2]]
Output: [2]
Explanation: The diagram above shows the tree of 22 - 1 nodes. Nodes colored in red describe the nodes in the cycle after adding the edge.
- After adding the edge between nodes 1 and 2, the graph contains a cycle of nodes [2,1]. Thus answer for the first query is 2. We delete the added edge.
```

**Constraints:**

- `2 <= n <= 30`
- `m == queries.length`
- `1 <= m <= 105`
- `queries[i].length == 2`
- `1 <= ai, bi <= 2n - 1`
- `ai != bi`

## Hints

- Find the distance between nodes “a” and “b”.
- distance(a, b) = depth(a) + depth(b) - 2 \* depth(LCA(a, b)). Where depth(a) denotes depth from root to node “a” and LCA(a, b) denotes the lowest common ancestor of nodes “a” and “b”.
- To find LCA(a, b), iterate over all ancestors of node “a” and check if it is the ancestor of node “b” too. If so, take the one with maximum depth.

## Similar Questions

- [填充每个节点的下一个右侧节点指针](https://leetcode.cn/problems/populating-next-right-pointers-in-each-node/) (Medium)
- [二叉树的最近公共祖先](https://leetcode.cn/problems/lowest-common-ancestor-of-a-binary-tree/) (Medium)
- [二叉树寻路](https://leetcode.cn/problems/path-in-zigzag-labelled-binary-tree/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def cycleLengthQueries(self, n: int, queries: list[list[int]]) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> cycleLengthQueries(int n, vector<vector<int>>& queries) {
        
    }
};
```
