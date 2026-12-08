---
id: "3910"
slug: "count-connected-subgraphs-with-even-node-sum"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","depth-first-search","breadth-first-search","union-find","graph","array","enumeration"]
ac_rate: 65.6891495601173
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-connected-subgraphs-with-even-node-sum/"
leetcode_com_url: "https://leetcode.com/problems/count-connected-subgraphs-with-even-node-sum/"
---

# 3910. 统计节点和为偶数的连通子图 / Count Connected Subgraphs with Even Node Sum

## 中文题目

给你一个无向图，有 `n` 个节点，编号从 0 到 `n - 1`。节点 `i` 的 **值** 为 `nums[i]`，可以是 0 或 1。图的边由一个二维数组 `edges` 给出，其中 `edges[i] = [ui, vi]` 表示节点 `ui` 和节点 `vi` 之间的一条边。

对于图中节点的 **非空子集** `s`，我们考虑由 `s` 生成的 **诱导子图** 如下：

- 我们只保留 `s` 中的节点。
- 我们只保留两个端点都在 `s` 中的边。

返回一个整数，表示图中满足以下条件的节点的 **非空** 子集 `s` 的数量：

- `s` 的 **诱导子图** 是 **连通的**。
- `s` 中节点 **值** 的 **总和** 是 **偶数**。

**示例 1：**

**输入：** nums = \[1,0,1\], edges = \[\[0,1\],\[1,2\]\]

**输出：** 2

**解释：**

| `s` | 是否连通？ | 节点值总和 | 和是否为偶数？ |
| --- | --- | --- | --- |
| `[0]` | 是 | 1 | 否 |
| `[1]` | 是 | 0 | 是 |
| `[2]` | 是 | 1 | 否 |
| `[0,1]` | 是 | 1 | 否 |
| `[0,2]` | 否，节点 0 和节点 2 不连通。 | 2 | 否 |
| `[1,2]` | 是 | 1 | 否 |
| `[0,1,2]` | 是 | 2 | 是 |

**示例 2：**

**输入：** nums = \[1\], edges = \[\]

**输出：** 0

**解释：**

| `s` | 是否连通？ | 节点值总和 | 和是否为偶数？ |
| --- | --- | --- | --- |
| `[0]` | 是 | 1 | 否 |

**提示：**

- `1 <= n == nums.length <= 13`
- `nums[i]` 是 0 或 1。
- `0 <= edges.length <= n * (n - 1) / 2`
- `edges[i] = [ui, vi]`
- `0 <= ui < vi < n`
- 所有边都是 **互不相同** 的。

## English Statement

You are given an undirected graph with `n` nodes labeled from 0 to `n - 1`. Node `i` has a **value** of `nums[i]`, which is either 0 or 1. The edges of the graph are given by a 2D array `edges` where `edges[i] = [ui, vi]` represents an edge between node `ui` and node `vi`.

For a **non-empty subset** `s` of nodes in the graph, we consider the **induced subgraph** of `s` generated as follows:

- We keep only the nodes in `s`.
- We keep only the edges whose two endpoints are both in `s`.

Return an integer representing the number of **non-empty** subsets `s` of nodes in the graph such that:

- The **induced subgraph** of `s` is **connected**.
- The **sum** of node **values** in `s` is **even**.

**Example 1:**

**Input:** nums = \[1,0,1\], edges = \[\[0,1\],\[1,2\]\]

**Output:** 2

**Explanation:**

| `s` | connected? | sum of node values | counted? |
| --- | --- | --- | --- |
| `[0]` | Yes | 1 | No |
| `[1]` | Yes | 0 | Yes |
| `[2]` | Yes | 1 | No |
| `[0,1]` | Yes | 1 | No |
| `[0,2]` | No, node 0 and node 2 are disconnected. | 2 | No |
| `[1,2]` | Yes | 1 | No |
| `[0,1,2]` | Yes | 2 | Yes |

**Example 2:**

**Input:** nums = \[1\], edges = \[\]

**Output:** 0

**Explanation:**

| `s` | connected? | sum of node values | counted? |
| --- | --- | --- | --- |
| `[0]` | Yes | 1 | No |

**Constraints:**

- `1 <= n == nums.length <= 13`
- `nums[i]` is 0 or 1.
- `0 <= edges.length <= n * (n - 1) / 2`
- `edges[i] = [ui, vi]`
- `0 <= ui < vi < n`
- All edges are **distinct**.

## Hints

- Enumerate all subsets with bitmasks
- For each subset, check whether the induced subgraph is connected using `DFS` or `BFS`
- Keep track of the parity of the sum of `nums` in the subset
- Count the subset only if it is connected and the sum is even
- Since `n <= 13`, a brute-force bitmask solution is feasible

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def evenSumSubgraphs(self, nums: list[int], edges: list[list[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int evenSumSubgraphs(vector<int>& nums, vector<vector<int>>& edges) {
        
    }
};
```
