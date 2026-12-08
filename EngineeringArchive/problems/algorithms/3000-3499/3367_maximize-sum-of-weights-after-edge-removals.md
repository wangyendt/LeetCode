---
id: "3367"
slug: "maximize-sum-of-weights-after-edge-removals"
difficulty: "Hard"
category: "Algorithms"
tags: ["tree","depth-first-search","dynamic-programming","sorting"]
ac_rate: 31.368345837799215
likes: 5
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximize-sum-of-weights-after-edge-removals/"
leetcode_com_url: "https://leetcode.com/problems/maximize-sum-of-weights-after-edge-removals/"
---

# 3367. 移除边之后的权重最大和 / Maximize Sum of Weights after Edge Removals

## 中文题目

存在一棵具有 `n` 个节点的**无向**树，节点编号为 `0` 到 `n - 1`。给你一个长度为 `n - 1` 的二维整数数组 `edges`，其中 `edges[i] = [ui, vi, wi]` 表示在树中节点 `ui` 和 `vi` 之间有一条权重为 `wi` 的边。

你的任务是移除零条或多条边，使得：

- 每个节点与**至多** `k` 个其他节点有边直接相连，其中 `k` 是给定的输入。
- 剩余边的权重之和 **最大化** 。

返回在进行必要的移除后，剩余边的权重的 **最大** 可能和。

**示例 1：**

**输入：** edges = \[\[0,1,4\],\[0,2,2\],\[2,3,12\],\[2,4,6\]\], k = 2

**输出：** 22

**解释：**

![](https://assets.leetcode.com/uploads/2024/10/30/test1drawio.png)

- 节点 2 与其他 3 个节点相连。我们移除边 `[0, 2, 2]`，确保没有节点与超过 `k = 2` 个节点相连。
- 权重之和为 22，无法获得更大的和。因此，答案是 22。

**示例 2：**

**输入：** edges = \[\[0,1,5\],\[1,2,10\],\[0,3,15\],\[3,4,20\],\[3,5,5\],\[0,6,10\]\], k = 3

**输出：** 65

**解释：**

- 由于没有节点与超过 `k = 3` 个节点相连，我们不移除任何边。
- 权重之和为 65。因此，答案是 65。

**提示：**

- `2 <= n <= 105`
- `1 <= k <= n - 1`
- `edges.length == n - 1`
- `edges[i].length == 3`
- `0 <= edges[i][0] <= n - 1`
- `0 <= edges[i][1] <= n - 1`
- `1 <= edges[i][2] <= 106`
- 输入保证 `edges` 形成一棵有效的树。

## English Statement

There exists an **undirected** tree with `n` nodes numbered `0` to `n - 1`. You are given a 2D integer array `edges` of length `n - 1`, where `edges[i] = [ui, vi, wi]` indicates that there is an edge between nodes `ui` and `vi` with weight `wi` in the tree.

Your task is to remove *zero or more* edges such that:

- Each node has an edge with **at most** `k` other nodes, where `k` is given.
- The sum of the weights of the remaining edges is **maximized**.

Return the **maximum** possible sum of weights for the remaining edges after making the necessary removals.

**Example 1:**

**Input:** edges = \[\[0,1,4\],\[0,2,2\],\[2,3,12\],\[2,4,6\]\], k = 2

**Output:** 22

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/10/30/test1drawio.png)

- Node 2 has edges with 3 other nodes. We remove the edge `[0, 2, 2]`, ensuring that no node has edges with more than `k = 2` nodes.
- The sum of weights is 22, and we can't achieve a greater sum. Thus, the answer is 22.

**Example 2:**

**Input:** edges = \[\[0,1,5\],\[1,2,10\],\[0,3,15\],\[3,4,20\],\[3,5,5\],\[0,6,10\]\], k = 3

**Output:** 65

**Explanation:**

- Since no node has edges connecting it to more than `k = 3` nodes, we don't remove any edges.
- The sum of weights is 65. Thus, the answer is 65.

**Constraints:**

- `2 <= n <= 105`
- `1 <= k <= n - 1`
- `edges.length == n - 1`
- `edges[i].length == 3`
- `0 <= edges[i][0] <= n - 1`
- `0 <= edges[i][1] <= n - 1`
- `1 <= edges[i][2] <= 106`
- The input is generated such that `edges` form a valid tree.

## Hints

- Can we use DFS based approach here?
- For each edge, find two sums: one including the edge and one excluding it.

## Similar Questions

- [合并两棵树后的最小直径](https://leetcode.cn/problems/find-minimum-diameter-after-merging-two-trees/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def maximizeSumOfWeights(self, edges: List[List[int]], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maximizeSumOfWeights(vector<vector<int>>& edges, int k) {
        
    }
};
```
