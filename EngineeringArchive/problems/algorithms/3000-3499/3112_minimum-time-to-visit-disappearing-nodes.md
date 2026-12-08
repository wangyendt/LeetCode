---
id: "3112"
slug: "minimum-time-to-visit-disappearing-nodes"
difficulty: "Medium"
category: "Algorithms"
tags: ["graph","array","shortest-path","heap-priority-queue"]
ac_rate: 49.64257347100874
likes: 60
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-time-to-visit-disappearing-nodes/"
leetcode_com_url: "https://leetcode.com/problems/minimum-time-to-visit-disappearing-nodes/"
---

# 3112. 访问消失节点的最少时间 / Minimum Time to Visit Disappearing Nodes

## 中文题目

给你一个二维数组 `edges` 表示一个 `n` 个点的无向图，其中 `edges[i] = [ui, vi, lengthi]` 表示节点 `ui` 和节点 `vi` 之间有一条需要 `lengthi` 单位时间通过的无向边。

同时给你一个数组 `disappear` ，其中 `disappear[i]` 表示节点 `i` 从图中消失的时间点，在那一刻及以后，你无法再访问这个节点。

**注意**，图有可能一开始是不连通的，两个节点之间也可能有多条边。

请你返回数组 `answer` ，`answer[i]` 表示从节点 `0` 到节点 `i` 需要的 **最少** 单位时间。如果从节点 `0` 出发 **无法** 到达节点 `i` ，那么 `answer[i]` 为 `-1` 。

**示例 1：**

![](https://assets.leetcode.com/uploads/2024/03/09/example1.png)

**输入：**n = 3, edges = \[\[0,1,2\],\[1,2,1\],\[0,2,4\]\], disappear = \[1,1,5\]

**输出：**\[0,-1,4\]

**解释：**

我们从节点 0 出发，目的是用最少的时间在其他节点消失之前到达它们。

- 对于节点 0 ，我们不需要任何时间，因为它就是我们的起点。
- 对于节点 1 ，我们需要至少 2 单位时间，通过 `edges[0]` 到达。但当我们到达的时候，它已经消失了，所以我们无法到达它。
- 对于节点 2 ，我们需要至少 4 单位时间，通过 `edges[2]` 到达。

**示例 2：**

![](https://assets.leetcode.com/uploads/2024/03/09/example2.png)

**输入：**n = 3, edges = \[\[0,1,2\],\[1,2,1\],\[0,2,4\]\], disappear = \[1,3,5\]

**输出：**\[0,2,3\]

**解释：**

我们从节点 0 出发，目的是用最少的时间在其他节点消失之前到达它们。

- 对于节点 0 ，我们不需要任何时间，因为它就是我们的起点。
- 对于节点 1 ，我们需要至少 2 单位时间，通过 `edges[0]` 到达。
- 对于节点 2 ，我们需要至少 3 单位时间，通过 `edges[0]` 和 `edges[1]` 到达。

**示例 3：**

**输入：**n = 2, edges = \[\[0,1,1\]\], disappear = \[1,1\]

**输出：**\[0,-1\]

**解释：**

当我们到达节点 1 的时候，它恰好消失，所以我们无法到达节点 1 。

**提示：**

- `1 <= n <= 5 * 104`
- `0 <= edges.length <= 105`
- `edges[i] == [ui, vi, lengthi]`
- `0 <= ui, vi <= n - 1`
- `1 <= lengthi <= 105`
- `disappear.length == n`
- `1 <= disappear[i] <= 105`

## English Statement

There is an undirected graph of `n` nodes. You are given a 2D array `edges`, where `edges[i] = [ui, vi, lengthi]` describes an edge between node `ui` and node `vi` with a traversal time of `lengthi` units.

Additionally, you are given an array `disappear`, where `disappear[i]` denotes the time when the node `i` disappears from the graph and you won't be able to visit it.

**Note** that the graph might be *disconnected* and might contain *multiple edges*.

Return the array `answer`, with `answer[i]` denoting the **minimum** units of time required to reach node `i` from node 0. If node `i` is **unreachable** from node 0 then `answer[i]` is `-1`.

**Example 1:**

**Input:** n = 3, edges = \[\[0,1,2\],\[1,2,1\],\[0,2,4\]\], disappear = \[1,1,5\]

**Output:** \[0,-1,4\]

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/08/11/output-onlinepngtools.png)

We are starting our journey from node 0, and our goal is to find the minimum time required to reach each node before it disappears.

- For node 0, we don't need any time as it is our starting point.
- For node 1, we need at least 2 units of time to traverse `edges[0]`. Unfortunately, it disappears at that moment, so we won't be able to visit it.
- For node 2, we need at least 4 units of time to traverse `edges[2]`.

**Example 2:**

**Input:** n = 3, edges = \[\[0,1,2\],\[1,2,1\],\[0,2,4\]\], disappear = \[1,3,5\]

**Output:** \[0,2,3\]

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/08/11/output-onlinepngtools-1.png)

We are starting our journey from node 0, and our goal is to find the minimum time required to reach each node before it disappears.

- For node 0, we don't need any time as it is the starting point.
- For node 1, we need at least 2 units of time to traverse `edges[0]`.
- For node 2, we need at least 3 units of time to traverse `edges[0]` and `edges[1]`.

**Example 3:**

**Input:** n = 2, edges = \[\[0,1,1\]\], disappear = \[1,1\]

**Output:** \[0,-1\]

**Explanation:**

Exactly when we reach node 1, it disappears.

**Constraints:**

- `1 <= n <= 5 * 104`
- `0 <= edges.length <= 105`
- `edges[i] == [ui, vi, lengthi]`
- `0 <= ui, vi <= n - 1`
- `1 <= lengthi <= 105`
- `disappear.length == n`
- `1 <= disappear[i] <= 105`

## Hints

- Use Dijkstra’s algorithm, but only visit nodes if you can reach them before disappearance.

## Similar Questions

- [查找树中最后标记的节点](https://leetcode.cn/problems/find-the-last-marked-nodes-in-tree/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def minimumTime(self, n: int, edges: List[List[int]], disappear: List[int]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> minimumTime(int n, vector<vector<int>>& edges, vector<int>& disappear) {
        
    }
};
```
