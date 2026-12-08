---
id: "3311"
slug: "construct-2d-grid-matching-graph-layout"
difficulty: "Hard"
category: "Algorithms"
tags: ["graph","array","hash-table","matrix"]
ac_rate: 38.426128890837354
likes: 17
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/construct-2d-grid-matching-graph-layout/"
leetcode_com_url: "https://leetcode.com/problems/construct-2d-grid-matching-graph-layout/"
---

# 3311. 构造符合图结构的二维矩阵 / Construct 2D Grid Matching Graph Layout

## 中文题目

给你一个二维整数数组 `edges` ，它表示一棵 `n` 个节点的 **无向** 图，其中 `edges[i] = [ui, vi]` 表示节点 `ui` 和 `vi` 之间有一条边。

请你构造一个二维矩阵，满足以下条件：

- 矩阵中每个格子 **一一对应** 图中 `0` 到 `n - 1` 的所有节点。
- 矩阵中两个格子相邻（**横** 的或者 **竖** 的）**当且仅当** 它们对应的节点在 `edges` 中有边连接。

题目保证 `edges` 可以构造一个满足上述条件的二维矩阵。

请你返回一个符合上述要求的二维整数数组，如果存在多种答案，返回任意一个。

**示例 1：**

**输入：**n = 4, edges = \[\[0,1\],\[0,2\],\[1,3\],\[2,3\]\]

**输出：**\[\[3,1\],\[2,0\]\]

**解释：**

![](https://assets.leetcode.com/uploads/2024/08/11/screenshot-from-2024-08-11-14-07-59.png)

**示例 2：**

**输入：**n = 5, edges = \[\[0,1\],\[1,3\],\[2,3\],\[2,4\]\]

**输出：**\[\[4,2,3,1,0\]\]

**解释：**

![](https://assets.leetcode.com/uploads/2024/08/11/screenshot-from-2024-08-11-14-06-02.png)

**示例 3：**

**输入：**n = 9, edges = \[\[0,1\],\[0,4\],\[0,5\],\[1,7\],\[2,3\],\[2,4\],\[2,5\],\[3,6\],\[4,6\],\[4,7\],\[6,8\],\[7,8\]\]

**输出：**\[\[8,6,3\],\[7,4,2\],\[1,0,5\]\]

**解释：**

![](https://assets.leetcode.com/uploads/2024/08/11/screenshot-from-2024-08-11-14-06-38.png)

**提示：**

- `2 <= n <= 5 * 104`
- `1 <= edges.length <= 105`
- `edges[i] = [ui, vi]`
- `0 <= ui < vi < n`
- 图中的边互不相同。
- 输入保证 `edges` 可以形成一个符合上述条件的二维矩阵。

## English Statement

You are given a 2D integer array `edges` representing an **undirected** graph having `n` nodes, where `edges[i] = [ui, vi]` denotes an edge between nodes `ui` and `vi`.

Construct a 2D grid that satisfies these conditions:

- The grid contains **all nodes** from `0` to `n - 1` in its cells, with each node appearing exactly **once**.
- Two nodes should be in adjacent grid cells (**horizontally** or **vertically**) **if and only if** there is an edge between them in `edges`.

It is guaranteed that `edges` can form a 2D grid that satisfies the conditions.

Return a 2D integer array satisfying the conditions above. If there are multiple solutions, return *any* of them.

**Example 1:**

**Input:** n = 4, edges = \[\[0,1\],\[0,2\],\[1,3\],\[2,3\]\]

**Output:** \[\[3,1\],\[2,0\]\]

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/08/11/screenshot-from-2024-08-11-14-07-59.png)

**Example 2:**

**Input:** n = 5, edges = \[\[0,1\],\[1,3\],\[2,3\],\[2,4\]\]

**Output:** \[\[4,2,3,1,0\]\]

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/08/11/screenshot-from-2024-08-11-14-06-02.png)

**Example 3:**

**Input:** n = 9, edges = \[\[0,1\],\[0,4\],\[0,5\],\[1,7\],\[2,3\],\[2,4\],\[2,5\],\[3,6\],\[4,6\],\[4,7\],\[6,8\],\[7,8\]\]

**Output:** \[\[8,6,3\],\[7,4,2\],\[1,0,5\]\]

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/08/11/screenshot-from-2024-08-11-14-06-38.png)

**Constraints:**

- `2 <= n <= 5 * 104`
- `1 <= edges.length <= 105`
- `edges[i] = [ui, vi]`
- `0 <= ui < vi < n`
- All the edges are distinct.
- The input is generated such that `edges` can form a 2D grid that satisfies the conditions.

## Hints

- Observe the indegrees of the nodes.
- The case where there are two nodes with an indegree of 1, and all the others have an indegree of 2 can be handled separately.
- The nodes with the smallest degrees are the corners.
- You can simulate the grid creation process using BFS or a similar approach after making some observations on the indegrees.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def constructGridLayout(self, n: int, edges: List[List[int]]) -> List[List[int]]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<int>> constructGridLayout(int n, vector<vector<int>>& edges) {
        
    }
};
```
