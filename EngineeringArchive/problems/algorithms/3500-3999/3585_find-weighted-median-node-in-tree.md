---
id: "3585"
slug: "find-weighted-median-node-in-tree"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","tree","depth-first-search","array","binary-search","dynamic-programming"]
ac_rate: 44.45809026711698
likes: 5
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-weighted-median-node-in-tree/"
leetcode_com_url: "https://leetcode.com/problems/find-weighted-median-node-in-tree/"
---

# 3585. 树中找到带权中位节点 / Find Weighted Median Node in Tree

## 中文题目

给你一个整数 `n`，以及一棵 **无向带权** 树，根节点为节点 0，树中共有 `n` 个节点，编号从 `0` 到 `n - 1`。该树由一个长度为 `n - 1` 的二维数组 `edges` 表示，其中 `edges[i] = [ui, vi, wi]` 表示存在一条从节点 `ui` 到 `vi` 的边，权重为 `wi`。

**带权中位节点** 定义为从 `ui` 到 `vi` 路径上的 **第一个** 节点 `x`，使得从 `ui` 到 `x` 的边权之和 **大于等于** 该路径总权值和的一半。

给你一个二维整数数组 `queries`。对于每个 `queries[j] = [uj, vj]`，求出从 `uj` 到 `vj` 路径上的带权中位节点。

返回一个数组 `ans`，其中 `ans[j]` 表示查询 `queries[j]` 的带权中位节点编号。

**示例 1：**

**输入：** n = 2, edges = \[\[0,1,7\]\], queries = \[\[1,0\],\[0,1\]\]

**输出：** \[0,1\]

**解释：**

![](https://assets.leetcode.com/uploads/2025/05/26/screenshot-2025-05-26-at-193447.png)

| 查询 | 路径 | 边权 | 总路径权值和 | 一半 | 解释 | 答案 |
| --- | --- | --- | --- | --- | --- | --- |
| `[1, 0]` | `1 → 0` | `[7]` | 7 | 3.5 | 从 `1 → 0` 的权重和为 7 >= 3.5，中位节点是 0。 | 0 |
| `[0, 1]` | `0 → 1` | `[7]` | 7 | 3.5 | 从 `0 → 1` 的权重和为 7 >= 3.5，中位节点是 1。 | 1 |

**示例 2：**

**输入：** n = 3, edges = \[\[0,1,2\],\[2,0,4\]\], queries = \[\[0,1\],\[2,0\],\[1,2\]\]

**输出：** \[1,0,2\]

**解释：**

![](https://assets.leetcode.com/uploads/2025/05/26/screenshot-2025-05-26-at-193610.png)

| 查询 | 路径 | 边权 | 总路径权值和 | 一半 | 解释 | 答案 |
| --- | --- | --- | --- | --- | --- | --- |
| `[0, 1]` | `0 → 1` | `[2]` | 2 | 1 | 从 `0 → 1` 的权值和为 2 >= 1，中位节点是 1。 | 1 |
| `[2, 0]` | `2 → 0` | `[4]` | 4 | 2 | 从 `2 → 0` 的权值和为 4 >= 2，中位节点是 0。 | 0 |
| `[1, 2]` | `1 → 0 → 2` | `[2, 4]` | 6 | 3 | 从 `1 → 0 = 2 < 3`，<br> 从 `1 → 2 = 6 >= 3`，中位节点是 2。 | 2 |

**示例 3：**

**输入：** n = 5, edges = \[\[0,1,2\],\[0,2,5\],\[1,3,1\],\[2,4,3\]\], queries = \[\[3,4\],\[1,2\]\]

**输出：** \[2,2\]

**解释：**

![](https://assets.leetcode.com/uploads/2025/05/26/screenshot-2025-05-26-at-193857.png)

| 查询 | 路径 | 边权 | 总路径权值和 | 一半 | 解释 | 答案 |
| --- | --- | --- | --- | --- | --- | --- |
| `[3, 4]` | `3 → 1 → 0 → 2 → 4` | `[1, 2, 5, 3]` | 11 | 5.5 | 从 `3 → 1 = 1 < 5.5`，<br> 从 `3 → 0 = 3 < 5.5`，<br> 从 `3 → 2 = 8 >= 5.5`，中位节点是 2。 | 2 |
| `[1, 2]` | `1 → 0 → 2` | `[2, 5]` | 7 | 3.5 | 从 `1 → 0 = 2 < 3.5`，<br> 从 `1 → 2 = 7 >= 3.5`，中位节点是 2。 | 2 |

**提示:**

- `2 <= n <= 105`
- `edges.length == n - 1`
- `edges[i] == [ui, vi, wi]`
- `0 <= ui, vi < n`
- `1 <= wi <= 109`
- `1 <= queries.length <= 105`
- `queries[j] == [uj, vj]`
- `0 <= uj, vj < n`
- 输入保证 `edges` 表示一棵合法的树。

## English Statement

You are given an integer `n` and an **undirected, weighted** tree rooted at node 0 with `n` nodes numbered from 0 to `n - 1`. This is represented by a 2D array `edges` of length `n - 1`, where `edges[i] = [ui, vi, wi]` indicates an edge from node `ui` to `vi` with weight `wi`.

The **weighted median node** is defined as the **first** node `x` on the path from `ui` to `vi` such that the sum of edge weights from `ui` to `x` is **greater than or equal to half** of the total path weight.

You are given a 2D integer array `queries`. For each `queries[j] = [uj, vj]`, determine the weighted median node along the path from `uj` to `vj`.

Return an array `ans`, where `ans[j]` is the node index of the weighted median for `queries[j]`.

**Example 1:**

**Input:** n = 2, edges = \[\[0,1,7\]\], queries = \[\[1,0\],\[0,1\]\]

**Output:** \[0,1\]

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/05/26/screenshot-2025-05-26-at-193447.png)

| Query | Path | Edge<br> Weights | Total<br> Path<br> Weight | Half | Explanation | Answer |
| --- | --- | --- | --- | --- | --- | --- |
| `[1, 0]` | `1 → 0` | `[7]` | 7 | 3.5 | Sum from `1 → 0 = 7 >= 3.5`, median is node 0. | 0 |
| `[0, 1]` | `0 → 1` | `[7]` | 7 | 3.5 | Sum from `0 → 1 = 7 >= 3.5`, median is node 1. | 1 |

**Example 2:**

**Input:** n = 3, edges = \[\[0,1,2\],\[2,0,4\]\], queries = \[\[0,1\],\[2,0\],\[1,2\]\]

**Output:** \[1,0,2\]

**E****xplanation:**

![](https://assets.leetcode.com/uploads/2025/05/26/screenshot-2025-05-26-at-193610.png)

| Query | Path | Edge<br> Weights | Total<br> Path<br> Weight | Half | Explanation | Answer |
| --- | --- | --- | --- | --- | --- | --- |
| `[0, 1]` | `0 → 1` | `[2]` | 2 | 1 | Sum from `0 → 1 = 2 >= 1`, median is node 1. | 1 |
| `[2, 0]` | `2 → 0` | `[4]` | 4 | 2 | Sum from `2 → 0 = 4 >= 2`, median is node 0. | 0 |
| `[1, 2]` | `1 → 0 → 2` | `[2, 4]` | 6 | 3 | Sum from `1 → 0 = 2 < 3`.<br> Sum from `1 → 2 = 2 + 4 = 6 >= 3`, median is node 2. | 2 |

**Example 3:**

**Input:** n = 5, edges = \[\[0,1,2\],\[0,2,5\],\[1,3,1\],\[2,4,3\]\], queries = \[\[3,4\],\[1,2\]\]

**Output:** \[2,2\]

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/05/26/screenshot-2025-05-26-at-193857.png)

| Query | Path | Edge<br> Weights | Total<br> Path<br> Weight | Half | Explanation | Answer |
| --- | --- | --- | --- | --- | --- | --- |
| `[3, 4]` | `3 → 1 → 0 → 2 → 4` | `[1, 2, 5, 3]` | 11 | 5.5 | Sum from `3 → 1 = 1 < 5.5`.<br> Sum from `3 → 0 = 1 + 2 = 3 < 5.5`.<br> Sum from `3 → 2 = 1 + 2 + 5 = 8 >= 5.5`, median is node 2. | 2 |
| `[1, 2]` | `1 → 0 → 2` | `[2, 5]` | 7 | 3.5 | Sum from `1 → 0 = 2 < 3.5`.<br> Sum from `1 → 2 = 2 + 5 = 7 >= 3.5`, median is node 2. | 2 |

**Constraints:**

- `2 <= n <= 105`
- `edges.length == n - 1`
- `edges[i] == [ui, vi, wi]`
- `0 <= ui, vi < n`
- `1 <= wi <= 109`
- `1 <= queries.length <= 105`
- `queries[j] == [uj, vj]`
- `0 <= uj, vj < n`
- The input is generated such that `edges` represents a valid tree.

## Hints

- Use binary lifting and lowest common ancestor.
- Let the query nodes be `u` and `v`, with lowest common ancestor `l` and total path weight `tot`.
- If the median lies on the path from `u` up to `l`: find the first node where `2 * sum >= tot` (equivalently, the last where `2 * sum < tot` and move one node above).
- Otherwise, it lies on the path from `v` up to `l`: use the same `2 * sum >= tot` criterion as you climb.
- In both cases, binary lifting with sparse tables lets you jump by powers of two while tracking cumulative weights to locate the weighted median in O(log n)

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def findMedian(self, n: int, edges: List[List[int]], queries: List[List[int]]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> findMedian(int n, vector<vector<int>>& edges, vector<vector<int>>& queries) {
        
    }
};
```
