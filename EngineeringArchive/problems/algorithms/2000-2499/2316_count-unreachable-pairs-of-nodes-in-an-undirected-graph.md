---
id: "2316"
slug: "count-unreachable-pairs-of-nodes-in-an-undirected-graph"
difficulty: "Medium"
category: "Algorithms"
tags: ["depth-first-search","breadth-first-search","union-find","graph"]
ac_rate: 49.82730486809899
likes: 162
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/count-unreachable-pairs-of-nodes-in-an-undirected-graph/"
leetcode_com_url: "https://leetcode.com/problems/count-unreachable-pairs-of-nodes-in-an-undirected-graph/"
---

# 2316. 统计无向图中无法互相到达点对数 / Count Unreachable Pairs of Nodes in an Undirected Graph

## 中文题目

给你一个整数 `n` ，表示一张 **无向图** 中有 `n` 个节点，编号为 `0` 到 `n - 1` 。同时给你一个二维整数数组 `edges` ，其中 `edges[i] = [ai, bi]` 表示节点 `ai` 和 `bi` 之间有一条 **无向** 边。

请你返回 **无法互相到达** 的不同 **点对数目** 。

**示例 1：**

![](https://assets.leetcode.com/uploads/2022/05/05/tc-3.png)

```
输入：n = 3, edges = [[0,1],[0,2],[1,2]]
输出：0
解释：所有点都能互相到达，意味着没有点对无法互相到达，所以我们返回 0 。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2022/05/05/tc-2.png)

```
输入：n = 7, edges = [[0,2],[0,5],[2,4],[1,6],[5,4]]
输出：14
解释：总共有 14 个点对互相无法到达：
[[0,1],[0,3],[0,6],[1,2],[1,3],[1,4],[1,5],[2,3],[2,6],[3,4],[3,5],[3,6],[4,6],[5,6]]
所以我们返回 14 。
```

**提示：**

- `1 <= n <= 105`
- `0 <= edges.length <= 2 * 105`
- `edges[i].length == 2`
- `0 <= ai, bi < n`
- `ai != bi`
- 不会有重复边。

## English Statement

You are given an integer `n`. There is an **undirected** graph with `n` nodes, numbered from `0` to `n - 1`. You are given a 2D integer array `edges` where `edges[i] = [ai, bi]` denotes that there exists an **undirected** edge connecting nodes `ai` and `bi`.

Return *the **number of pairs** of different nodes that are **unreachable** from each other*.

**Example 1:**

![](https://assets.leetcode.com/uploads/2022/05/05/tc-3.png)

```
Input: n = 3, edges = [[0,1],[0,2],[1,2]]
Output: 0
Explanation: There are no pairs of nodes that are unreachable from each other. Therefore, we return 0.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2022/05/05/tc-2.png)

```
Input: n = 7, edges = [[0,2],[0,5],[2,4],[1,6],[5,4]]
Output: 14
Explanation: There are 14 pairs of nodes that are unreachable from each other:
[[0,1],[0,3],[0,6],[1,2],[1,3],[1,4],[1,5],[2,3],[2,6],[3,4],[3,5],[3,6],[4,6],[5,6]].
Therefore, we return 14.
```

**Constraints:**

- `1 <= n <= 105`
- `0 <= edges.length <= 2 * 105`
- `edges[i].length == 2`
- `0 <= ai, bi < n`
- `ai != bi`
- There are no repeated edges.

## Hints

- Find the connected components of the graph. To find connected components, you can use Union Find (Disjoint Sets), BFS, or DFS.
- For a node u, the number of nodes that are unreachable from u is the number of nodes that are not in the same connected component as u.
- The number of unreachable nodes from node u will be the same for the number of nodes that are unreachable from node v if nodes u and v belong to the same connected component.

## Similar Questions

- [岛屿数量](https://leetcode.cn/problems/number-of-islands/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def countPairs(self, n: int, edges: list[list[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long countPairs(int n, vector<vector<int>>& edges) {
        
    }
};
```
