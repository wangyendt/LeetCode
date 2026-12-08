---
id: "2242"
slug: "maximum-score-of-a-node-sequence"
difficulty: "Hard"
category: "Algorithms"
tags: ["graph","array","enumeration","sorting"]
ac_rate: 38.23575089299581
likes: 47
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-score-of-a-node-sequence/"
leetcode_com_url: "https://leetcode.com/problems/maximum-score-of-a-node-sequence/"
---

# 2242. 节点序列的最大得分 / Maximum Score of a Node Sequence

## 中文题目

给你一个 `n` 个节点的 **无向图** ，节点编号为 `0` 到 `n - 1` 。

给你一个下标从 **0** 开始的整数数组 `scores` ，其中 `scores[i]` 是第 `i` 个节点的分数。同时给你一个二维整数数组 `edges` ，其中 `edges[i] = [ai, bi]` ，表示节点 `ai` 和 `bi` 之间有一条 **无向** 边。

一个合法的节点序列如果满足以下条件，我们称它是 **合法的** ：

- 序列中每 **相邻** 节点之间有边相连。
- 序列中没有节点出现超过一次。

节点序列的分数定义为序列中节点分数之 **和** 。

请你返回一个长度为 `4` 的合法节点序列的最大分数。如果不存在这样的序列，请你返回 `-1` 。

**示例 1：**

![](https://assets.leetcode.com/uploads/2022/04/15/ex1new3.png)

```
输入：scores = [5,2,9,8,4], edges = [[0,1],[1,2],[2,3],[0,2],[1,3],[2,4]]
输出：24
解释：上图为输入的图，节点序列为 [0,1,2,3] 。
节点序列的分数为 5 + 2 + 9 + 8 = 24 。
观察可知，没有其他节点序列得分和超过 24 。
注意节点序列 [3,1,2,0] 和 [1,0,2,3] 也是合法的，且分数为 24 。
序列 [0,3,2,4] 不是合法的，因为没有边连接节点 0 和 3 。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2022/03/17/ex2.png)

```
输入：scores = [9,20,6,4,11,12], edges = [[0,3],[5,3],[2,4],[1,3]]
输出：-1
解释：上图为输入的图。
没有长度为 4 的合法序列，所以我们返回 -1 。
```

**提示：**

- `n == scores.length`
- `4 <= n <= 5 * 104`
- `1 <= scores[i] <= 108`
- `0 <= edges.length <= 5 * 104`
- `edges[i].length == 2`
- `0 <= ai, bi <= n - 1`
- `ai != bi`
- 不会有重边。

## English Statement

There is an **undirected** graph with `n` nodes, numbered from `0` to `n - 1`.

You are given a **0-indexed** integer array `scores` of length `n` where `scores[i]` denotes the score of node `i`. You are also given a 2D integer array `edges` where `edges[i] = [ai, bi]` denotes that there exists an **undirected** edge connecting nodes `ai` and `bi`.

A node sequence is **valid** if it meets the following conditions:

- There is an edge connecting every pair of **adjacent** nodes in the sequence.
- No node appears more than once in the sequence.

The score of a node sequence is defined as the **sum** of the scores of the nodes in the sequence.

Return *the **maximum score** of a valid node sequence with a length of* `4`*.* If no such sequence exists, return `-1`.

**Example 1:**

![](https://assets.leetcode.com/uploads/2022/04/15/ex1new3.png)

```
Input: scores = [5,2,9,8,4], edges = [[0,1],[1,2],[2,3],[0,2],[1,3],[2,4]]
Output: 24
Explanation: The figure above shows the graph and the chosen node sequence [0,1,2,3].
The score of the node sequence is 5 + 2 + 9 + 8 = 24.
It can be shown that no other node sequence has a score of more than 24.
Note that the sequences [3,1,2,0] and [1,0,2,3] are also valid and have a score of 24.
The sequence [0,3,2,4] is not valid since no edge connects nodes 0 and 3.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2022/03/17/ex2.png)

```
Input: scores = [9,20,6,4,11,12], edges = [[0,3],[5,3],[2,4],[1,3]]
Output: -1
Explanation: The figure above shows the graph.
There are no valid node sequences of length 4, so we return -1.
```

**Constraints:**

- `n == scores.length`
- `4 <= n <= 5 * 104`
- `1 <= scores[i] <= 108`
- `0 <= edges.length <= 5 * 104`
- `edges[i].length == 2`
- `0 <= ai, bi <= n - 1`
- `ai != bi`
- There are no duplicate edges.

## Hints

- For every node sequence of length 4, there are 3 relevant edges. How can we consider valid triplets of edges?
- Fix the middle 2 nodes connected by an edge in the node sequence. Can you determine the other 2 nodes that will give the highest possible score?
- The other 2 nodes must each be connected to one of the middle nodes. If we only consider nodes with the highest scores, how many should we store to ensure we don’t choose duplicate nodes?
- For each node, we should store the 3 adjacent nodes with the highest scores to ensure we can find a sequence with no duplicate nodes via the method above.

## Similar Questions

- [最大得分](https://leetcode.cn/problems/get-the-maximum-score/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def maximumScore(self, scores: list[int], edges: list[list[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maximumScore(vector<int>& scores, vector<vector<int>>& edges) {
        
    }
};
```
