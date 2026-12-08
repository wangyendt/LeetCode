---
id: "3820"
slug: "pythagorean-distance-nodes-in-a-tree"
difficulty: "Medium"
category: "Algorithms"
tags: ["tree","breadth-first-search"]
ac_rate: 61.65660998354361
likes: 8
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/pythagorean-distance-nodes-in-a-tree/"
leetcode_com_url: "https://leetcode.com/problems/pythagorean-distance-nodes-in-a-tree/"
---

# 3820. 树上的勾股距离节点 / Pythagorean Distance Nodes in a Tree

## 中文题目

给你一个整数 `n` 和一棵包含 `n` 个节点的无向树，节点编号从 0 到 `n - 1`。该树由一个长度为 `n - 1` 的二维数组 `edges` 表示，其中 `edges[i] = [ui, vi]` 表示 `ui` 和 `vi` 之间存在一条无向边。

另给你三个 **互不相同** 的目标节点 `x`、`y` 和 `z`。

对于树中的任意节点 `u`：

- 令 `dx` 为 `u` 到节点 `x` 的距离
- 令 `dy` 为 `u` 到节点 `y` 的距离
- 令 `dz` 为 `u` 到节点 `z` 的距离

如果这三个距离形成一个 **勾股数元组** ，则称节点 `u` 为 **特殊** 节点。

返回一个整数，表示树中特殊节点的数量。

**勾股数元组** 由三个整数 `a`、`b` 和 `c` 组成，当它们按 **升序** 排列时，满足 `a2 + b2 = c2`。

树中两个节点之间的 **距离** 是它们之间唯一路径上的边数。

**示例 1：**

**输入：** n = 4, edges = \[\[0,1\],\[0,2\],\[0,3\]\], x = 1, y = 2, z = 3

**输出：** 3

**解释：**

对于每个节点，我们计算它到节点 `x = 1`、`y = 2` 和 `z = 3` 的距离。

- 节点 0 的距离分别为 1, 1, 1。排序后，距离为 1, 1, 1，不满足勾股定理条件。
- 节点 1 的距离分别为 0, 2, 2。排序后，距离为 0, 2, 2。由于 `02 + 22 = 22`，节点 1 是特殊的。
- 节点 2 的距离分别为 2, 0, 2。排序后，距离为 0, 2, 2。由于 `02 + 22 = 22`，节点 2 是特殊的。
- 节点 3 的距离分别为 2, 2, 0。排序后，距离为 0, 2, 2。这也满足勾股定理条件。

因此，节点 1、2 和 3 是特殊节点，答案为 3。

**示例 2：**

**输入：** n = 4, edges = \[\[0,1\],\[1,2\],\[2,3\]\], x = 0, y = 3, z = 2

**输出：** 0

**解释：**

对于每个节点，我们计算它到节点 `x = 0`、`y = 3` 和 `z = 2` 的距离。

- 节点 0 的距离为 0, 3, 2。排序后，距离为 0, 2, 3，不满足勾股定理条件。
- 节点 1 的距离为 1, 2, 1。排序后，距离为 1, 1, 2，不满足勾股定理条件。
- 节点 2 的距离为 2, 1, 0。排序后，距离为 0, 1, 2，不满足勾股定理条件。
- 节点 3 的距离为 3, 0, 1. 排序后，距离为 0, 1, 3，不满足勾股定理条件。

没有节点满足勾股定理条件。因此，答案为 0。

**示例 3：**

**输入：** n = 4, edges = \[\[0,1\],\[1,2\],\[1,3\]\], x = 1, y = 3, z = 0

**输出：** 1

**解释：**

对于每个节点，我们计算它到节点 `x = 1`、`y = 3` 和 `z = 0` 的距离。

- 节点 0 的距离为 1, 2, 0。排序后，距离为 0, 1, 2，不满足勾股定理条件。
- 节点 1 的距离为 0, 1, 1。排序后，距离为 0, 1, 1。由于 `02 + 12 = 12`，节点 1 是特殊的。
- 节点 2 的距离为 1, 2, 2。排序后，距离为 1, 2, 2，不满足勾股定理条件。
- 节点 3 的距离为 1, 0, 2。排序后，距离为 0, 1, 2，不满足勾股定理条件。

因此，答案为 1。

**提示：**

- `4 <= n <= 105`
- `edges.length == n - 1`
- `edges[i] = [ui, vi]`
- `0 <= ui, vi, x, y, z <= n - 1`
- `x`, `y` 和 `z` **互不相同**。
- 输入生成的 `edges` 表示一棵有效的树。

## English Statement

You are given an integer `n` and an undirected tree with `n` nodes numbered from 0 to `n - 1`. The tree is represented by a 2D array `edges` of length `n - 1`, where `edges[i] = [ui, vi]` indicates an undirected edge between `ui` and `vi`.

You are also given three **distinct** target nodes `x`, `y`, and `z`.

For any node `u` in the tree:

- Let `dx` be the distance from `u` to node `x`
- Let `dy` be the distance from `u` to node `y`
- Let `dz` be the distance from `u` to node `z`

The node `u` is called **special** if the three distances form a **Pythagorean Triplet**.

Return an integer denoting the number of special nodes in the tree.

A **Pythagorean triplet** consists of three integers `a`, `b`, and `c` which, when sorted in **ascending** order, satisfy `a2 + b2 = c2`.

The **distance** between two nodes in a tree is the number of edges on the unique path between them.

**Example 1:**

**Input:** n = 4, edges = \[\[0,1\],\[0,2\],\[0,3\]\], x = 1, y = 2, z = 3

**Output:** 3

**Explanation:**

For each node, we compute its distances to nodes `x = 1`, `y = 2`, and `z = 3`.

- Node 0 has distances 1, 1, and 1. After sorting, the distances are 1, 1, and 1, which do not satisfy the Pythagorean condition.
- Node 1 has distances 0, 2, and 2. After sorting, the distances are 0, 2, and 2. Since `02 + 22 = 22`, node 1 is special.
- Node 2 has distances 2, 0, and 2. After sorting, the distances are 0, 2, and 2. Since `02 + 22 = 22`, node 2 is special.
- Node 3 has distances 2, 2, and 0. After sorting, the distances are 0, 2, and 2. This also satisfies the Pythagorean condition.

Therefore, nodes 1, 2, and 3 are special, and the answer is 3.

**Example 2:**

**Input:** n = 4, edges = \[\[0,1\],\[1,2\],\[2,3\]\], x = 0, y = 3, z = 2

**Output:** 0

**Explanation:**

For each node, we compute its distances to nodes `x = 0`, `y = 3`, and `z = 2`.

- Node 0 has distances 0, 3, and 2. After sorting, the distances are 0, 2, and 3, which do not satisfy the Pythagorean condition.
- Node 1 has distances 1, 2, and 1. After sorting, the distances are 1, 1, and 2, which do not satisfy the Pythagorean condition.
- Node 2 has distances 2, 1, and 0. After sorting, the distances are 0, 1, and 2, which do not satisfy the Pythagorean condition.
- Node 3 has distances 3, 0, and 1. After sorting, the distances are 0, 1, and 3, which do not satisfy the Pythagorean condition.

No node satisfies the Pythagorean condition. Therefore, the answer is 0.

**Example 3:**

**Input:** n = 4, edges = \[\[0,1\],\[1,2\],\[1,3\]\], x = 1, y = 3, z = 0

**Output:** 1

**Explanation:**

For each node, we compute its distances to nodes `x = 1`, `y = 3`, and `z = 0`.

- Node 0 has distances 1, 2, and 0. After sorting, the distances are 0, 1, and 2, which do not satisfy the Pythagorean condition.
- Node 1 has distances 0, 1, and 1. After sorting, the distances are 0, 1, and 1. Since `02 + 12 = 12`, node 1 is special.
- Node 2 has distances 1, 2, and 2. After sorting, the distances are 1, 2, and 2, which do not satisfy the Pythagorean condition.
- Node 3 has distances 1, 0, and 2. After sorting, the distances are 0, 1, and 2, which do not satisfy the Pythagorean condition.

Therefore, the answer is 1.

**Constraints:**

- `4 <= n <= 105`
- `edges.length == n - 1`
- `edges[i] = [ui, vi]`
- `0 <= ui, vi, x, y, z <= n - 1`
- `x`, `y`, and `z` are pairwise **distinct**.
- The input is generated such that `edges` represent a valid tree.

## Hints

- Run a breadth-first search independently from `x`, `y`, and `z`. This gives you three distance arrays with full coverage.
- For each node, collect its three distances, sort them, and evaluate the Pythagorean condition on the sorted value.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def specialNodes(self, n: int, edges: List[List[int]], x: int, y: int, z: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int specialNodes(int n, vector<vector<int>>& edges, int x, int y, int z) {
        
    }
};
```
