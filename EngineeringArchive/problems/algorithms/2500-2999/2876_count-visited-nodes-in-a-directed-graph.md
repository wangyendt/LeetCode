---
id: "2876"
slug: "count-visited-nodes-in-a-directed-graph"
difficulty: "Hard"
category: "Algorithms"
tags: ["depth-first-search","graph","topological-sort","memoization","dynamic-programming","kosarajus-algorithm","tarjans-scc-algorithm"]
ac_rate: 47.852328739563426
likes: 30
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-visited-nodes-in-a-directed-graph/"
leetcode_com_url: "https://leetcode.com/problems/count-visited-nodes-in-a-directed-graph/"
---

# 2876. 有向图访问计数 / Count Visited Nodes in a Directed Graph

## 中文题目

现有一个有向图，其中包含 `n` 个节点，节点编号从 `0` 到 `n - 1` 。此外，该图还包含了 `n` 条有向边。

给你一个下标从 **0** 开始的数组 `edges` ，其中 `edges[i]` 表示存在一条从节点 `i` 到节点 `edges[i]` 的边。

想象在图上发生以下过程：

- 你从节点 `x` 开始，通过边访问其他节点，直到你在 **此过程** 中再次访问到之前已经访问过的节点。

返回数组 `answer` 作为答案，其中 `answer[i]` 表示如果从节点 `i` 开始执行该过程，你可以访问到的不同节点数。

**示例 1：**

![](https://assets.leetcode.com/uploads/2023/08/31/graaphdrawio-1.png)

```
输入：edges = [1,2,0,0]
输出：[3,3,3,4]
解释：从每个节点开始执行该过程，记录如下：
- 从节点 0 开始，访问节点 0 -> 1 -> 2 -> 0 。访问的不同节点数是 3 。
- 从节点 1 开始，访问节点 1 -> 2 -> 0 -> 1 。访问的不同节点数是 3 。
- 从节点 2 开始，访问节点 2 -> 0 -> 1 -> 2 。访问的不同节点数是 3 。
- 从节点 3 开始，访问节点 3 -> 0 -> 1 -> 2 -> 0 。访问的不同节点数是 4 。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2023/08/31/graaph2drawio.png)

```
输入：edges = [1,2,3,4,0]
输出：[5,5,5,5,5]
解释：无论从哪个节点开始，在这个过程中，都可以访问到图中的每一个节点。
```

**提示：**

- `n == edges.length`
- `2 <= n <= 105`
- `0 <= edges[i] <= n - 1`
- `edges[i] != i`

## English Statement

There is a **directed** graph consisting of `n` nodes numbered from `0` to `n - 1` and `n` directed edges.

You are given a **0-indexed** array `edges` where `edges[i]` indicates that there is an edge from node `i` to node `edges[i]`.

Consider the following process on the graph:

- You start from a node `x` and keep visiting other nodes through edges until you reach a node that you have already visited before on this **same** process.

Return *an array* `answer` *where* `answer[i]` *is the number of **different** nodes that you will visit if you perform the process starting from node* `i`.

**Example 1:**

![](https://assets.leetcode.com/uploads/2023/08/31/graaphdrawio-1.png)

```
Input: edges = [1,2,0,0]
Output: [3,3,3,4]
Explanation: We perform the process starting from each node in the following way:
- Starting from node 0, we visit the nodes 0 -> 1 -> 2 -> 0. The number of different nodes we visit is 3.
- Starting from node 1, we visit the nodes 1 -> 2 -> 0 -> 1. The number of different nodes we visit is 3.
- Starting from node 2, we visit the nodes 2 -> 0 -> 1 -> 2. The number of different nodes we visit is 3.
- Starting from node 3, we visit the nodes 3 -> 0 -> 1 -> 2 -> 0. The number of different nodes we visit is 4.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2023/08/31/graaph2drawio.png)

```
Input: edges = [1,2,3,4,0]
Output: [5,5,5,5,5]
Explanation: Starting from any node we can visit every node in the graph in the process.
```

**Constraints:**

- `n == edges.length`
- `2 <= n <= 105`
- `0 <= edges[i] <= n - 1`
- `edges[i] != i`

## Hints

- Consider if the graph was only one cycle, what will be the answer for each node?
- The actual graph will always consist of at least one cycle and some other nodes.
- Calculate the answer for nodes in cycles the same way as in hint 1. How do you calculate the answer for the remaining nodes?

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countVisitedNodes(self, edges: List[int]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> countVisitedNodes(vector<int>& edges) {
        
    }
};
```
