---
id: "3924"
slug: "minimum-threshold-path-with-limited-heavy-edges"
difficulty: "Hard"
category: "Algorithms"
tags: []
ac_rate: 44.86649116209101
likes: 5
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-threshold-path-with-limited-heavy-edges/"
leetcode_com_url: "https://leetcode.com/problems/minimum-threshold-path-with-limited-heavy-edges/"
---

# 3924. 有限重边的最小阈值路径 / Minimum Threshold Path With Limited Heavy Edges

## 中文题目

给你一个有 `n` 个节点的无向加权图，节点编号从 0 到 `n - 1`。

该图由一个二维整数数组 `edges` 表示，其中每条边 `edges[i] = [ui, vi, wi]` 表示节点 `ui` 和 `vi` 之间存在一条权重为 `wi` 的无向边。

另外给你整数 `source`、`target` 和 `k`。

`threshold` 的值决定了一条边被认为是 **轻的** 还是 **重的** ：

- 如果一条边的权重 **小于** 或 **等于** `threshold`，则该边是 **轻的** 。
- 如果一条边的权重 **大于** `threshold`，则该边是 **重的** 。

如果从 `source` 到 `target` 的路径包含 **至多** `k` 条重边，则该路径是 **有效的** 。

返回使 `source` 到 `target` 之间 **至少** 存在一条 **有效** 路径的 **最小整数** `threshold`。如果不存在这样的路径，则返回 -1。

**示例 1：**​​​​​​​​​​​​​​

​​​​​​​![](https://assets.leetcode.com/uploads/2025/10/13/g6.png)

**输入：** n = 6, edges = \[\[0,1,5\],\[1,2,3\],\[3,4,4\],\[4,5,1\],\[1,4,2\]\], source = 0, target = 3, k = 1

**输出：** 4

**解释：**

使得从节点 0 到节点 3 的路径最多使用 1 条重边的最小 `threshold` 为 4。

- 轻边：`[1, 2, 3]`, `[3, 4, 4]`, `[4, 5, 1]`, `[1, 4, 2]`
- 重边：`[0, 1, 5]`

一条有效路径是 `0 → 1 → 4 → 3`。它只使用了 1 条重边（`[0, 1, 5]`），满足限制 `k = 1`。

任何更小的 `threshold` 都会导致无法在不超过 1 条重边的情况下到达节点 3。

**示例 2：**

![](https://assets.leetcode.com/uploads/2025/10/12/g3_f.png)

**输入：** n = 6, edges = \[\[0,1,3\],\[1,2,4\],\[3,4,5\],\[4,5,6\]\], source = 0, target = 4, k = 1

**输出：** -1

**解释：**

从节点 0 到节点 4 没有路径。由于无法到达目标节点，因此输出为 -1。

**示例 3：**

**![](https://assets.leetcode.com/uploads/2025/10/12/g5.png)**

**输入：** n = 4, edges = \[\[0,1,2\],\[1,2,2\],\[2,3,2\],\[3,0,2\]\], source = 0, target = 0, k = 0

**输出：** 0

**解释：**

源节点和目标节点是同一个节点。不需要遍历任何边，因此最小的 `threshold` 是 0。

**提示：**

- `1 <= n <= 103​​​​​​​`
- `0 <= edges.length <= 103​​​​​​​`
- `edges[i] = [ui, vi, wi]`
- `0 <= ui, vi​​​​​​​ <= n - 1`
- `1 <= wi​​​​​​​ <= 109`
- `0 <= source, target <= n - 1`
- `0 <= k <= edges.length`

## English Statement

There is an undirected weighted graph with `n` nodes labeled from 0 to `n - 1`.

The graph is represented by a 2D integer array `edges`, where each edge `edges[i] = [ui, vi, w​​​​​​​i]` indicates that there is an undirected edge between nodes `ui` and `vi` with weight `w​​​​​​​i`.

You are also given integers `source`, `target` and `k`.

A `threshold` value determines whether an edge is considered **light** or **heavy**:

- An edge is **light** if its weight is **less than** or **equal** to `threshold`.
- An edge is **heavy** if its weight is **greater than** `threshold`.

A path from `source` to `target` is **valid** if it contains **at most** `k` heavy edges.

Return the **minimum integer** `threshold` such that **at least** one **valid** path exists from `source` to `target`. If no such path exists, return -1.

**Example 1:**​​​​​​​​​​​​​​

​​​​​​​![](https://assets.leetcode.com/uploads/2025/10/13/g6.png)

**Input:** n = 6, edges = \[\[0,1,5\],\[1,2,3\],\[3,4,4\],\[4,5,1\],\[1,4,2\]\], source = 0, target = 3, k = 1

**Output:** 4

**Explanation:**

The minimum `threshold` such that a path from node 0 to node 3 uses at most 1 heavy edge is 4.

- Light edges: `[1, 2, 3]`, `[3, 4, 4]`, `[4, 5, 1]`, `[1, 4, 2]`
- Heavy edges: `[0, 1, 5]`

A valid path is `0 → 1 → 4 → 3`. It uses only 1 heavy edge (`[0, 1, 5]`), which satisfies the limit `k = 1`.

Any smaller `threshold` would make it impossible to reach node 3 without exceeding 1 heavy edge.

**Example 2:**

![](https://assets.leetcode.com/uploads/2025/10/12/g3_f.png)

**Input:** n = 6, edges = \[\[0,1,3\],\[1,2,4\],\[3,4,5\],\[4,5,6\]\], source = 0, target = 4, k = 1

**Output:** -1

**Explanation:**

There is no path from node 0 to node 4. Since the target cannot be reached, the output is -1.

**Example 3:**

**![](https://assets.leetcode.com/uploads/2025/10/12/g5.png)**

**Input:** n = 4, edges = \[\[0,1,2\],\[1,2,2\],\[2,3,2\],\[3,0,2\]\], source = 0, target = 0, k = 0

**Output:** 0

**Explanation:**

The source and target are the same node. No edges need to be traversed, so the minimum `threshold` is 0.

**Constraints:**

- `1 <= n <= 103​​​​​​​`
- `0 <= edges.length <= 103​​​​​​​`
- `edges[i] = [ui, vi, wi]`
- `0 <= ui, vi​​​​​​​ <= n - 1`
- `1 <= wi​​​​​​​ <= 109`
- `0 <= source, target <= n - 1`
- `0 <= k <= edges.length`

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minimumThreshold(self, n: int, edges: List[List[int]], source: int, target: int, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumThreshold(int n, vector<vector<int>>& edges, int source, int target, int k) {
        
    }
};
```
