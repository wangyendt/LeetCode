---
id: "3786"
slug: "total-sum-of-interaction-cost-in-tree-groups"
difficulty: "Hard"
category: "Algorithms"
tags: ["tree","depth-first-search","array"]
ac_rate: 54.72556024683339
likes: 8
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/total-sum-of-interaction-cost-in-tree-groups/"
leetcode_com_url: "https://leetcode.com/problems/total-sum-of-interaction-cost-in-tree-groups/"
---

# 3786. 树组的交互代价总和 / Total Sum of Interaction Cost in Tree Groups

## 中文题目

给你一个整数 `n` 和一棵包含 `n` 个节点、编号从 `0` 到 `n - 1` 的无向树。树由一个长度为 `n - 1` 的二维数组 `edges` 表示，其中 `edges[i] = [ui, vi]` 表示节点 `ui` 和 `vi` 之间存在一条无向边。

同时给定一个长度为 `n` 的整数数组 `group`，其中 `group[i]` 表示分配给节点 `i` 的组标签。

- 如果 `group[u] == group[v]`，则认为节点 `u` 和 `v` 属于同一组。
- **交互代价** 定义为节点 `u` 和 `v` 之间的唯一路径上的边数。

返回所有满足条件的 **无序** 节点对 `(u, v)` （其中 `u != v` 且 `group[u] == group[v]`）的交互代价之和。如果没有这样的节点对，返回 0。

**示例 1：**

**输入：** n = 3, edges = \[\[0,1\],\[1,2\]\], group = \[1,1,1\]

**输出：** 4

**解释：**

**![](https://assets.leetcode.com/uploads/2025/09/24/screenshot-2025-09-24-at-50538-pm.png)**

所有节点都属于组 1，节点对的交互代价如下：

- 节点 `(0, 1)`：1
- 节点 `(1, 2)`：1
- 节点 `(0, 2)`：2

因此，总交互代价为 `1 + 1 + 2 = 4`。

**示例 2：**

**输入：** n = 3, edges = \[\[0,1\],\[1,2\]\], group = \[3,2,3\]

**输出：** 2

**解释：**

- 节点 0 和节点 2 属于组 3，它们之间的交互代价为 2。
- 节点 1 属于不同的组，因此没有有效的节点对。

总交互代价为 2。

**示例 3：**

**输入：** n = 4, edges = \[\[0,1\],\[0,2\],\[0,3\]\], group = \[1,1,4,4\]

**输出：** 3

**解释：**

![](https://assets.leetcode.com/uploads/2025/09/24/screenshot-2025-09-24-at-51312-pm.png)

组内的节点对及其交互代价如下：

- 组 1：节点对 `(0, 1)` 的交互代价为 1。
- 组 4：节点对 `(2, 3)` 的交互代价为 2。

因此，总交互代价为 `1 + 2 = 3`。

**示例 4：**

**输入：** n = 2, edges = \[\[0,1\]\], group = \[9,8\]

**输出：** 0

**解释：**

所有节点属于不同组，没有有效的节点对，因此总交互代价为 0。

**提示：**

- `1 <= n <= 105`
- `edges.length == n - 1`
- `edges[i] = [ui, vi]`
- `0 <= ui, vi <= n - 1`
- `group.length == n`
- `1 <= group[i] <= 20`
- 输入保证 `edges` 表示一棵有效的树。

## English Statement

You are given an integer `n` and an undirected tree with `n` nodes numbered from 0 to `n - 1`. This is represented by a 2D array `edges` of length `n - 1`, where `edges[i] = [ui, vi]` indicates an undirected edge between nodes `ui` and `vi`.

You are also given an integer array `group` of length `n`, where `group[i]` denotes the group label assigned to node `i`.

- Two nodes `u` and `v` are considered part of the same group if `group[u] == group[v]`.
- The **interaction cost** between `u` and `v` is defined as the number of edges on the unique path connecting them in the tree.

Return an integer denoting the **sum** of interaction costs over all **unordered** pairs `(u, v)` with `u != v` such that `group[u] == group[v]`.

**Example 1:**

**Input:** n = 3, edges = \[\[0,1\],\[1,2\]\], group = \[1,1,1\]

**Output:** 4

**Explanation:**

**![](https://assets.leetcode.com/uploads/2025/09/24/screenshot-2025-09-24-at-50538-pm.png)**

All nodes belong to group 1. The interaction costs between the pairs of nodes are:

- Nodes `(0, 1)`: 1
- Nodes `(1, 2)`: 1
- Nodes `(0, 2)`: 2

Thus, the total interaction cost is `1 + 1 + 2 = 4`.

**Example 2:**

**Input:** n = 3, edges = \[\[0,1\],\[1,2\]\], group = \[3,2,3\]

**Output:** 2

**Explanation:**

- Nodes 0 and 2 belong to group 3. The interaction cost between this pair is 2.
- Node 1 belongs to a different group and forms no valid pair. Therefore, the total interaction cost is 2.

**Example 3:**

**Input:** n = 4, edges = \[\[0,1\],\[0,2\],\[0,3\]\], group = \[1,1,4,4\]

**Output:** 3

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/09/24/screenshot-2025-09-24-at-51312-pm.png)

Nodes belonging to the same groups and their interaction costs are:

- Group 1: Nodes `(0, 1)`: 1
- Group 4: Nodes `(2, 3)`: 2

Thus, the total interaction cost is `1 + 2 = 3`.

**Example 4:**

**Input:** n = 2, edges = \[\[0,1\]\], group = \[9,8\]

**Output:** 0

**Explanation:**

All nodes belong to different groups and there are no valid pairs. Therefore, the total interaction cost is 0.

**Constraints:**

- `1 <= n <= 105`
- `edges.length == n - 1`
- `edges[i] = [ui, vi]`
- `0 <= ui, vi <= n - 1`
- `group.length == n`
- `1 <= group[i] <= 20`
- The input is generated such that `edges` represents a valid tree.

## Hints

- Do a postorder DFS, count how many nodes of each group are in each subtree.
- For each edge, contribution = `subtree_count * (total_count - subtree_count)`.
- Sum these over all edges and groups.

## Similar Questions

- [树组的交互代价总和 II](https://leetcode.cn/problems/total-sum-of-interaction-cost-in-tree-groups-ii/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def interactionCosts(self, n: int, edges: List[List[int]], group: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long interactionCosts(int n, vector<vector<int>>& edges, vector<int>& group) {
        
    }
};
```
