---
id: "2049"
slug: "count-nodes-with-the-highest-score"
difficulty: "Medium"
category: "Algorithms"
tags: ["tree","depth-first-search","array","binary-tree","dp-on-trees"]
ac_rate: 51.99730321928198
likes: 173
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/count-nodes-with-the-highest-score/"
leetcode_com_url: "https://leetcode.com/problems/count-nodes-with-the-highest-score/"
---

# 2049. 统计最高分的节点数目 / Count Nodes With the Highest Score

## 中文题目

给你一棵根节点为 `0` 的 **二叉树** ，它总共有 `n` 个节点，节点编号为 `0` 到 `n - 1` 。同时给你一个下标从 **0** 开始的整数数组 `parents` 表示这棵树，其中 `parents[i]` 是节点 `i` 的父节点。由于节点 `0` 是根，所以 `parents[0] == -1` 。

一个子树的 **大小** 为这个子树内节点的数目。每个节点都有一个与之关联的 **分数** 。求出某个节点分数的方法是，将这个节点和与它相连的边全部 **删除** ，剩余部分是若干个 **非空** 子树，这个节点的 **分数** 为所有这些子树 **大小的乘积** 。

请你返回有 **最高得分** 节点的 **数目** 。

**示例 1:**

![example-1](https://assets.leetcode.com/uploads/2021/10/03/example-1.png)

```
输入：parents = [-1,2,0,2,0]
输出：3
解释：
- 节点 0 的分数为：3 * 1 = 3
- 节点 1 的分数为：4 = 4
- 节点 2 的分数为：1 * 1 * 2 = 2
- 节点 3 的分数为：4 = 4
- 节点 4 的分数为：4 = 4
最高得分为 4 ，有三个节点得分为 4 （分别是节点 1，3 和 4 ）。
```

**示例 2：**

![example-2](https://assets.leetcode.com/uploads/2021/10/03/example-2.png)

```
输入：parents = [-1,2,0]
输出：2
解释：
- 节点 0 的分数为：2 = 2
- 节点 1 的分数为：2 = 2
- 节点 2 的分数为：1 * 1 = 1
最高分数为 2 ，有两个节点分数为 2 （分别为节点 0 和 1 ）。
```

**提示：**

- `n == parents.length`
- `2 <= n <= 105`
- `parents[0] == -1`
- 对于 `i != 0` ，有 `0 <= parents[i] <= n - 1`
- `parents` 表示一棵二叉树。

## English Statement

There is a **binary** tree rooted at `0` consisting of `n` nodes. The nodes are labeled from `0` to `n - 1`. You are given a **0-indexed** integer array `parents` representing the tree, where `parents[i]` is the parent of node `i`. Since node `0` is the root, `parents[0] == -1`.

Each node has a **score**. To find the score of a node, consider if the node and the edges connected to it were **removed**. The tree would become one or more **non-empty** subtrees. The **size** of a subtree is the number of the nodes in it. The **score** of the node is the **product of the sizes** of all those subtrees.

Return *the **number** of nodes that have the **highest score***.

**Example 1:**

![example-1](https://assets.leetcode.com/uploads/2021/10/03/example-1.png)

```
Input: parents = [-1,2,0,2,0]
Output: 3
Explanation:
- The score of node 0 is: 3 * 1 = 3
- The score of node 1 is: 4 = 4
- The score of node 2 is: 1 * 1 * 2 = 2
- The score of node 3 is: 4 = 4
- The score of node 4 is: 4 = 4
The highest score is 4, and three nodes (node 1, node 3, and node 4) have the highest score.
```

**Example 2:**

![example-2](https://assets.leetcode.com/uploads/2021/10/03/example-2.png)

```
Input: parents = [-1,2,0]
Output: 2
Explanation:
- The score of node 0 is: 2 = 2
- The score of node 1 is: 2 = 2
- The score of node 2 is: 1 * 1 = 1
The highest score is 2, and two nodes (node 0 and node 1) have the highest score.
```

**Constraints:**

- `n == parents.length`
- `2 <= n <= 105`
- `parents[0] == -1`
- `0 <= parents[i] <= n - 1` for `i != 0`
- `parents` represents a valid binary tree.

## Hints

- For each node, you need to find the sizes of the subtrees rooted in each of its children. Maybe DFS?
- How to determine the number of nodes in the rest of the tree? Can you subtract the size of the subtree rooted at the node from the total number of nodes of the tree?
- Use these values to compute the score of the node. Track the maximum score, and how many nodes achieve such score.

## Similar Questions

- [树中距离之和](https://leetcode.cn/problems/sum-of-distances-in-tree/) (Hard)
- [删点成林](https://leetcode.cn/problems/delete-nodes-and-return-forest/) (Medium)
- [分裂二叉树的最大乘积](https://leetcode.cn/problems/maximum-product-of-splitted-binary-tree/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def countHighestScoreNodes(self, parents: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countHighestScoreNodes(vector<int>& parents) {
        
    }
};
```
