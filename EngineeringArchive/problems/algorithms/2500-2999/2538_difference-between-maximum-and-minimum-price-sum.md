---
id: "2538"
slug: "difference-between-maximum-and-minimum-price-sum"
difficulty: "Hard"
category: "Algorithms"
tags: ["tree","depth-first-search","array","dynamic-programming","dp-on-trees"]
ac_rate: 49.134199134199136
likes: 60
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/difference-between-maximum-and-minimum-price-sum/"
leetcode_com_url: "https://leetcode.com/problems/difference-between-maximum-and-minimum-price-sum/"
---

# 2538. 最大价值和与最小价值和的差值 / Difference Between Maximum and Minimum Price Sum

## 中文题目

给你一个 `n` 个节点的无向无根图，节点编号为 `0` 到 `n - 1` 。给你一个整数 `n` 和一个长度为 `n - 1` 的二维整数数组 `edges` ，其中 `edges[i] = [ai, bi]` 表示树中节点 `ai` 和 `bi` 之间有一条边。

每个节点都有一个价值。给你一个整数数组 `price` ，其中 `price[i]` 是第 `i` 个节点的价值。

一条路径的 **价值和** 是这条路径上所有节点的价值之和。

你可以选择树中任意一个节点作为根节点 `root` 。选择 `root` 为根的 **开销** 是以 `root` 为起点的所有路径中，**价值和** 最大的一条路径与最小的一条路径的差值。

请你返回所有节点作为根节点的选择中，**最大** 的 **开销** 为多少。

**示例 1：**

![](https://assets.leetcode.com/uploads/2022/12/01/example14.png)

```
输入：n = 6, edges = [[0,1],[1,2],[1,3],[3,4],[3,5]], price = [9,8,7,6,10,5]
输出：24
解释：上图展示了以节点 2 为根的树。左图（红色的节点）是最大价值和路径，右图（蓝色的节点）是最小价值和路径。
- 第一条路径节点为 [2,1,3,4]：价值为 [7,8,6,10] ，价值和为 31 。
- 第二条路径节点为 [2] ，价值为 [7] 。
最大路径和与最小路径和的差值为 24 。24 是所有方案中的最大开销。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2022/11/24/p1_example2.png)

```
输入：n = 3, edges = [[0,1],[1,2]], price = [1,1,1]
输出：2
解释：上图展示了以节点 0 为根的树。左图（红色的节点）是最大价值和路径，右图（蓝色的节点）是最小价值和路径。
- 第一条路径包含节点 [0,1,2]：价值为 [1,1,1] ，价值和为 3 。
- 第二条路径节点为 [0] ，价值为 [1] 。
最大路径和与最小路径和的差值为 2 。2 是所有方案中的最大开销。
```

**提示：**

- `1 <= n <= 105`
- `edges.length == n - 1`
- `0 <= ai, bi <= n - 1`
- `edges` 表示一棵符合题面要求的树。
- `price.length == n`
- `1 <= price[i] <= 105`

## English Statement

There exists an undirected and initially unrooted tree with `n` nodes indexed from `0` to `n - 1`. You are given the integer `n` and a 2D integer array `edges` of length `n - 1`, where `edges[i] = [ai, bi]` indicates that there is an edge between nodes `ai` and `bi` in the tree.

Each node has an associated price. You are given an integer array `price`, where `price[i]` is the price of the `ith` node.

The **price sum** of a given path is the sum of the prices of all nodes lying on that path.

The tree can be rooted at any node `root` of your choice. The incurred **cost** after choosing `root` is the difference between the maximum and minimum **price sum** amongst all paths starting at `root`.

Return *the **maximum** possible **cost*** *amongst all possible root choices*.

**Example 1:**

![](https://assets.leetcode.com/uploads/2022/12/01/example14.png)

```
Input: n = 6, edges = [[0,1],[1,2],[1,3],[3,4],[3,5]], price = [9,8,7,6,10,5]
Output: 24
Explanation: The diagram above denotes the tree after rooting it at node 2. The first part (colored in red) shows the path with the maximum price sum. The second part (colored in blue) shows the path with the minimum price sum.
- The first path contains nodes [2,1,3,4]: the prices are [7,8,6,10], and the sum of the prices is 31.
- The second path contains the node [2] with the price [7].
The difference between the maximum and minimum price sum is 24. It can be proved that 24 is the maximum cost.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2022/11/24/p1_example2.png)

```
Input: n = 3, edges = [[0,1],[1,2]], price = [1,1,1]
Output: 2
Explanation: The diagram above denotes the tree after rooting it at node 0. The first part (colored in red) shows the path with the maximum price sum. The second part (colored in blue) shows the path with the minimum price sum.
- The first path contains nodes [0,1,2]: the prices are [1,1,1], and the sum of the prices is 3.
- The second path contains node [0] with a price [1].
The difference between the maximum and minimum price sum is 2. It can be proved that 2 is the maximum cost.
```

**Constraints:**

- `1 <= n <= 105`
- `edges.length == n - 1`
- `0 <= ai, bi <= n - 1`
- `edges` represents a valid tree.
- `price.length == n`
- `1 <= price[i] <= 105`

## Hints

- The minimum price sum is always the price of a rooted node.
- Let’s root the tree at vertex 0 and find the answer from this perspective.
- In the optimal answer maximum price is the sum of the prices of nodes on the path from “u” to “v” where either “u” or “v” is the parent of the second one or neither is a parent of the second one.
- The first case is easy to find. For the second case, notice that in the optimal path, “u” and “v” are both leaves. Then we can use dynamic programming to find such a path.
- Let DP(v,1) denote “the maximum price sum from node v to leaf, where v is a parent of that leaf” and let DP(v,0) denote “the maximum price sum from node v to leaf, where v is a parent of that leaf - price\[leaf\]”. Then the answer is maximum of DP(u,0) + DP(v,1) + price\[parent\] where u, v are directly connected to vertex “parent”.

## Similar Questions

- [二叉树中的最大路径和](https://leetcode.cn/problems/binary-tree-maximum-path-sum/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def maxOutput(self, n: int, edges: List[List[int]], price: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maxOutput(int n, vector<vector<int>>& edges, vector<int>& price) {
        
    }
};
```
