---
id: "3544"
slug: "subtree-inversion-sum"
difficulty: "Hard"
category: "Algorithms"
tags: ["tree","depth-first-search","array","dynamic-programming"]
ac_rate: 49.00837373292199
likes: 6
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/subtree-inversion-sum/"
leetcode_com_url: "https://leetcode.com/problems/subtree-inversion-sum/"
---

# 3544. 子树反转和 / Subtree Inversion Sum

## 中文题目

给你一棵以节点 `0` 为根节点包含 `n` 个节点的无向树，节点编号从 0 到 `n - 1`。该树由长度为 `n - 1` 的二维整数数组 `edges` 表示，其中 `edges[i] = [ui, vi]` 表示节点 `ui` 和 `vi` 之间有一条边。

同时给你一个整数 `k` 和长度为 `n` 的整数数组 `nums`，其中 `nums[i]` 表示节点 `i` 的值。

你可以对部分节点执行 **反转操作** ，该操作需满足以下条件：

- **子树反转操作：**

  - 当你反转一个节点时，以该节点为根的 子树 中所有节点的值都乘以 -1。
- **反转之间的距离限制：**

  - 你只能在一个节点与其他已反转节点“足够远”的情况下反转它。
  - 具体而言，如果你反转两个节点 `a` 和 `b`，并且其中一个是另一个的祖先（即 `LCA(a, b) = a` 或 `LCA(a, b) = b`），那么它们之间的距离（它们之间路径上的边数）必须至少为 `k`。

返回应用 **反转操作** 后树上节点值的 **最大** 可能 **总和** 。

在一棵有根树中，某个节点 `v` 的子树是指所有路径到根节点包含 `v` 的节点集合。

**示例 1：**

**输入:** edges = \[\[0,1\],\[0,2\],\[1,3\],\[1,4\],\[2,5\],\[2,6\]\], nums = \[4,-8,-6,3,7,-2,5\], k = 2

**输出:** 27

**解释:**

![](https://pic.leetcode.cn/1746839116-jjqxSJ-tree1-3.jpg)

- 对节点 0、3、4 和 6 执行反转操作。
- 最终的 `nums` 数组为 `[-4, 8, 6, 3, 7, 2, 5]`，总和为 27。

**示例 2：**

**输入:** edges = \[\[0,1\],\[1,2\],\[2,3\],\[3,4\]\], nums = \[-1,3,-2,4,-5\], k = 2

**输出:** 9

**解释:**

![](https://pic.leetcode.cn/1746839116-ClbwfM-tree2-1.jpg)

- 对节点 4 执行反转操作。
- 最终的 `nums` 数组变为 `[-1, 3, -2, 4, 5]`，总和为 9。

**示例 3：**

**输入:** edges = \[\[0,1\],\[0,2\]\], nums = \[0,-1,-2\], k = 3

**输出:** 3

**解释:**

对节点 1 和 2 执行反转操作。

**提示:**

- `2 <= n <= 5 * 104`
- `edges.length == n - 1`
- `edges[i] = [ui, vi]`
- `0 <= ui, vi < n`
- `nums.length == n`
- `-5 * 104 <= nums[i] <= 5 * 104`
- `1 <= k <= 50`
- 输入保证 `edges` 表示的是一棵合法的树。

## English Statement

You are given an undirected tree rooted at node `0`, with `n` nodes numbered from 0 to `n - 1`. The tree is represented by a 2D integer array `edges` of length `n - 1`, where `edges[i] = [ui, vi]` indicates an edge between nodes `ui` and `vi`.

You are also given an integer array `nums` of length `n`, where `nums[i]` represents the value at node `i`, and an integer `k`.

You may perform **inversion operations** on a subset of nodes subject to the following rules:

- **Subtree Inversion Operation:**

  - When you invert a node, every value in the subtree rooted at that node is multiplied by -1.
- **Distance Constraint on Inversions:**

  - You may only invert a node if it is "sufficiently far" from any other inverted node.
  - Specifically, if you invert two nodes `a` and `b` such that one is an ancestor of the other (i.e., if `LCA(a, b) = a` or `LCA(a, b) = b`), then the distance (the number of edges on the unique path between them) must be at least `k`.

Return the **maximum** possible **sum** of the tree's node values after applying **inversion operations**.

**Example 1:**

**Input:** edges = \[\[0,1\],\[0,2\],\[1,3\],\[1,4\],\[2,5\],\[2,6\]\], nums = \[4,-8,-6,3,7,-2,5\], k = 2

**Output:** 27

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/03/29/tree1-3.jpg)

- Apply inversion operations at nodes 0, 3, 4 and 6.
- The final `nums` array is `[-4, 8, 6, 3, 7, 2, 5]`, and the total sum is 27.

**Example 2:**

**Input:** edges = \[\[0,1\],\[1,2\],\[2,3\],\[3,4\]\], nums = \[-1,3,-2,4,-5\], k = 2

**Output:** 9

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/03/29/tree2-1.jpg)

- Apply the inversion operation at node 4.
- The final `nums` array becomes `[-1, 3, -2, 4, 5]`, and the total sum is 9.

**Example 3:**

**Input:** edges = \[\[0,1\],\[0,2\]\], nums = \[0,-1,-2\], k = 3

**Output:** 3

**Explanation:**

Apply inversion operations at nodes 1 and 2.

**Constraints:**

- `2 <= n <= 5 * 104`
- `edges.length == n - 1`
- `edges[i] = [ui, vi]`
- `0 <= ui, vi < n`
- `nums.length == n`
- `-5 * 104 <= nums[i] <= 5 * 104`
- `1 <= k <= 50`
- The input is generated such that `edges` represents a valid tree.

## Hints

- Use tree‑based dynamic programming
- Define your DP state as dp\[node\]\[parityFromAncestorInversions\]\[distSinceLastInversion\]
- `node` is the current tree node
- `parityFromAncestorInversions` indicates whether the subtree values have been flipped an even (0) or odd (1) number of times by ancestor inversions
- `distSinceLastInversion` tracks the number of edges from this node up to the most recent ancestor inversion

## Similar Questions

- [子树反转和 II](https://leetcode.cn/problems/subtree-inversion-sum-ii/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def subtreeInversionSum(self, edges: List[List[int]], nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long subtreeInversionSum(vector<vector<int>>& edges, vector<int>& nums, int k) {
        
    }
};
```
