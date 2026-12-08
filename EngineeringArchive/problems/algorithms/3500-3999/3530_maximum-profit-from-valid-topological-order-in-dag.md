---
id: "3530"
slug: "maximum-profit-from-valid-topological-order-in-dag"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","graph","topological-sort","array","dynamic-programming","bitmask"]
ac_rate: 43.693693693693696
likes: 7
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-profit-from-valid-topological-order-in-dag/"
leetcode_com_url: "https://leetcode.com/problems/maximum-profit-from-valid-topological-order-in-dag/"
---

# 3530. 有向无环图中合法拓扑排序的最大利润 / Maximum Profit from Valid Topological Order in DAG

## 中文题目

给你一个由 `n` 个节点组成的**有向无环图（DAG）**，节点编号从 `0` 到 `n - 1`，通过二维数组 `edges` 表示，其中 `edges[i] = [ui, vi]` 表示一条从节点 `ui` 指向节点 `vi` 的有向边。每个节点都有一个对应的 **得分** ，由数组 `score` 给出，其中 `score[i]` 表示节点 `i` 的得分。

你需要以 **有效的拓扑排序** 顺序处理这些节点。每个节点在处理顺序中被分配一个编号从 **1** 开始的位置。

将每个节点的得分乘以其在拓扑排序中的位置，然后求和，得到的值称为 **利润**。

请返回在所有合法拓扑排序中可获得的 **最大利润** 。

**拓扑排序** 是一个对 DAG 中所有节点的线性排序，使得每条有向边 `u → v` 中，节点 `u` 都出现在 `v` 之前。

**示例 1：**

**输入：** n = 2, edges = \[\[0,1\]\], score = \[2,3\]

**输出：** 8

**解释：**

![](https://pic.leetcode.cn/1745660258-BXXGjv-screenshot-2025-03-11-at-021131.png)

节点 1 依赖于节点 0，因此一个合法顺序是 `[0, 1]`。

| 节点 | 处理顺序 | 得分 | 乘数 | 利润计算 |
| --- | --- | --- | --- | --- |
| 0 | 第 1 个 | 2 | 1 | 2 × 1 = 2 |
| 1 | 第 2 个 | 3 | 2 | 3 × 2 = 6 |

所有合法拓扑排序中可获得的最大总利润是 `2 + 6 = 8`。

**示例 2：**

**输入：** n = 3, edges = \[\[0,1\],\[0,2\]\], score = \[1,6,3\]

**输出：** 25

**解释：**

![](https://pic.leetcode.cn/1745660268-mJrEKY-screenshot-2025-03-11-at-023558.png)

节点 1 和 2 都依赖于节点 0，因此最优的合法顺序是 `[0, 2, 1]`。

| 节点 | 处理顺序 | 得分 | 乘数 | 利润计算 |
| --- | --- | --- | --- | --- |
| 0 | 第 1 个 | 1 | 1 | 1 × 1 = 1 |
| 2 | 第 2 个 | 3 | 2 | 3 × 2 = 6 |
| 1 | 第 3 个 | 6 | 3 | 6 × 3 = 18 |

所有合法拓扑排序中可获得的最大总利润是 `1 + 6 + 18 = 25`。

**提示：**

- `1 <= n == score.length <= 22`
- `1 <= score[i] <= 105`
- `0 <= edges.length <= n * (n - 1) / 2`
- `edges[i] == [ui, vi]` 表示一条从 `ui` 到 `vi` 的有向边。
- `0 <= ui, vi < n`
- `ui != vi`
- 输入图 **保证** 是一个 **DAG**。
- 不存在重复的边。

## English Statement

You are given a **Directed Acyclic Graph (DAG)** with `n` nodes labeled from `0` to `n - 1`, represented by a 2D array `edges`, where `edges[i] = [ui, vi]` indicates a directed edge from node `ui` to `vi`. Each node has an associated **score** given in an array `score`, where `score[i]` represents the score of node `i`.

You must process the nodes in a **valid topological order**. Each node is assigned a **1-based position** in the processing order.

The **profit** is calculated by summing up the product of each node's score and its position in the ordering.

Return the **maximum** possible profit achievable with an optimal topological order.

A **topological order** of a DAG is a linear ordering of its nodes such that for every directed edge `u → v`, node `u` comes before `v` in the ordering.

**Example 1:**

**Input:** n = 2, edges = \[\[0,1\]\], score = \[2,3\]

**Output:** 8

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/03/10/screenshot-2025-03-11-at-021131.png)

Node 1 depends on node 0, so a valid order is `[0, 1]`.

| Node | Processing Order | Score | Multiplier | Profit Calculation |
| --- | --- | --- | --- | --- |
| 0 | 1st | 2 | 1 | 2 × 1 = 2 |
| 1 | 2nd | 3 | 2 | 3 × 2 = 6 |

The maximum total profit achievable over all valid topological orders is `2 + 6 = 8`.

**Example 2:**

**Input:** n = 3, edges = \[\[0,1\],\[0,2\]\], score = \[1,6,3\]

**Output:** 25

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/03/10/screenshot-2025-03-11-at-023558.png)

Nodes 1 and 2 depend on node 0, so the most optimal valid order is `[0, 2, 1]`.

| Node | Processing Order | Score | Multiplier | Profit Calculation |
| --- | --- | --- | --- | --- |
| 0 | 1st | 1 | 1 | 1 × 1 = 1 |
| 2 | 2nd | 3 | 2 | 3 × 2 = 6 |
| 1 | 3rd | 6 | 3 | 6 × 3 = 18 |

The maximum total profit achievable over all valid topological orders is `1 + 6 + 18 = 25`.

**Constraints:**

- `1 <= n == score.length <= 22`
- `1 <= score[i] <= 105`
- `0 <= edges.length <= n * (n - 1) / 2`
- `edges[i] == [ui, vi]` denotes a directed edge from `ui` to `vi`.
- `0 <= ui, vi < n`
- `ui != vi`
- The input graph is **guaranteed** to be a **DAG**.
- There are no duplicate edges.

## Hints

- Use bitmask dynamic programming.
- States are `mask` = (bits such that if a bit is set, it means the corresponding node is removed).
- Try maintaining the `degrees` across function calls.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxProfit(int n, vector<vector<int>>& edges, vector<int>& score) {
        
    }
};
```
