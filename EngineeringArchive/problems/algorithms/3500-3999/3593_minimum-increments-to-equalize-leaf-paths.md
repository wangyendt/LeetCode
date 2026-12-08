---
id: "3593"
slug: "minimum-increments-to-equalize-leaf-paths"
difficulty: "Medium"
category: "Algorithms"
tags: ["tree","depth-first-search","array","dynamic-programming"]
ac_rate: 47.52155172413793
likes: 11
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-increments-to-equalize-leaf-paths/"
leetcode_com_url: "https://leetcode.com/problems/minimum-increments-to-equalize-leaf-paths/"
---

# 3593. 使叶子路径成本相等的最小增量 / Minimum Increments to Equalize Leaf Paths

## 中文题目

给你一个整数 `n`，以及一个无向树，该树以节点 0 为根节点，包含 `n` 个节点，节点编号从 0 到 `n - 1`。这棵树由一个长度为 `n - 1` 的二维数组 `edges` 表示，其中 `edges[i] = [ui, vi]` 表示节点 `ui` 和节点 `vi` 之间存在一条边。

每个节点 `i` 都有一个关联的成本 `cost[i]`，表示经过该节点的成本。

**路径得分** 定义为路径上所有节点成本的总和。

你的目标是通过给任意数量的节点 **增加** 成本（可以增加任意非负值），使得所有从根节点到叶子节点的路径得分 **相等** 。

返回需要增加成本的节点数的 **最小值** 。

**示例 1：**

**输入：** n = 3, edges = \[\[0,1\],\[0,2\]\], cost = \[2,1,3\]

**输出：** 1

**解释：**

![](https://pic.leetcode.cn/1750474560-QqQFdh-screenshot-2025-05-28-at-134018.png)

树中有两条从根到叶子的路径：

- 路径 `0 → 1` 的得分为 `2 + 1 = 3`。
- 路径 `0 → 2` 的得分为 `2 + 3 = 5`。

为了使所有路径的得分都等于 5，可以将节点 1 的成本增加 2。  
 仅需增加一个节点的成本，因此输出为 1。

**示例 2：**

**输入：** n = 3, edges = \[\[0,1\],\[1,2\]\], cost = \[5,1,4\]

**输出：** 0

**解释：**

![](https://pic.leetcode.cn/1750474560-MhjFRU-screenshot-2025-05-28-at-134249.png)

树中只有一条从根到叶子的路径：

- 路径 `0 → 1 → 2` 的得分为 `5 + 1 + 4 = 10`。

由于只有一条路径，所有路径的得分天然相等，因此输出为 0。

**示例 3：**

**输入：** n = 5, edges = \[\[0,4\],\[0,1\],\[1,2\],\[1,3\]\], cost = \[3,4,1,1,7\]

**输出：** 1

**解释：**

![](https://pic.leetcode.cn/1750474560-iuUALZ-screenshot-2025-05-28-at-135704.png)

树中有三条从根到叶子的路径：

- 路径 `0 → 4` 的得分为 `3 + 7 = 10`。
- 路径 `0 → 1 → 2` 的得分为 `3 + 4 + 1 = 8`。
- 路径 `0 → 1 → 3` 的得分为 `3 + 4 + 1 = 8`。

为了使所有路径的得分都等于 10，可以将节点 1 的成本增加 2。 因此输出为 1。

**提示：**

- `2 <= n <= 105`
- `edges.length == n - 1`
- `edges[i] == [ui, vi]`
- `0 <= ui, vi < n`
- `cost.length == n`
- `1 <= cost[i] <= 109`
- 输入保证 `edges` 表示一棵合法的树。

## English Statement

You are given an integer `n` and an undirected tree rooted at node 0 with `n` nodes numbered from 0 to `n - 1`. This is represented by a 2D array `edges` of length `n - 1`, where `edges[i] = [ui, vi]` indicates an edge from node `ui` to `vi` .

Each node `i` has an associated cost given by `cost[i]`, representing the cost to traverse that node.

The **score** of a path is defined as the sum of the costs of all nodes along the path.

Your goal is to make the scores of all **root-to-leaf** paths **equal** by **increasing** the cost of any number of nodes by **any non-negative** amount.

Return the **minimum** number of nodes whose cost must be increased to make all root-to-leaf path scores equal.

**Example 1:**

**Input:** n = 3, edges = \[\[0,1\],\[0,2\]\], cost = \[2,1,3\]

**Output:** 1

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/05/28/screenshot-2025-05-28-at-134018.png)

There are two root-to-leaf paths:

- Path `0 → 1` has a score of `2 + 1 = 3`.
- Path `0 → 2` has a score of `2 + 3 = 5`.

To make all root-to-leaf path scores equal to 5, increase the cost of node 1 by 2.  
 Only one node is increased, so the output is 1.

**Example 2:**

**Input:** n = 3, edges = \[\[0,1\],\[1,2\]\], cost = \[5,1,4\]

**Output:** 0

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/05/28/screenshot-2025-05-28-at-134249.png)

There is only one root-to-leaf path:

- Path `0 → 1 → 2` has a score of `5 + 1 + 4 = 10`.

Since only one root-to-leaf path exists, all path costs are trivially equal, and the output is 0.

**Example 3:**

**Input:** n = 5, edges = \[\[0,4\],\[0,1\],\[1,2\],\[1,3\]\], cost = \[3,4,1,1,7\]

**Output:** 1

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/05/28/screenshot-2025-05-28-at-135704.png)

There are three root-to-leaf paths:

- Path `0 → 4` has a score of `3 + 7 = 10`.
- Path `0 → 1 → 2` has a score of `3 + 4 + 1 = 8`.
- Path `0 → 1 → 3` has a score of `3 + 4 + 1 = 8`.

To make all root-to-leaf path scores equal to 10, increase the cost of node 1 by 2. Thus, the output is 1.

**Constraints:**

- `2 <= n <= 105`
- `edges.length == n - 1`
- `edges[i] == [ui, vi]`
- `0 <= ui, vi < n`
- `cost.length == n`
- `1 <= cost[i] <= 109`
- The input is generated such that `edges` represents a valid tree.

## Hints

- Every root-to-leaf path's score must be raised to `maxLeafCost`, the maximum sum among all root-to-leaf paths.
- For each `node`, compute `minIncrease[node]`, the minimum additional cost required so that every root-to-leaf path passing through that `node` reaches `maxLeafCost`.
- The final answer, `ans`, is the count of `nodes` for which `minIncrease[node]` differs from `minIncrease[parent]`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minIncrease(self, n: int, edges: List[List[int]], cost: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minIncrease(int n, vector<vector<int>>& edges, vector<int>& cost) {
        
    }
};
```
