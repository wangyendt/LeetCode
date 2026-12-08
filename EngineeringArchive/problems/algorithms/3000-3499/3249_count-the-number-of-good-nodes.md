---
id: "3249"
slug: "count-the-number-of-good-nodes"
difficulty: "Medium"
category: "Algorithms"
tags: ["tree","depth-first-search"]
ac_rate: 59.31027776877451
likes: 57
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-the-number-of-good-nodes/"
leetcode_com_url: "https://leetcode.com/problems/count-the-number-of-good-nodes/"
---

# 3249. 统计好节点的数目 / Count the Number of Good Nodes

## 中文题目

现有一棵 **无向** 树，树中包含 `n` 个节点，按从 `0` 到 `n - 1` 标记。树的根节点是节点 `0` 。给你一个长度为 `n - 1` 的二维整数数组 `edges`，其中 `edges[i] = [ai, bi]` 表示树中节点 `ai` 与节点 `bi` 之间存在一条边。

如果一个节点的所有子节点为根的 子树 包含的节点数相同，则认为该节点是一个 **好节点**。

返回给定树中 **好节点** 的数量。

**子树** 指的是一个节点以及它所有后代节点构成的一棵树。

**示例 1：**

**输入：**edges = \[\[0,1\],\[0,2\],\[1,3\],\[1,4\],\[2,5\],\[2,6\]\]

**输出：**7

**说明：**

![](https://assets.leetcode.com/uploads/2024/05/26/tree1.png)

树的所有节点都是好节点。

**示例 2：**

**输入：**edges = \[\[0,1\],\[1,2\],\[2,3\],\[3,4\],\[0,5\],\[1,6\],\[2,7\],\[3,8\]\]

**输出：**6

**说明：**

![](https://assets.leetcode.com/uploads/2024/06/03/screenshot-2024-06-03-193552.png)

树中有 6 个好节点。上图中已将这些节点着色。

**示例 3：**

**输入：**edges = \[\[0,1\],\[1,2\],\[1,3\],\[1,4\],\[0,5\],\[5,6\],\[6,7\],\[7,8\],\[0,9\],\[9,10\],\[9,12\],\[10,11\]\]

**输出：**12

**解释：**

![](https://assets.leetcode.com/uploads/2024/08/08/rob.jpg)

除了节点 9 以外其他所有节点都是好节点。

**提示：**

- `2 <= n <= 105`
- `edges.length == n - 1`
- `edges[i].length == 2`
- `0 <= ai, bi < n`
- 输入确保 `edges` 总表示一棵有效的树。

## English Statement

There is an **undirected** tree with `n` nodes labeled from `0` to `n - 1`, and rooted at node `0`. You are given a 2D integer array `edges` of length `n - 1`, where `edges[i] = [ai, bi]` indicates that there is an edge between nodes `ai` and `bi` in the tree.

A node is **good** if all the subtrees rooted at its children have the same size.

Return the number of **good** nodes in the given tree.

A **subtree** of `treeName` is a tree consisting of a node in `treeName` and all of its descendants.

**Example 1:**

**Input:** edges = \[\[0,1\],\[0,2\],\[1,3\],\[1,4\],\[2,5\],\[2,6\]\]

**Output:** 7

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/05/26/tree1.png)

All of the nodes of the given tree are good.

**Example 2:**

**Input:** edges = \[\[0,1\],\[1,2\],\[2,3\],\[3,4\],\[0,5\],\[1,6\],\[2,7\],\[3,8\]\]

**Output:** 6

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/06/03/screenshot-2024-06-03-193552.png)

There are 6 good nodes in the given tree. They are colored in the image above.

**Example 3:**

**Input:** edges = \[\[0,1\],\[1,2\],\[1,3\],\[1,4\],\[0,5\],\[5,6\],\[6,7\],\[7,8\],\[0,9\],\[9,10\],\[9,12\],\[10,11\]\]

**Output:** 12

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/08/08/rob.jpg)

All nodes except node 9 are good.

**Constraints:**

- `2 <= n <= 105`
- `edges.length == n - 1`
- `edges[i].length == 2`
- `0 <= ai, bi < n`
- The input is generated such that `edges` represents a valid tree.

## Hints

- Use DFS.

## Similar Questions

- [N 叉树的最大深度](https://leetcode.cn/problems/maximum-depth-of-n-ary-tree/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def countGoodNodes(self, edges: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countGoodNodes(vector<vector<int>>& edges) {
        
    }
};
```
