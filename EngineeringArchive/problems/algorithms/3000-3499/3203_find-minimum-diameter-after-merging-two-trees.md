---
id: "3203"
slug: "find-minimum-diameter-after-merging-two-trees"
difficulty: "Hard"
category: "Algorithms"
tags: ["tree","depth-first-search","breadth-first-search","graph"]
ac_rate: 38.200468126118686
likes: 29
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-minimum-diameter-after-merging-two-trees/"
leetcode_com_url: "https://leetcode.com/problems/find-minimum-diameter-after-merging-two-trees/"
---

# 3203. 合并两棵树后的最小直径 / Find Minimum Diameter After Merging Two Trees

## 中文题目

给你两棵 **无向** 树，分别有 `n` 和 `m` 个节点，节点编号分别为 `0` 到 `n - 1` 和 `0` 到 `m - 1` 。给你两个二维整数数组 `edges1` 和 `edges2` ，长度分别为 `n - 1` 和 `m - 1` ，其中 `edges1[i] = [ai, bi]` 表示在第一棵树中节点 `ai` 和 `bi` 之间有一条边，`edges2[i] = [ui, vi]` 表示在第二棵树中节点 `ui` 和 `vi` 之间有一条边。

你必须在第一棵树和第二棵树中分别选一个节点，并用一条边连接它们。

请你返回添加边后得到的树中，**最小直径** 为多少。

一棵树的 **直径** 指的是树中任意两个节点之间的最长路径长度。

**示例 1：**![](https://assets.leetcode.com/uploads/2024/04/22/example11-transformed.png)

**输入：**edges1 = \[\[0,1\],\[0,2\],\[0,3\]\], edges2 = \[\[0,1\]\]

**输出：**3

**解释：**

将第一棵树中的节点 0 与第二棵树中的任意节点连接，得到一棵直径为 3 的树。

**示例 2：![](https://assets.leetcode.com/uploads/2024/04/22/example211.png)**

**输入：**edges1 = \[\[0,1\],\[0,2\],\[0,3\],\[2,4\],\[2,5\],\[3,6\],\[2,7\]\], edges2 = \[\[0,1\],\[0,2\],\[0,3\],\[2,4\],\[2,5\],\[3,6\],\[2,7\]\]

**输出：**5

**解释：**

将第一棵树中的节点 0 和第二棵树中的节点 0 连接，可以得到一棵直径为 5 的树。

**提示：**

- `1 <= n, m <= 105`
- `edges1.length == n - 1`
- `edges2.length == m - 1`
- `edges1[i].length == edges2[i].length == 2`
- `edges1[i] = [ai, bi]`
- `0 <= ai, bi < n`
- `edges2[i] = [ui, vi]`
- `0 <= ui, vi < m`
- 输入保证 `edges1` 和 `edges2` 分别表示一棵合法的树。

## English Statement

There exist two **undirected** trees with `n` and `m` nodes, numbered from `0` to `n - 1` and from `0` to `m - 1`, respectively. You are given two 2D integer arrays `edges1` and `edges2` of lengths `n - 1` and `m - 1`, respectively, where `edges1[i] = [ai, bi]` indicates that there is an edge between nodes `ai` and `bi` in the first tree and `edges2[i] = [ui, vi]` indicates that there is an edge between nodes `ui` and `vi` in the second tree.

You must connect one node from the first tree with another node from the second tree with an edge.

Return the **minimum** possible **diameter** of the resulting tree.

The **diameter** of a tree is the length of the *longest* path between any two nodes in the tree.

**Example 1:**![](https://assets.leetcode.com/uploads/2024/04/22/example11-transformed.png)

**Input:** edges1 = \[\[0,1\],\[0,2\],\[0,3\]\], edges2 = \[\[0,1\]\]

**Output:** 3

**Explanation:**

We can obtain a tree of diameter 3 by connecting node 0 from the first tree with any node from the second tree.

**Example 2:**

![](https://assets.leetcode.com/uploads/2024/04/22/example211.png)

**Input:** edges1 = \[\[0,1\],\[0,2\],\[0,3\],\[2,4\],\[2,5\],\[3,6\],\[2,7\]\], edges2 = \[\[0,1\],\[0,2\],\[0,3\],\[2,4\],\[2,5\],\[3,6\],\[2,7\]\]

**Output:** 5

**Explanation:**

We can obtain a tree of diameter 5 by connecting node 0 from the first tree with node 0 from the second tree.

**Constraints:**

- `1 <= n, m <= 105`
- `edges1.length == n - 1`
- `edges2.length == m - 1`
- `edges1[i].length == edges2[i].length == 2`
- `edges1[i] = [ai, bi]`
- `0 <= ai, bi < n`
- `edges2[i] = [ui, vi]`
- `0 <= ui, vi < m`
- The input is generated such that `edges1` and `edges2` represent valid trees.

## Hints

- Suppose that we connected node `a` in tree1 with node `b` in tree2. The diameter length of the resulting tree will be the largest of the following 3 values:

  1. The diameter of tree 1.
  2. The diameter of tree 2.
  3. The length of the longest path that starts at node `a` and that is completely within Tree 1 + The length of the longest path that starts at node `b` and that is completely within Tree 2 + 1.

  The added one in the third value is due to the additional edge that we have added between trees 1 and 2.
- Values 1 and 2 are constant regardless of our choice of `a` and `b`. Therefore, we need to pick `a` and `b` in such a way that minimizes value 3.
- If we pick `a` and `b` optimally, they will be in the diameters of Tree 1 and Tree 2, respectively. Exactly which nodes of the diameter should we pick?
- `a` is the center of the diameter of tree 1, and `b` is the center of the diameter of tree 2.

## Similar Questions

- [最小高度树](https://leetcode.cn/problems/minimum-height-trees/) (Medium)
- [树的直径](https://leetcode.cn/problems/tree-diameter/) (Medium)
- [连接两棵树后最大目标节点数目 I](https://leetcode.cn/problems/maximize-the-number-of-target-nodes-after-connecting-trees-i/) (Medium)
- [连接两棵树后最大目标节点数目 II](https://leetcode.cn/problems/maximize-the-number-of-target-nodes-after-connecting-trees-ii/) (Hard)
- [移除边之后的权重最大和](https://leetcode.cn/problems/maximize-sum-of-weights-after-edge-removals/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def minimumDiameterAfterMerge(self, edges1: List[List[int]], edges2: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumDiameterAfterMerge(vector<vector<int>>& edges1, vector<vector<int>>& edges2) {
        
    }
};
```
