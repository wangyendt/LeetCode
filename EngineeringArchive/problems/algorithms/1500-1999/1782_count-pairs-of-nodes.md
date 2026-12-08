---
id: "1782"
slug: "count-pairs-of-nodes"
difficulty: "Hard"
category: "Algorithms"
tags: ["graph","array","hash-table","two-pointers","binary-search","counting","sorting"]
ac_rate: 55.12595196250732
likes: 181
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/count-pairs-of-nodes/"
leetcode_com_url: "https://leetcode.com/problems/count-pairs-of-nodes/"
---

# 1782. 统计点对的数目 / Count Pairs Of Nodes

## 中文题目

给你一个无向图，无向图由整数 `n` ，表示图中节点的数目，和 `edges` 组成，其中 `edges[i] = [ui, vi]` 表示 `ui` 和 `vi`<sub> </sub>之间有一条无向边。同时给你一个代表查询的整数数组 `queries` 。

第 `j` 个查询的答案是满足如下条件的点对 `(a, b)` 的数目：

- `a < b`
- `cnt` 是与 `a` **或者** `b` 相连的边的数目，且 `cnt` **严格大于** `queries[j]` 。

请你返回一个数组 `answers` ，其中 `answers.length == queries.length` 且 `answers[j]` 是第 `j` 个查询的答案。

请注意，图中可能会有 **多重边** 。

**示例 1：**

![](https://pic.leetcode.cn/1692844033-Kvxjvr-image.png)

```
输入：n = 4, edges = [[1,2],[2,4],[1,3],[2,3],[2,1]], queries = [2,3]
输出：[6,5]
解释：每个点对中，与至少一个点相连的边的数目如上图所示。
answers[0] = 6。所有的点对(a, b)中边数和都大于2，故有6个；
answers[1] = 5。所有的点对(a, b)中除了(3,4)边数等于3，其它点对边数和都大于3，故有5个。
```

**示例 2：**

```
输入：n = 5, edges = [[1,5],[1,5],[3,4],[2,5],[1,3],[5,1],[2,3],[2,5]], queries = [1,2,3,4,5]
输出：[10,10,9,8,6]
```

**提示：**

- `2 <= n <= 2 * 104`
- `1 <= edges.length <= 105`
- `1 <= ui, vi <= n`
- `ui != vi`
- `1 <= queries.length <= 20`
- `0 <= queries[j] < edges.length`

## English Statement

You are given an undirected graph defined by an integer `n`, the number of nodes, and a 2D integer array `edges`, the edges in the graph, where `edges[i] = [ui, vi]` indicates that there is an **undirected** edge between `ui` and `vi`. You are also given an integer array `queries`.

Let `incident(a, b)` be defined as the **number of edges** that are connected to **either** node `a` or `b`.

The answer to the `jth` query is the **number of pairs** of nodes `(a, b)` that satisfy **both** of the following conditions:

- `a < b`
- `incident(a, b) > queries[j]`

Return *an array* `answers` *such that* `answers.length == queries.length` *and* `answers[j]` *is the answer of the* `jth` *query*.

Note that there can be **multiple edges** between the same two nodes.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/06/08/winword_2021-06-08_00-58-39.png)

```
Input: n = 4, edges = [[1,2],[2,4],[1,3],[2,3],[2,1]], queries = [2,3]
Output: [6,5]
Explanation: The calculations for incident(a, b) are shown in the table above.
The answers for each of the queries are as follows:
- answers[0] = 6. All the pairs have an incident(a, b) value greater than 2.
- answers[1] = 5. All the pairs except (3, 4) have an incident(a, b) value greater than 3.
```

**Example 2:**

```
Input: n = 5, edges = [[1,5],[1,5],[3,4],[2,5],[1,3],[5,1],[2,3],[2,5]], queries = [1,2,3,4,5]
Output: [10,10,9,8,6]
```

**Constraints:**

- `2 <= n <= 2 * 104`
- `1 <= edges.length <= 105`
- `1 <= ui, vi <= n`
- `ui != vi`
- `1 <= queries.length <= 20`
- `0 <= queries[j] < edges.length`

## Hints

- We want to count pairs (x,y) such that degree\[x\] + degree\[y\] - occurrences(x,y) > k
- Think about iterating on x, and counting the number of valid y to pair with x.
- You can consider at first that the (- occurrences(x,y)) isn't there, or it is 0 at first for all y. Count the valid y this way.
- Then you can iterate on the neighbors of x, let that neighbor be y, and update occurrences(x,y).
- When you update occurrences(x,y), the left-hand side decreases. Once it reaches k, then y is not valid for x anymore, so you should decrease the answer by 1.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countPairs(self, n: int, edges: List[List[int]], queries: List[int]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> countPairs(int n, vector<vector<int>>& edges, vector<int>& queries) {
        
    }
};
```
