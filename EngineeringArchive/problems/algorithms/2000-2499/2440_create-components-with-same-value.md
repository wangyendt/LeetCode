---
id: "2440"
slug: "create-components-with-same-value"
difficulty: "Hard"
category: "Algorithms"
tags: ["tree","depth-first-search","array","math","enumeration"]
ac_rate: 62.38468233246301
likes: 42
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/create-components-with-same-value/"
leetcode_com_url: "https://leetcode.com/problems/create-components-with-same-value/"
---

# 2440. 创建价值相同的连通块 / Create Components With Same Value

## 中文题目

有一棵 `n` 个节点的无向树，节点编号为 `0` 到 `n - 1` 。

给你一个长度为 `n` 下标从 **0** 开始的整数数组 `nums` ，其中 `nums[i]` 表示第 `i` 个节点的值。同时给你一个长度为 `n - 1` 的二维整数数组 `edges` ，其中 `edges[i] = [ai, bi]` 表示节点 `ai` 与 `bi` 之间有一条边。

你可以 **删除** 一些边，将这棵树分成几个连通块。一个连通块的 **价值** 定义为这个连通块中 **所有** 节点 `i` 对应的 `nums[i]` 之和。

你需要删除一些边，删除后得到的各个连通块的价值都相等。请返回你可以删除的边数 **最多** 为多少。

**示例 1：**

![](https://assets.leetcode.com/uploads/2022/08/26/diagramdrawio.png)

```
输入：nums = [6,2,2,2,6], edges = [[0,1],[1,2],[1,3],[3,4]] 
输出：2 
解释：上图展示了我们可以删除边 [0,1] 和 [3,4] 。得到的连通块为 [0] ，[1,2,3] 和 [4] 。每个连通块的价值都为 6 。可以证明没有别的更好的删除方案存在了，所以答案为 2 。
```

**示例 2：**

```
输入：nums = [2], edges = []
输出：0
解释：没有任何边可以删除。
```

**提示：**

- `1 <= n <= 2 * 104`
- `nums.length == n`
- `1 <= nums[i] <= 50`
- `edges.length == n - 1`
- `edges[i].length == 2`
- `0 <= edges[i][0], edges[i][1] <= n - 1`
- `edges` 表示一棵合法的树。

## English Statement

There is an undirected tree with `n` nodes labeled from `0` to `n - 1`.

You are given a **0-indexed** integer array `nums` of length `n` where `nums[i]` represents the value of the `ith` node. You are also given a 2D integer array `edges` of length `n - 1` where `edges[i] = [ai, bi]` indicates that there is an edge between nodes `ai` and `bi` in the tree.

You are allowed to **delete** some edges, splitting the tree into multiple connected components. Let the **value** of a component be the sum of **all** `nums[i]` for which node `i` is in the component.

Return *the **maximum** number of edges you can delete, such that every connected component in the tree has the same value.*

**Example 1:**

![](https://assets.leetcode.com/uploads/2022/08/26/diagramdrawio.png)

```
Input: nums = [6,2,2,2,6], edges = [[0,1],[1,2],[1,3],[3,4]] 
Output: 2 
Explanation: The above figure shows how we can delete the edges [0,1] and [3,4]. The created components are nodes [0], [1,2,3] and [4]. The sum of the values in each component equals 6. It can be proven that no better deletion exists, so the answer is 2.
```

**Example 2:**

```
Input: nums = [2], edges = []
Output: 0
Explanation: There are no edges to be deleted.
```

**Constraints:**

- `1 <= n <= 2 * 104`
- `nums.length == n`
- `1 <= nums[i] <= 50`
- `edges.length == n - 1`
- `edges[i].length == 2`
- `0 <= edges[i][0], edges[i][1] <= n - 1`
- `edges` represents a valid tree.

## Hints

- Consider all divisors of the sum of values.

## Similar Questions

- [均匀树划分](https://leetcode.cn/problems/equal-tree-partition/) (Medium)
- [可以被 K 整除连通块的最大数目](https://leetcode.cn/problems/maximum-number-of-k-divisible-components/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def componentValue(self, nums: List[int], edges: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int componentValue(vector<int>& nums, vector<vector<int>>& edges) {
        
    }
};
```
