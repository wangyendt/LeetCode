---
id: "3553"
slug: "minimum-weighted-subgraph-with-the-required-paths-ii"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","tree","depth-first-search","array","dynamic-programming"]
ac_rate: 58.4653291094685
likes: 11
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-weighted-subgraph-with-the-required-paths-ii/"
leetcode_com_url: "https://leetcode.com/problems/minimum-weighted-subgraph-with-the-required-paths-ii/"
---

# 3553. 包含要求路径的最小带权子图 II / Minimum Weighted Subgraph With the Required Paths II

## 中文题目

给你一个 **无向带权** 树，共有 `n` 个节点，编号从 `0` 到 `n - 1`。这棵树由一个二维整数数组 `edges` 表示，长度为 `n - 1`，其中 `edges[i] = [ui, vi, wi]` 表示存在一条连接节点 `ui` 和 `vi` 的边，权重为 `wi`。

此外，给你一个二维整数数组 `queries`，其中 `queries[j] = [src1j, src2j, destj]`。

返回一个长度等于 `queries.length` 的数组 `answer`，其中 `answer[j]` 表示一个子树的 **最小总权重** ，使用该子树的边可以从 `src1j` 和 `src2j` 到达 `destj`<sub> </sub>。

这里的 **子树** 是指原树中任意节点和边组成的连通子集形成的一棵有效树。

**示例 1：**

**输入：** edges = \[\[0,1,2\],\[1,2,3\],\[1,3,5\],\[1,4,4\],\[2,5,6\]\], queries = \[\[2,3,4\],\[0,2,5\]\]

**输出：** \[12,11\]

**解释：**

蓝色边表示可以得到最优答案的子树之一。

![](https://assets.leetcode.com/uploads/2025/04/02/tree1-4.jpg)

- `answer[0]`：在选出的子树中，从 `src1 = 2` 和 `src2 = 3` 到 `dest = 4` 的路径总权重为 `3 + 5 + 4 = 12`。
- `answer[1]`：在选出的子树中，从 `src1 = 0` 和 `src2 = 2` 到 `dest = 5` 的路径总权重为 `2 + 3 + 6 = 11`。

**示例 2：**

**输入：** edges = \[\[1,0,8\],\[0,2,7\]\], queries = \[\[0,1,2\]\]

**输出：** \[15\]

**解释：**

![](https://assets.leetcode.com/uploads/2025/04/02/tree1-5.jpg)

- `answer[0]`：选出的子树中，从 `src1 = 0` 和 `src2 = 1` 到 `dest = 2` 的路径总权重为 `8 + 7 = 15`。

**提示：**

- `3 <= n <= 105`
- `edges.length == n - 1`
- `edges[i].length == 3`
- `0 <= ui, vi < n`
- `1 <= wi <= 104`
- `1 <= queries.length <= 105`
- `queries[j].length == 3`
- `0 <= src1j, src2j, destj < n`
- `src1j`、`src2j` 和 `destj` 互不不同。
- 输入数据保证 `edges` 表示的是一棵有效的树。

## English Statement

You are given an **undirected weighted** tree with `n` nodes, numbered from `0` to `n - 1`. It is represented by a 2D integer array `edges` of length `n - 1`, where `edges[i] = [ui, vi, wi]` indicates that there is an edge between nodes `ui` and `vi` with weight `wi`.​

Additionally, you are given a 2D integer array `queries`, where `queries[j] = [src1j, src2j, destj]`.

Return an array `answer` of length equal to `queries.length`, where `answer[j]` is the **minimum total weight** of a subtree such that it is possible to reach `destj` from both `src1j` and `src2j` using edges in this subtree.

A **subtree** here is any connected subset of nodes and edges of the original tree forming a valid tree.

**Example 1:**

**Input:** edges = \[\[0,1,2\],\[1,2,3\],\[1,3,5\],\[1,4,4\],\[2,5,6\]\], queries = \[\[2,3,4\],\[0,2,5\]\]

**Output:** \[12,11\]

**Explanation:**

The blue edges represent one of the subtrees that yield the optimal answer.

![](https://assets.leetcode.com/uploads/2025/04/02/tree1-4.jpg)

- `answer[0]`: The total weight of the selected subtree that ensures a path from `src1 = 2` and `src2 = 3` to `dest = 4` is `3 + 5 + 4 = 12`.
- `answer[1]`: The total weight of the selected subtree that ensures a path from `src1 = 0` and `src2 = 2` to `dest = 5` is `2 + 3 + 6 = 11`.

**Example 2:**

**Input:** edges = \[\[1,0,8\],\[0,2,7\]\], queries = \[\[0,1,2\]\]

**Output:** \[15\]

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/04/02/tree1-5.jpg)

- `answer[0]`: The total weight of the selected subtree that ensures a path from `src1 = 0` and `src2 = 1` to `dest = 2` is `8 + 7 = 15`.

**Constraints:**

- `3 <= n <= 105`
- `edges.length == n - 1`
- `edges[i].length == 3`
- `0 <= ui, vi < n`
- `1 <= wi <= 104`
- `1 <= queries.length <= 105`
- `queries[j].length == 3`
- `0 <= src1j, src2j, destj < n`
- `src1j`, `src2j`, and `destj` are pairwise distinct.
- The input is generated such that `edges` represents a valid tree.

## Hints

- Binary lifting
- Find the lowest common ancestor (LCA) of any two nodes using binary lifting
- For any node `x`, let `f(x)` be the distance from the root to `x`. Then for two nodes `x` and `y`:`d(x, y) = f(x) + f(y) - 2 * f(LCA(x, y))`
- For three nodes `a`, `b` and `c`, the minimum total weight of the subtree connecting all three is:`(d(a, b) + d(b, c) + d(c, a)) / 2`, where `d(x, y)` is the distance between nodes `x` and `y`

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minimumWeight(self, edges: List[List[int]], queries: List[List[int]]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> minimumWeight(vector<vector<int>>& edges, vector<vector<int>>& queries) {
        
    }
};
```
