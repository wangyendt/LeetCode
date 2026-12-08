---
id: "3532"
slug: "path-existence-queries-in-a-graph-i"
difficulty: "Medium"
category: "Algorithms"
tags: ["union-find","graph","array","hash-table","binary-search"]
ac_rate: 64.92507774950523
likes: 35
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/path-existence-queries-in-a-graph-i/"
leetcode_com_url: "https://leetcode.com/problems/path-existence-queries-in-a-graph-i/"
---

# 3532. 针对图的路径存在性查询 I / Path Existence Queries in a Graph I

## 中文题目

给你一个整数 `n`，表示图中的节点数量，这些节点按从 `0` 到 `n - 1` 编号。

同时给你一个长度为 `n` 的整数数组 `nums`，该数组按 **非递减** 顺序排序，以及一个整数 `maxDiff`。

如果满足 `|nums[i] - nums[j]| <= maxDiff`（即 `nums[i]` 和 `nums[j]` 的 **绝对差** 至多为 `maxDiff`），则节点 `i` 和节点 `j` 之间存在一条 **无向边** 。

此外，给你一个二维整数数组 `queries`。对于每个 `queries[i] = [ui, vi]`，需要判断节点 `ui` 和 `vi` 之间是否存在路径。

返回一个布尔数组 `answer`，其中 `answer[i]` 等于 `true` 表示在第 `i` 个查询中节点 `ui` 和 `vi` 之间存在路径，否则为 `false`。

**示例 1：**

**输入:** n = 2, nums = \[1,3\], maxDiff = 1, queries = \[\[0,0\],\[0,1\]\]

**输出:** \[true,false\]

**解释:**

- 查询 `[0,0]`：节点 0 有一条到自己的显然路径。
- 查询 `[0,1]`：节点 0 和节点 1 之间没有边，因为 `|nums[0] - nums[1]| = |1 - 3| = 2`，大于 `maxDiff`。
- 因此，在处理完所有查询后，最终答案为 `[true, false]`。

**示例 2：**

**输入:** n = 4, nums = \[2,5,6,8\], maxDiff = 2, queries = \[\[0,1\],\[0,2\],\[1,3\],\[2,3\]\]

**输出:** \[false,false,true,true\]

**解释:**

生成的图如下：

![](https://pic.leetcode.cn/1745660506-eNVQtC-screenshot-2025-03-26-at-122249.png)

- 查询 `[0,1]`：节点 0 和节点 1 之间没有边，因为 `|nums[0] - nums[1]| = |2 - 5| = 3`，大于 `maxDiff`。
- 查询 `[0,2]`：节点 0 和节点 2 之间没有边，因为 `|nums[0] - nums[2]| = |2 - 6| = 4`，大于 `maxDiff`。
- 查询 `[1,3]`：节点 1 和节点 3 之间存在路径通过节点 2，因为 `|nums[1] - nums[2]| = |5 - 6| = 1` 和 `|nums[2] - nums[3]| = |6 - 8| = 2`，都小于等于 `maxDiff`。
- 查询 `[2,3]`：节点 2 和节点 3 之间有一条边，因为 `|nums[2] - nums[3]| = |6 - 8| = 2`，等于 `maxDiff`。
- 因此，在处理完所有查询后，最终答案为 `[false, false, true, true]`。

**提示：**

- `1 <= n == nums.length <= 105`
- `0 <= nums[i] <= 105`
- `nums` 按 **非递减** 顺序排序。
- `0 <= maxDiff <= 105`
- `1 <= queries.length <= 105`
- `queries[i] == [ui, vi]`
- `0 <= ui, vi < n`

## English Statement

You are given an integer `n` representing the number of nodes in a graph, labeled from 0 to `n - 1`.

You are also given an integer array `nums` of length `n` sorted in **non-decreasing** order, and an integer `maxDiff`.

An **undirected** edge exists between nodes `i` and `j` if the **absolute** difference between `nums[i]` and `nums[j]` is **at most** `maxDiff` (i.e., `|nums[i] - nums[j]| <= maxDiff`).

You are also given a 2D integer array `queries`. For each `queries[i] = [ui, vi]`, determine whether there exists a path between nodes `ui` and `vi`.

Return a boolean array `answer`, where `answer[i]` is `true` if there exists a path between `ui` and `vi` in the `ith` query and `false` otherwise.

**Example 1:**

**Input:** n = 2, nums = \[1,3\], maxDiff = 1, queries = \[\[0,0\],\[0,1\]\]

**Output:** \[true,false\]

**Explanation:**

- Query `[0,0]`: Node 0 has a trivial path to itself.
- Query `[0,1]`: There is no edge between Node 0 and Node 1 because `|nums[0] - nums[1]| = |1 - 3| = 2`, which is greater than `maxDiff`.
- Thus, the final answer after processing all the queries is `[true, false]`.

**Example 2:**

**Input:** n = 4, nums = \[2,5,6,8\], maxDiff = 2, queries = \[\[0,1\],\[0,2\],\[1,3\],\[2,3\]\]

**Output:** \[false,false,true,true\]

**Explanation:**

The resulting graph is:

![](https://assets.leetcode.com/uploads/2025/03/25/screenshot-2025-03-26-at-122249.png)

- Query `[0,1]`: There is no edge between Node 0 and Node 1 because `|nums[0] - nums[1]| = |2 - 5| = 3`, which is greater than `maxDiff`.
- Query `[0,2]`: There is no edge between Node 0 and Node 2 because `|nums[0] - nums[2]| = |2 - 6| = 4`, which is greater than `maxDiff`.
- Query `[1,3]`: There is a path between Node 1 and Node 3 through Node 2 since `|nums[1] - nums[2]| = |5 - 6| = 1` and `|nums[2] - nums[3]| = |6 - 8| = 2`, both of which are within `maxDiff`.
- Query `[2,3]`: There is an edge between Node 2 and Node 3 because `|nums[2] - nums[3]| = |6 - 8| = 2`, which is equal to `maxDiff`.
- Thus, the final answer after processing all the queries is `[false, false, true, true]`.

**Constraints:**

- `1 <= n == nums.length <= 105`
- `0 <= nums[i] <= 105`
- `nums` is sorted in **non-decreasing** order.
- `0 <= maxDiff <= 105`
- `1 <= queries.length <= 105`
- `queries[i] == [ui, vi]`
- `0 <= ui, vi < n`

## Hints

- How do the connected components look? Do they appear in segments (i.e., are they continuous)?
- Preprocess the connected components.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def pathExistenceQueries(self, n: int, nums: List[int], maxDiff: int, queries: List[List[int]]) -> List[bool]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<bool> pathExistenceQueries(int n, vector<int>& nums, int maxDiff, vector<vector<int>>& queries) {
        
    }
};
```
