---
id: "4108"
slug: "minimum-cost-to-make-red-nodes-connected"
difficulty: "Medium"
category: "Algorithms"
tags: ["tree","depth-first-search","string","dynamic-programming"]
ac_rate: 59.497206703910614
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-cost-to-make-red-nodes-connected/"
leetcode_com_url: "https://leetcode.com/problems/minimum-cost-to-make-red-nodes-connected/"
---

# 4108. 使红色节点连通的最小代价 / Minimum Cost to Make Red Nodes Connected

## 中文题目

给你一个整数 `n`，表示一棵有 `n` 个节点的树，节点编号从 0 到 `n - 1`，并且树以节点 0 为 **根节点**。这棵树由一个长度为 `n - 1` 的二维数组 `edges` 表示，其中 `edges[i] = [ui, vi]` 表示节点 `ui` 和 `vi` 之间存在一条 **无向** 边。

另给你一个长度为 `n` 的字符串 `colors`，其中 `colors[i]` 表示节点 `i` 的颜色：`'R'` 表示红色，`'B'` 表示蓝色。

你可以 **翻转** 任意节点的颜色：从 `'R'` 变为 `'B'`，或从 `'B'` 变为 `'R'`。翻转节点 `u` 的代价等于以节点 `u` 为根的子树的大小。

你的目标是通过翻转颜色，使所有 **红色** 节点在树中形成 **一个****连通分量** 。蓝色节点可以不连通。没有红色节点的配置也视为有效。

返回实现这一目标所需的 **最小总代价** 。

**示例 1：**

**输入：** n = 3, colors = "RBR", edges = \[\[0,1\],\[1,2\]\]

**输出：** 1

**解释：**

![](https://assets.leetcode.com/uploads/2026/07/10/screenshot-2026-07-11-at-33714am.png)

- 有两个红色节点（0 和 2），它们彼此不连通。
- 可以将节点 2 从 `'R'`（红色）翻转为 `'B'`（蓝色）。节点 2 的子树大小为 1，因此代价为 1。
- 翻转后，只有节点 0 仍为红色，恰好形成一个红色连通分量。

**示例 2：**

**输入：** n = 3, colors = "RBR", edges = \[\[0,1\],\[0,2\]\]

**输出：** 0

**解释：**

![](https://assets.leetcode.com/uploads/2026/07/10/screenshot-2026-07-11-at-33754am.png)

- 有两个红色节点（0 和 2），它们已经彼此连通。
- 所有红色节点已经形成一个连通分量，因此无须翻转。最小总代价为 0。

**示例 3：**

**输入：** n = 4, colors = "BRRR", edges = \[\[0,1\],\[0,2\],\[0,3\]\]

**输出：** 2

**解释：**​​​​​​​

![](https://assets.leetcode.com/uploads/2026/07/10/screenshot-2026-07-11-at-33832am.png)

- 有三个红色节点（1、2 和 3），它们彼此不连通。
- 这三个红色节点都是叶节点，且互不连通。
- 为了得到一个红色连通分量，保留一个红色叶节点，并将另外两个翻转为蓝色。
- 每个叶节点的子树大小均为 1，因此翻转其中任意两个的总代价为 2。

**示例 4：**

**输入：** n = 3, colors = "BBB", edges = \[\[0,1\],\[1,2\]\]

**输出：** 0

**解释：**

**​​​​​​​**![](https://assets.leetcode.com/uploads/2026/07/10/screenshot-2026-07-11-at-33900am.png)

- 所有节点均为蓝色，因此没有红色节点。
- 空的红色节点集合也视为一个连通分量，因此当前状态已经有效，代价为 0。

**提示：**​​​​​​​

- `1 <= n <= 105`
- `n == colors.length`
- `colors[i]` 为 `'R'` 或 `'B'`。
- `edges.length == n - 1`
- `edges[i] = [ui, vi]`
- `0 <= ui, vi <= n - 1`
- 输入保证 `edges` 表示一棵有效的树。

## English Statement

You are given an integer `n` representing a tree with `n` nodes, where the nodes are numbered from 0 to `n - 1` and the tree is **rooted** at node 0. The tree is represented by a 2D array `edges` of length `n - 1`, where `edges[i] = [ui, vi]` indicates an **undirected** edge between nodes `ui` and `vi`.

You are also given a string `colors` of length `n`, where `colors[i]` represents the color of node `i`: `'R'` if it is Red, or `'B'` if it is Blue.

You may **flip** the color of any node: from `'R'` to `'B'`, or from `'B'` to `'R'`. Flipping node `u` incurs a cost equal to the size of the subtree of node `u`.

Your goal is to perform flips so the **Red** nodes form a **single** **connected** **component** in the tree. Blue nodes may be disconnected. A configuration with no Red nodes is also considered valid.

Return the **minimum total cost** required to achieve this.

**Example 1:**

**Input:** n = 3, colors = "RBR", edges = \[\[0,1\],\[1,2\]\]

**Output:** 1

**Explanation:**

![](https://assets.leetcode.com/uploads/2026/07/10/screenshot-2026-07-11-at-33714am.png)

- There are two Red nodes (0 and 2) that are not connected to each other.
- We can flip node 2 from `'R'` (Red) to `'B'` (Blue). The subtree size of node 2 is 1, so the cost is 1.
- After this flip only node 0 remains Red, forming exactly one connected Red component.

**Example 2:**

**Input:** n = 3, colors = "RBR", edges = \[\[0,1\],\[0,2\]\]

**Output:** 0

**Explanation:**​​​​​​​

![](https://assets.leetcode.com/uploads/2026/07/10/screenshot-2026-07-11-at-33754am.png)

- There are two Red nodes (0 and 2) that are already connected to each other.
- No flips are needed since all Red nodes already form a single connected group. Thus, the minimum total cost is 0.

**Example 3:**

**Input:** n = 4, colors = "BRRR", edges = \[\[0,1\],\[0,2\],\[0,3\]\]

**Output:** 2

**Explanation:**​​​​​​​

![](https://assets.leetcode.com/uploads/2026/07/10/screenshot-2026-07-11-at-33832am.png)

- There are three Red nodes (1, 2 and 3), which are not connected to each other.
- All three Red nodes are leaves and are disconnected from one another.
- To obtain a single Red group, we keep one Red leaf and flip the other two to Blue.
- Each leaf subtree size is 1, so flipping any two costs 2.

**Example 4:**

**Input:** n = 3, colors = "BBB", edges = \[\[0,1\],\[1,2\]\]

**Output:** 0

**Explanation:**

**​​​​​​​**![](https://assets.leetcode.com/uploads/2026/07/10/screenshot-2026-07-11-at-33900am.png)

- All nodes are Blue, so there are no Red nodes.
- An empty Red group is considered a single connected group, so this state is already valid. Thus, the cost is 0.

**Constraints:**​​​​​​​

- `1 <= n <= 105`
- `n == colors.length`
- `colors[i]` is either `'R'` or `'B'`.
- `edges.length == n - 1`
- `edges[i] = [ui, vi]`
- `0 <= ui, vi <= n - 1`
- The input is generated such that `edges` represents a valid tree.

## Hints

- Compute every subtree size. First consider making every node Blue; this costs the sum of the subtree sizes of all initially Red nodes.
- Relative to this all-Blue configuration, making node `u` Red saves `size[u]` if it was initially Red, and costs `size[u]` if it was initially Blue. Assign these nodes weights `size[u]` and `-size[u]`, respectively.
- You now need a connected set with maximum total weight. Every non-empty connected set has a unique node closest to the root. If that node is `u`, any selected nodes in a child subtree must connect through that child.
- Let `dp[u]` be the maximum weight of a connected set contained in the subtree of `u` and containing `u`. Then `dp[u] = weight[u] + sum(max(0, dp[v]))` over its children. Subtract the largest `dp[u]`, or 0 for an empty set, from the all-Blue cost. Use 64-bit integers.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minCost(self, n: int, colors: str, edges: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long minCost(int n, string colors, vector<vector<int>>& edges) {
        
    }
};
```
