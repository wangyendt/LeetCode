---
id: "2925"
slug: "maximum-score-after-applying-operations-on-a-tree"
difficulty: "Medium"
category: "Algorithms"
tags: ["tree","depth-first-search","dynamic-programming","dp-on-trees"]
ac_rate: 49.862132352941174
likes: 32
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-score-after-applying-operations-on-a-tree/"
leetcode_com_url: "https://leetcode.com/problems/maximum-score-after-applying-operations-on-a-tree/"
---

# 2925. 在树上执行操作以后得到的最大分数 / Maximum Score After Applying Operations on a Tree

## 中文题目

有一棵 `n` 个节点的无向树，节点编号为 0 到 `n - 1` ，根节点编号为 0 。给你一个长度为 `n - 1` 的二维整数数组 `edges` 表示这棵树，其中 `edges[i] = [ai, bi]` 表示树中节点 `ai` 和 `bi` 有一条边。

同时给你一个长度为 `n` 下标从 **0** 开始的整数数组 `values` ，其中 `values[i]` 表示第 `i` 个节点的值。

一开始你的分数为 0。在一次操作中，你选择一个节点 `i`，将 `values[i]` 的值 **加** 到你的得分上，然后将 `values[i]` **设置** 为 0。这三个步骤作为一个单一操作同时发生。

如果从根节点出发，到 **任意** 叶子节点经过的路径上的节点值之和都 **不等于** 0 ，那么我们称这棵树是 **健康的** 。

你可以对这棵树执行任意次操作，但要求执行完所有操作以后树是 **健康的** ，请你返回你可以获得的 **最大分数** 。

**示例 1：**

![](https://assets.leetcode.com/uploads/2023/10/11/graph-13-1.png)

```
输入：edges = [[0,1],[0,2],[0,3],[2,4],[4,5]], values = [5,2,5,2,1,1]
输出：11
解释：我们对节点 1、2、3、4 和 5 进行操作，因此值变为 [5,0,0,0,0,0]。叶子节点是节点 1、3 和 5。
- 从 0 到 1 的路径上值的总和等于 5。
- 从 0 到 3 的路径上值的总和等于 5。
- 从 0 到 5 的路径上值的总和等于 5。
每个叶子节点都有非零的路径和，所以树是健康的。得分是所选节点的原始值的总和：2 + 5 + 2 + 1 + 1 = 11。
可以证明 11 是通过在树上执行任何数量的操作所能获得的最大分数。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2023/10/11/graph-14-2.png)

```
输入：edges = [[0,1],[0,2],[1,3],[1,4],[2,5],[2,6]], values = [20,10,9,7,4,3,5]
输出：40
解释：我们对节点 0、2、3 和 4 进行操作，因此值变为 [0,10,0,0,0,3,5]。叶子节点是节点 3、4、5 和 6。
- 从 0 到 3 的路径上值的总和等于 10。
- 从 0 到 4 的路径上值的总和等于 10。
- 从 0 到 5 的路径上值的总和等于 3。
- 从 0 到 6 的路径上值的总和等于 5。
每个叶子节点都有非零的路径和，所以树是健康的。得分是所选节点原始值的总和：20 + 9 + 7 + 4 = 40。
可以证明 40 是通过在树上执行任何数量的操作所能获得的最高分数。
```

**提示：**

- `2 <= n <= 2 * 104`
- `edges.length == n - 1`
- `edges[i].length == 2`
- `0 <= ai, bi < n`
- `values.length == n`
- `1 <= values[i] <= 109`
- 输入保证 `edges` 构成一棵合法的树。

## English Statement

There is an undirected tree with `n` nodes labeled from 0 to `n - 1`, and rooted at node 0. You are given a 2D integer array `edges` of length `n - 1`, where `edges[i] = [ai, bi]` indicates that there is an edge between nodes `ai` and `bi` in the tree.

You are also given a **0-indexed** integer array `values` of length `n`, where `values[i]` is the **value** associated with the `ith` node.

You start with a score of 0. In one operation, you choose a node `i`, **add** `values[i]` to your score, and then **set** `values[i]` to 0. All three steps happen together as a single operation.

A tree is **healthy** if, for **every** leaf node, the sum of the **current** values on the path from the root to that leaf is **not equal** to 0.

Return the **maximum score** you can obtain by performing this operation on the tree any number of times, so that the tree remains **healthy** at the end.

**Example 1:**

![](https://assets.leetcode.com/uploads/2023/10/11/graph-13-1.png)

```
Input: edges = [[0,1],[0,2],[0,3],[2,4],[4,5]], values = [5,2,5,2,1,1]
Output: 11
Explanation: We apply the operation to nodes 1, 2, 3, 4, and 5, so the values become [5,0,0,0,0,0]. The leaves are nodes 1, 3, and 5.
- The sum of values on the path from 0 to 1 is equal to 5.
- The sum of values on the path from 0 to 3 is equal to 5.
- The sum of values on the path from 0 to 5 is equal to 5.
Every leaf has a non-zero path sum, so the tree is healthy. The score is the sum of the original values of the chosen nodes: 2 + 5 + 2 + 1 + 1 = 11.
It can be shown that 11 is the maximum score obtainable by performing any number of operations on the tree.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2023/10/11/graph-14-2.png)

```
Input: edges = [[0,1],[0,2],[1,3],[1,4],[2,5],[2,6]], values = [20,10,9,7,4,3,5]
Output: 40
Explanation: We apply the operation to nodes 0, 2, 3, and 4, so the values become [0,10,0,0,0,3,5]. The leaves are nodes 3, 4, 5, and 6.
- The sum of values on the path from 0 to 3 is equal to 10.
- The sum of values on the path from 0 to 4 is equal to 10.
- The sum of values on the path from 0 to 5 is equal to 3.
- The sum of values on the path from 0 to 6 is equal to 5.
Every leaf has a non-zero path sum, so the tree is healthy. The score is the sum of the original values of the chosen nodes: 20 + 9 + 7 + 4 = 40.
It can be shown that 40 is the maximum score obtainable by performing any number of operations on the tree.
```

**Constraints:**

- `2 <= n <= 2 * 104`
- `edges.length == n - 1`
- `edges[i].length == 2`
- `0 <= ai, bi < n`
- `values.length == n`
- `1 <= values[i] <= 109`
- The input is generated such that `edges` represents a valid tree.

## Hints

- Let `dp[i]` be the maximum score we can get on the subtree rooted at `i` and `sum[i]` be the sum of all the values of the subtree rooted at `i`.
- If we don’t take `value[i]` into the final score, we can take all the nodes of the subtrees rooted at `i`’s children.
- If we take `value[i]` into the score, then each subtree rooted at its children should satisfy the constraints.
- `dp[x] = max(value[x] + sigma(dp[y]), sigma(sum[y]))`, where `y` is a direct child of `x`.

## Similar Questions

- [树中距离之和](https://leetcode.cn/problems/sum-of-distances-in-tree/) (Hard)
- [收集树中金币](https://leetcode.cn/problems/collect-coins-in-a-tree/) (Hard)
- [最大节点价值之和](https://leetcode.cn/problems/find-the-maximum-sum-of-node-values/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def maximumScoreAfterOperations(self, edges: List[List[int]], values: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maximumScoreAfterOperations(vector<vector<int>>& edges, vector<int>& values) {
        
    }
};
```
