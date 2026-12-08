---
id: "3543"
slug: "maximum-weighted-k-edge-path"
difficulty: "Medium"
category: "Algorithms"
tags: ["graph","hash-table","dynamic-programming"]
ac_rate: 30.839114634952097
likes: 11
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-weighted-k-edge-path/"
leetcode_com_url: "https://leetcode.com/problems/maximum-weighted-k-edge-path/"
---

# 3543. K 条边路径的最大边权和 / Maximum Weighted K-Edge Path

## 中文题目

给你一个整数 `n` 和一个包含 `n` 个节点（编号从 0 到 `n - 1`）的 **有向无环图（DAG）**。该图由二维数组 `edges` 表示，其中 `edges[i] = [ui, vi, wi]` 表示一条从节点 `ui` 到 `vi` 的有向边，边的权值为 `wi`。

同时给你两个整数 `k` 和 `t`。

你的任务是确定在图中边权和 **尽可能大的** 路径，该路径需满足以下两个条件：

- 路径包含 **恰好** `k` 条边；
- 路径上的边权值之和 **严格小于** `t`。

返回满足条件的一个路径的 **最大** 边权和。如果不存在这样的路径，则返回 `-1`。

**示例 1：**

**输入:** n = 3, edges = \[\[0,1,1\],\[1,2,2\]\], k = 2, t = 4

**输出:** 3

**解释:**

![](https://pic.leetcode.cn/1746838989-LicEZO-screenshot-2025-04-10-at-061326.png)

- 唯一包含 `k = 2` 条边的路径是 `0 -> 1 -> 2`，其权重和为 `1 + 2 = 3 < t`。
- 因此，最大可能的边权和为 3。

**示例 2：**

**输入:** n = 3, edges = \[\[0,1,2\],\[0,2,3\]\], k = 1, t = 3

**输出:** 2

**解释:**

![](https://pic.leetcode.cn/1746838989-dlWmbI-screenshot-2025-04-10-at-061406.png)

- 存在两个包含 `k = 1` 条边的路径：

  - `0 -> 1`，权重为 `2 < t`。
  - `0 -> 2`，权重为 `3 = t`，不满足小于 `t` 的条件。
- 因此，最大可能的边权和为 2。

**示例 3：**

**输入:** n = 3, edges = \[\[0,1,6\],\[1,2,8\]\], k = 1, t = 6

**输出:** -1

**解释:**

![](https://pic.leetcode.cn/1746838989-fIoKEG-screenshot-2025-04-10-at-061442.png)

- 存在两个包含 `k = 1` 条边的路径：

  - `0 -> 1`，权重为 `6 = t`，不满足严格小于 `t`。
  - `1 -> 2`，权重为 `8 > t`。
- 由于没有满足条件的路径，答案为 -1。

**提示:**

- `1 <= n <= 300`
- `0 <= edges.length <= 300`
- `edges[i] = [ui, vi, wi]`
- `0 <= ui, vi < n`
- `ui != vi`
- `1 <= wi <= 10`
- `0 <= k <= 300`
- `1 <= t <= 600`
- 输入图是 **有向无环图（DAG）**。
- 不存在重复的边。

## English Statement

You are given an integer `n` and a **Directed Acyclic Graph (DAG)** with `n` nodes labeled from 0 to `n - 1`. This is represented by a 2D array `edges`, where `edges[i] = [ui, vi, wi]` indicates a directed edge from node `ui` to `vi` with weight `wi`.

You are also given two integers, `k` and `t`.

Your task is to determine the **maximum** possible sum of edge weights for any path in the graph such that:

- The path contains **exactly** `k` edges.
- The total sum of edge weights in the path is **strictly** less than `t`.

Return the **maximum** possible sum of weights for such a path. If no such path exists, return `-1`.

**Example 1:**

**Input:** n = 3, edges = \[\[0,1,1\],\[1,2,2\]\], k = 2, t = 4

**Output:** 3

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/04/09/screenshot-2025-04-10-at-061326.png)

- The only path with `k = 2` edges is `0 -> 1 -> 2` with weight `1 + 2 = 3 < t`.
- Thus, the maximum possible sum of weights less than `t` is 3.

**Example 2:**

**Input:** n = 3, edges = \[\[0,1,2\],\[0,2,3\]\], k = 1, t = 3

**Output:** 2

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/04/09/screenshot-2025-04-10-at-061406.png)

- There are two paths with `k = 1` edge:

  - `0 -> 1` with weight `2 < t`.
  - `0 -> 2` with weight `3 = t`, which is not strictly less than `t`.
- Thus, the maximum possible sum of weights less than `t` is 2.

**Example 3:**

**Input:** n = 3, edges = \[\[0,1,6\],\[1,2,8\]\], k = 1, t = 6

**Output:** -1

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/04/09/screenshot-2025-04-10-at-061442.png)

- There are two paths with k = 1 edge:

  - `0 -> 1` with weight `6 = t`, which is not strictly less than `t`.
  - `1 -> 2` with weight `8 > t`, which is not strictly less than `t`.
- Since there is no path with sum of weights strictly less than `t`, the answer is -1.

**Constraints:**

- `1 <= n <= 300`
- `0 <= edges.length <= 300`
- `edges[i] = [ui, vi, wi]`
- `0 <= ui, vi < n`
- `ui != vi`
- `1 <= wi <= 10`
- `0 <= k <= 300`
- `1 <= t <= 600`
- The input graph is **guaranteed** to be a **DAG**.
- There are no duplicate edges.

## Hints

- Use Dynamic Programming
- How many paths and path sums are possible? Can we maintain the pathSums for a given path length ending at a particular node in a set?
- The set `dp[i][j]` contains all possible path weights that end at node `i`, have total weight less than `T`, and consist of exactly `j` edges

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxWeight(self, n: int, edges: List[List[int]], k: int, t: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxWeight(int n, vector<vector<int>>& edges, int k, int t) {
        
    }
};
```
