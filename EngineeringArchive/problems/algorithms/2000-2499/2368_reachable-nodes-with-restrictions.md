---
id: "2368"
slug: "reachable-nodes-with-restrictions"
difficulty: "Medium"
category: "Algorithms"
tags: ["tree","depth-first-search","breadth-first-search","union-find","graph","array","hash-table"]
ac_rate: 58.38831291234684
likes: 78
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/reachable-nodes-with-restrictions/"
leetcode_com_url: "https://leetcode.com/problems/reachable-nodes-with-restrictions/"
---

# 2368. 受限条件下可到达节点的数目 / Reachable Nodes With Restrictions

## 中文题目

现有一棵由 `n` 个节点组成的无向树，节点编号从 `0` 到 `n - 1` ，共有 `n - 1` 条边。

给你一个二维整数数组 `edges` ，长度为 `n - 1` ，其中 `edges[i] = [ai, bi]` 表示树中节点 `ai` 和 `bi` 之间存在一条边。另给你一个整数数组 `restricted` 表示 **受限** 节点。

在不访问受限节点的前提下，返回你可以从节点 `0` 到达的 **最多** 节点数目*。*

注意，节点 `0` **不** 会标记为受限节点。

**示例 1：**

![](https://assets.leetcode.com/uploads/2022/06/15/ex1drawio.png)

```
输入：n = 7, edges = [[0,1],[1,2],[3,1],[4,0],[0,5],[5,6]], restricted = [4,5]
输出：4
解释：上图所示正是这棵树。
在不访问受限节点的前提下，只有节点 [0,1,2,3] 可以从节点 0 到达。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2022/06/15/ex2drawio.png)

```
输入：n = 7, edges = [[0,1],[0,2],[0,5],[0,4],[3,2],[6,5]], restricted = [4,2,1]
输出：3
解释：上图所示正是这棵树。
在不访问受限节点的前提下，只有节点 [0,5,6] 可以从节点 0 到达。
```

**提示：**

- `2 <= n <= 105`
- `edges.length == n - 1`
- `edges[i].length == 2`
- `0 <= ai, bi < n`
- `ai != bi`
- `edges` 表示一棵有效的树
- `1 <= restricted.length < n`
- `1 <= restricted[i] < n`
- `restricted` 中的所有值 **互不相同**

## English Statement

There is an undirected tree with `n` nodes labeled from `0` to `n - 1` and `n - 1` edges.

You are given a 2D integer array `edges` of length `n - 1` where `edges[i] = [ai, bi]` indicates that there is an edge between nodes `ai` and `bi` in the tree. You are also given an integer array `restricted` which represents **restricted** nodes.

Return *the **maximum** number of nodes you can reach from node* `0` *without visiting a restricted node.*

Note that node `0` will **not** be a restricted node.

**Example 1:**

![](https://assets.leetcode.com/uploads/2022/06/15/ex1drawio.png)

```
Input: n = 7, edges = [[0,1],[1,2],[3,1],[4,0],[0,5],[5,6]], restricted = [4,5]
Output: 4
Explanation: The diagram above shows the tree.
We have that [0,1,2,3] are the only nodes that can be reached from node 0 without visiting a restricted node.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2022/06/15/ex2drawio.png)

```
Input: n = 7, edges = [[0,1],[0,2],[0,5],[0,4],[3,2],[6,5]], restricted = [4,2,1]
Output: 3
Explanation: The diagram above shows the tree.
We have that [0,5,6] are the only nodes that can be reached from node 0 without visiting a restricted node.
```

**Constraints:**

- `2 <= n <= 105`
- `edges.length == n - 1`
- `edges[i].length == 2`
- `0 <= ai, bi < n`
- `ai != bi`
- `edges` represents a valid tree.
- `1 <= restricted.length < n`
- `1 <= restricted[i] < n`
- All the values of `restricted` are **unique**.

## Hints

- Can we find all the reachable nodes in a single traversal?
- Traverse the graph from node 0 while avoiding the nodes in restricted and do not revisit nodes that have been visited.
- Keep count of how many nodes are visited in total.

## Similar Questions

- [打开转盘锁](https://leetcode.cn/problems/open-the-lock/) (Medium)
- [到家的最少跳跃次数](https://leetcode.cn/problems/minimum-jumps-to-reach-home/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def reachableNodes(self, n: int, edges: List[List[int]], restricted: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int reachableNodes(int n, vector<vector<int>>& edges, vector<int>& restricted) {
        
    }
};
```
