---
id: "3534"
slug: "path-existence-queries-in-a-graph-ii"
difficulty: "Hard"
category: "Algorithms"
tags: ["greedy","bit-manipulation","graph","array","two-pointers","binary-search","dynamic-programming","sorting"]
ac_rate: 59.33312558429417
likes: 29
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/path-existence-queries-in-a-graph-ii/"
leetcode_com_url: "https://leetcode.com/problems/path-existence-queries-in-a-graph-ii/"
---

# 3534. 针对图的路径存在性查询 II / Path Existence Queries in a Graph II

## 中文题目

给你一个整数 `n`，表示图中的节点数量，这些节点按从 `0` 到 `n - 1` 编号。

同时给你一个长度为 `n` 的整数数组 `nums`，以及一个整数 `maxDiff`。

如果满足 `|nums[i] - nums[j]| <= maxDiff`（即 `nums[i]` 和 `nums[j]` 的 **绝对差** 至多为 `maxDiff`），则节点 `i` 和节点 `j` 之间存在一条 **无向边** 。

此外，给你一个二维整数数组 `queries`。对于每个 `queries[i] = [ui, vi]`，找到节点 `ui` 和节点 `vi` 之间的 **最短距离** 。如果两节点之间不存在路径，则返回 -1。

返回一个数组 `answer`，其中 `answer[i]` 是第 `i` 个查询的结果。

**注意：**节点之间的边是无权重（unweighted）的。

**示例 1：**

**输入:** n = 5, nums = \[1,8,3,4,2\], maxDiff = 3, queries = \[\[0,3\],\[2,4\]\]

**输出:** \[1,1\]

**解释:**

生成的图如下：

![](https://pic.leetcode.cn/1745660620-PauXMH-4149example1drawio.png)

| 查询 | 最短路径 | 最短距离 |
| --- | --- | --- |
| \[0, 3\] | 0 → 3 | 1 |
| \[2, 4\] | 2 → 4 | 1 |

因此，输出为 `[1, 1]`。

**示例 2：**

**输入:** n = 5, nums = \[5,3,1,9,10\], maxDiff = 2, queries = \[\[0,1\],\[0,2\],\[2,3\],\[4,3\]\]

**输出:** \[1,2,-1,1\]

**解释:**

生成的图如下：

![](https://pic.leetcode.cn/1745660627-mSVsDs-4149example2drawio.png)

| 查询 | 最短路径 | 最短距离 |
| --- | --- | --- |
| \[0, 1\] | 0 → 1 | 1 |
| \[0, 2\] | 0 → 1 → 2 | 2 |
| \[2, 3\] | 无 | -1 |
| \[4, 3\] | 3 → 4 | 1 |

因此，输出为 `[1, 2, -1, 1]`。

**示例 3：**

**输入:** n = 3, nums = \[3,6,1\], maxDiff = 1, queries = \[\[0,0\],\[0,1\],\[1,2\]\]

**输出:** \[0,-1,-1\]

**解释:**

由于以下原因，任意两个节点之间都不存在边：

- 节点 0 和节点 1：`|nums[0] - nums[1]| = |3 - 6| = 3 > 1`
- 节点 0 和节点 2：`|nums[0] - nums[2]| = |3 - 1| = 2 > 1`
- 节点 1 和节点 2：`|nums[1] - nums[2]| = |6 - 1| = 5 > 1`

因此，不存在任何可以到达其他节点的节点，输出为 `[0, -1, -1]`。

**提示：**

- `1 <= n == nums.length <= 105`
- `0 <= nums[i] <= 105`
- `0 <= maxDiff <= 105`
- `1 <= queries.length <= 105`
- `queries[i] == [ui, vi]`
- `0 <= ui, vi < n`

## English Statement

You are given an integer `n` representing the number of nodes in a graph, labeled from 0 to `n - 1`.

You are also given an integer array `nums` of length `n` and an integer `maxDiff`.

An **undirected** edge exists between nodes `i` and `j` if the **absolute** difference between `nums[i]` and `nums[j]` is **at most** `maxDiff` (i.e., `|nums[i] - nums[j]| <= maxDiff`).

You are also given a 2D integer array `queries`. For each `queries[i] = [ui, vi]`, find the **minimum** distance between nodes `ui` and `vi`<sub>.</sub> If no path exists between the two nodes, return -1 for that query.

Return an array `answer`, where `answer[i]` is the result of the `ith` query.

**Note:** The edges between the nodes are unweighted.

**Example 1:**

**Input:** n = 5, nums = \[1,8,3,4,2\], maxDiff = 3, queries = \[\[0,3\],\[2,4\]\]

**Output:** \[1,1\]

**Explanation:**

The resulting graph is:

![](https://assets.leetcode.com/uploads/2025/03/25/4149example1drawio.png)

| Query | Shortest Path | Minimum Distance |
| --- | --- | --- |
| \[0, 3\] | 0 → 3 | 1 |
| \[2, 4\] | 2 → 4 | 1 |

Thus, the output is `[1, 1]`.

**Example 2:**

**Input:** n = 5, nums = \[5,3,1,9,10\], maxDiff = 2, queries = \[\[0,1\],\[0,2\],\[2,3\],\[4,3\]\]

**Output:** \[1,2,-1,1\]

**Explanation:**

The resulting graph is:

![](https://assets.leetcode.com/uploads/2025/03/25/4149example2drawio.png)

| Query | Shortest Path | Minimum Distance |
| --- | --- | --- |
| \[0, 1\] | 0 → 1 | 1 |
| \[0, 2\] | 0 → 1 → 2 | 2 |
| \[2, 3\] | None | -1 |
| \[4, 3\] | 3 → 4 | 1 |

Thus, the output is `[1, 2, -1, 1]`.

**Example 3:**

**Input:** n = 3, nums = \[3,6,1\], maxDiff = 1, queries = \[\[0,0\],\[0,1\],\[1,2\]\]

**Output:** \[0,-1,-1\]

**Explanation:**

There are no edges between any two nodes because:

- Nodes 0 and 1: `|nums[0] - nums[1]| = |3 - 6| = 3 > 1`
- Nodes 0 and 2: `|nums[0] - nums[2]| = |3 - 1| = 2 > 1`
- Nodes 1 and 2: `|nums[1] - nums[2]| = |6 - 1| = 5 > 1`

Thus, no node can reach any other node, and the output is `[0, -1, -1]`.

**Constraints:**

- `1 <= n == nums.length <= 105`
- `0 <= nums[i] <= 105`
- `0 <= maxDiff <= 105`
- `1 <= queries.length <= 105`
- `queries[i] == [ui, vi]`
- `0 <= ui, vi < n`

## Hints

- Sort the nodes according to `nums[i]`.
- Can we use binary jumping?
- Use binary jumping with a sparse table data structure.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def pathExistenceQueries(self, n: int, nums: List[int], maxDiff: int, queries: List[List[int]]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> pathExistenceQueries(int n, vector<int>& nums, int maxDiff, vector<vector<int>>& queries) {
        
    }
};
```
