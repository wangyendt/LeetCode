---
id: "3515"
slug: "shortest-path-in-a-weighted-tree"
difficulty: "Hard"
category: "Algorithms"
tags: ["tree","depth-first-search","binary-indexed-tree","segment-tree","array"]
ac_rate: 52.07357859531773
likes: 14
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/shortest-path-in-a-weighted-tree/"
leetcode_com_url: "https://leetcode.com/problems/shortest-path-in-a-weighted-tree/"
---

# 3515. 带权树中的最短路径 / Shortest Path in a Weighted Tree

## 中文题目

给你一个整数 `n` 和一个以节点 1 为根的无向带权树，该树包含 `n` 个编号从 1 到 `n` 的节点。它由一个长度为 `n - 1` 的二维数组 `edges` 表示，其中 `edges[i] = [ui, vi, wi]` 表示一条从节点 `ui` 到 `vi` 的无向边，权重为 `wi`。

同时给你一个二维整数数组 `queries`，长度为 `q`，其中每个 `queries[i]` 为以下两种之一：

- `[1, u, v, w']` – **更新** 节点 `u` 和 `v` 之间边的权重为 `w'`，其中 `(u, v)` 保证是 `edges` 中存在的边。
- `[2, x]` – **计算** 从根节点 1 到节点 `x` 的 **最短** 路径距离。

返回一个整数数组 `answer`，其中 `answer[i]` 是对于第 `i` 个 `[2, x]` 查询，从节点 1 到 `x` 的**最短**路径距离。

**示例 1：**

**输入：** n = 2, edges = \[\[1,2,7\]\], queries = \[\[2,2\],\[1,1,2,4\],\[2,2\]\]

**输出：** \[7,4\]

**解释：**

![](https://pic.leetcode.cn/1744423814-SDrlUl-screenshot-2025-03-13-at-133524.png)

- 查询 `[2, 2]`：从根节点 1 到节点 2 的最短路径为 7。
- 操作 `[1, 1, 2, 4]`：边 `(1, 2)` 的权重从 7 变为 4。
- 查询 `[2, 2]`：从根节点 1 到节点 2 的最短路径为 4。

**示例 2：**

**输入：** n = 3, edges = \[\[1,2,2\],\[1,3,4\]\], queries = \[\[2,1\],\[2,3\],\[1,1,3,7\],\[2,2\],\[2,3\]\]

**输出：** \[0,4,2,7\]

**解释：**

![](https://pic.leetcode.cn/1744423824-zZqYvM-screenshot-2025-03-13-at-132247.png)

- 查询 `[2, 1]`：从根节点 1 到节点 1 的最短路径为 0。
- 查询 `[2, 3]`：从根节点 1 到节点 3 的最短路径为 4。
- 操作 `[1, 1, 3, 7]`：边 `(1, 3)` 的权重从 4 改为 7。
- 查询 `[2, 2]`：从根节点 1 到节点 2 的最短路径为 2。
- 查询 `[2, 3]`：从根节点 1 到节点 3 的最短路径为 7。

**示例 3：**

**输入：** n = 4, edges = \[\[1,2,2\],\[2,3,1\],\[3,4,5\]\], queries = \[\[2,4\],\[2,3\],\[1,2,3,3\],\[2,2\],\[2,3\]\]

**输出：** \[8,3,2,5\]

**解释：**

![](https://pic.leetcode.cn/1744423806-WSWbOq-screenshot-2025-03-13-at-133306.png)

- 查询 `[2, 4]`：从根节点 1 到节点 4 的最短路径包含边 `(1, 2)`、`(2, 3)` 和 `(3, 4)`，权重和为 `2 + 1 + 5 = 8`。
- 查询 `[2, 3]`：路径为 `(1, 2)` 和 `(2, 3)`，权重和为 `2 + 1 = 3`。
- 操作 `[1, 2, 3, 3]`：边 `(2, 3)` 的权重从 1 变为 3。
- 查询 `[2, 2]`：最短路径为 2。
- 查询 `[2, 3]`：路径权重变为 `2 + 3 = 5`。

**提示：**

- `1 <= n <= 105`
- `edges.length == n - 1`
- `edges[i] == [ui, vi, wi]`
- `1 <= ui, vi <= n`
- `1 <= wi <= 104`
- 输入保证 `edges` 构成一棵合法的树。
- `1 <= queries.length == q <= 105`
- `queries[i].length == 2` 或 `4`

  - `queries[i] == [1, u, v, w']`，或者
  - `queries[i] == [2, x]`
  - `1 <= u, v, x <= n`
  - `(u, v)` 一定是 `edges` 中的一条边。
  - `1 <= w' <= 104`

## English Statement

You are given an integer `n` and an undirected, weighted tree rooted at node 1 with `n` nodes numbered from 1 to `n`. This is represented by a 2D array `edges` of length `n - 1`, where `edges[i] = [ui, vi, wi]` indicates an undirected edge from node `ui` to `vi` with weight `wi`.

You are also given a 2D integer array `queries` of length `q`, where each `queries[i]` is either:

- `[1, u, v, w']` – **Update** the weight of the edge between nodes `u` and `v` to `w'`, where `(u, v)` is guaranteed to be an edge present in `edges`.
- `[2, x]` – **Compute** the **shortest** path distance from the root node 1 to node `x`.

Return an integer array `answer`, where `answer[i]` is the **shortest** path distance from node 1 to `x` for the `ith` query of `[2, x]`.

**Example 1:**

**Input:** n = 2, edges = \[\[1,2,7\]\], queries = \[\[2,2\],\[1,1,2,4\],\[2,2\]\]

**Output:** \[7,4\]

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/03/13/screenshot-2025-03-13-at-133524.png)

- Query `[2, 2]`: The shortest path from root node 1 to node 2 is 7.
- Query `[1, 1, 2, 4]`: The weight of edge `(1, 2)` changes from 7 to 4.
- Query `[2, 2]`: The shortest path from root node 1 to node 2 is 4.

**Example 2:**

**Input:** n = 3, edges = \[\[1,2,2\],\[1,3,4\]\], queries = \[\[2,1\],\[2,3\],\[1,1,3,7\],\[2,2\],\[2,3\]\]

**Output:** \[0,4,2,7\]

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/03/13/screenshot-2025-03-13-at-132247.png)

- Query `[2, 1]`: The shortest path from root node 1 to node 1 is 0.
- Query `[2, 3]`: The shortest path from root node 1 to node 3 is 4.
- Query `[1, 1, 3, 7]`: The weight of edge `(1, 3)` changes from 4 to 7.
- Query `[2, 2]`: The shortest path from root node 1 to node 2 is 2.
- Query `[2, 3]`: The shortest path from root node 1 to node 3 is 7.

**Example 3:**

**Input:** n = 4, edges = \[\[1,2,2\],\[2,3,1\],\[3,4,5\]\], queries = \[\[2,4\],\[2,3\],\[1,2,3,3\],\[2,2\],\[2,3\]\]

**Output:** \[8,3,2,5\]

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/03/13/screenshot-2025-03-13-at-133306.png)

- Query `[2, 4]`: The shortest path from root node 1 to node 4 consists of edges `(1, 2)`, `(2, 3)`, and `(3, 4)` with weights `2 + 1 + 5 = 8`.
- Query `[2, 3]`: The shortest path from root node 1 to node 3 consists of edges `(1, 2)` and `(2, 3)` with weights `2 + 1 = 3`.
- Query `[1, 2, 3, 3]`: The weight of edge `(2, 3)` changes from 1 to 3.
- Query `[2, 2]`: The shortest path from root node 1 to node 2 is 2.
- Query `[2, 3]`: The shortest path from root node 1 to node 3 consists of edges `(1, 2)` and `(2, 3)` with updated weights `2 + 3 = 5`.

**Constraints:**

- `1 <= n <= 105`
- `edges.length == n - 1`
- `edges[i] == [ui, vi, wi]`
- `1 <= ui, vi <= n`
- `1 <= wi <= 104`
- The input is generated such that `edges` represents a valid tree.
- `1 <= queries.length == q <= 105`
- `queries[i].length == 2` or `4`

  - `queries[i] == [1, u, v, w']` or,
  - `queries[i] == [2, x]`
  - `1 <= u, v, x <= n`
  - `(u, v)` is always an edge from `edges`.
  - `1 <= w' <= 104`

## Hints

- Use an Euler tour to flatten the tree into an array so each node’s subtree corresponds to a contiguous segment.
- Build a segment tree over this Euler tour to support efficient range updates and point queries.
- For an update query \[1, `u`, `v`, `w'`\], adjust the distance for all descendants by applying a delta update to the corresponding range in the flattened array.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def treeQueries(self, n: int, edges: List[List[int]], queries: List[List[int]]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> treeQueries(int n, vector<vector<int>>& edges, vector<vector<int>>& queries) {
        
    }
};
```
