---
id: "1857"
slug: "largest-color-value-in-a-directed-graph"
difficulty: "Hard"
category: "Algorithms"
tags: ["graph","topological-sort","memoization","hash-table","string","dynamic-programming","counting","directed-acyclic-graph"]
ac_rate: 59.076970254523154
likes: 112
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/largest-color-value-in-a-directed-graph/"
leetcode_com_url: "https://leetcode.com/problems/largest-color-value-in-a-directed-graph/"
---

# 1857. 有向图中最大颜色值 / Largest Color Value in a Directed Graph

## 中文题目

给你一个 **有向图** ，它含有 `n` 个节点和 `m` 条边。节点编号从 `0` 到 `n - 1` 。

给你一个字符串 `colors` ，其中 `colors[i]` 是小写英文字母，表示图中第 `i` 个节点的 **颜色** （下标从 **0** 开始）。同时给你一个二维数组 `edges` ，其中 `edges[j] = [aj, bj]` 表示从节点 `aj` 到节点 `bj`<sub> </sub>有一条 **有向边** 。

图中一条有效 **路径** 是一个点序列 `x1 -> x2 -> x3 -> ... -> xk` ，对于所有 `1 <= i < k` ，从 `xi` 到 `xi+1` 在图中有一条有向边。路径的 **颜色值** 是路径中 **出现次数最多** 颜色的节点数目。

请你返回给定图中有效路径里面的 **最大颜色值** **。**如果图中含有环，请返回 `-1` 。

**示例 1：**

![](https://assets.leetcode.com/uploads/2021/04/21/leet1.png)

```
输入：colors = "abaca", edges = [[0,1],[0,2],[2,3],[3,4]]
输出：3
解释：路径 0 -> 2 -> 3 -> 4 含有 3 个颜色为 "a" 的节点（上图中的红色节点）。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2021/04/21/leet2.png)

```
输入：colors = "a", edges = [[0,0]]
输出：-1
解释：从 0 到 0 有一个环。
```

**提示：**

- `n == colors.length`
- `m == edges.length`
- `1 <= n <= 105`
- `0 <= m <= 105`
- `colors` 只含有小写英文字母。
- `0 <= aj, bj < n`

## English Statement

There is a **directed graph** of `n` colored nodes and `m` edges. The nodes are numbered from `0` to `n - 1`.

You are given a string `colors` where `colors[i]` is a lowercase English letter representing the **color** of the `ith` node in this graph (**0-indexed**). You are also given a 2D array `edges` where `edges[j] = [aj, bj]` indicates that there is a **directed edge** from node `aj` to node `bj`.

A valid **path** in the graph is a sequence of nodes `x1 -> x2 -> x3 -> ... -> xk` such that there is a directed edge from `xi` to `xi+1` for every `1 <= i < k`. The **color value** of the path is the number of nodes that are colored the **most frequently** occurring color along that path.

Return *the **largest color value** of any valid path in the given graph, or* `-1` *if the graph contains a cycle*.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/04/21/leet1.png)

```
Input: colors = "abaca", edges = [[0,1],[0,2],[2,3],[3,4]]
Output: 3
Explanation: The path 0 -> 2 -> 3 -> 4 contains 3 nodes that are colored "a" (red in the above image).
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2021/04/21/leet2.png)

```
Input: colors = "a", edges = [[0,0]]
Output: -1
Explanation: There is a cycle from 0 to 0.
```

**Constraints:**

- `n == colors.length`
- `m == edges.length`
- `1 <= n <= 105`
- `0 <= m <= 105`
- `colors` consists of lowercase English letters.
- `0 <= aj, bj < n`

## Hints

- Use topological sort.
- let dp\[u\]\[c\] := the maximum count of vertices with color c of any path starting from vertex u. (by JerryJin2905)

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def largestPathValue(self, colors: str, edges: list[list[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int largestPathValue(string colors, vector<vector<int>>& edges) {
        
    }
};
```
