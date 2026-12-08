---
id: "1719"
slug: "number-of-ways-to-reconstruct-a-tree"
difficulty: "Hard"
category: "Algorithms"
tags: ["tree","graph","array","hash-table","simulation"]
ac_rate: 67.72407092543114
likes: 163
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/number-of-ways-to-reconstruct-a-tree/"
leetcode_com_url: "https://leetcode.com/problems/number-of-ways-to-reconstruct-a-tree/"
---

# 1719. 重构一棵树的方案数 / Number Of Ways To Reconstruct A Tree

## 中文题目

给你一个数组 `pairs` ，其中 `pairs[i] = [xi, yi]` ，并且满足：

- `pairs` 中没有重复元素
- `xi < yi`

令 `ways` 为满足下面条件的有根树的方案数：

- 树所包含的所有节点值都在 `pairs` 中。
- 一个数对 `[xi, yi]` 出现在 `pairs` 中 **当且仅当** `xi` 是 `yi` 的祖先或者 `yi` 是 `xi`<sub> </sub>的祖先。
- **注意：**构造出来的树不一定是二叉树。

两棵树被视为不同的方案当存在至少一个节点在两棵树中有不同的父节点。

请你返回：

- 如果 `ways == 0` ，返回 `0` 。
- 如果 `ways == 1` ，返回 `1` 。
- 如果 `ways > 1` ，返回 `2` 。

一棵 **有根树** 指的是只有一个根节点的树，所有边都是从根往外的方向。

我们称从根到一个节点路径上的任意一个节点（除去节点本身）都是该节点的 **祖先** 。根节点没有祖先。

**示例 1：**

![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2021/01/09/trees2.png)

```
输入：pairs = [[1,2],[2,3]]
输出：1
解释：如上图所示，有且只有一个符合规定的有根树。
```

**示例 2：**

![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2021/01/09/tree.png)

```
输入：pairs = [[1,2],[2,3],[1,3]]
输出：2
解释：有多个符合规定的有根树，其中三个如上图所示。
```

**示例 3：**

```
输入：pairs = [[1,2],[2,3],[2,4],[1,5]]
输出：0
解释：没有符合规定的有根树。
```

**提示：**

- `1 <= pairs.length <= 105`
- `1 <= xi < yi <= 500`
- `pairs` 中的元素互不相同。

## English Statement

You are given an array `pairs`, where `pairs[i] = [xi, yi]`, and:

- There are no duplicates.
- `xi < yi`

Let `ways` be the number of rooted trees that satisfy the following conditions:

- The tree consists of nodes whose values appeared in `pairs`.
- A pair `[xi, yi]` exists in `pairs` **if and only if** `xi` is an ancestor of `yi` or `yi` is an ancestor of `xi`.
- **Note:** the tree does not have to be a binary tree.

Two ways are considered to be different if there is at least one node that has different parents in both ways.

Return:

- `0` if `ways == 0`
- `1` if `ways == 1`
- `2` if `ways > 1`

A **rooted tree** is a tree that has a single root node, and all edges are oriented to be outgoing from the root.

An **ancestor** of a node is any node on the path from the root to that node (excluding the node itself). The root has no ancestors.

**Example 1:**

![](https://assets.leetcode.com/uploads/2020/12/03/trees2.png)

```
Input: pairs = [[1,2],[2,3]]
Output: 1
Explanation: There is exactly one valid rooted tree, which is shown in the above figure.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2020/12/03/tree.png)

```
Input: pairs = [[1,2],[2,3],[1,3]]
Output: 2
Explanation: There are multiple valid rooted trees. Three of them are shown in the above figures.
```

**Example 3:**

```
Input: pairs = [[1,2],[2,3],[2,4],[1,5]]
Output: 0
Explanation: There are no valid rooted trees.
```

**Constraints:**

- `1 <= pairs.length <= 105`
- `1 <= xi < yi <= 500`
- The elements in `pairs` are unique.

## Hints

- Think inductively. The first step is to get the root. Obviously, the root should be in pairs with all the nodes. If there isn't exactly one such node, then there are 0 ways.
- The number of pairs involving a node must be less than or equal to that number of its parent.
- Actually, if it's equal, then there is not exactly 1 way, because they can be swapped.
- Recursively, given a set of nodes, get the node with the most pairs, then this must be a root and have no parents in the current set of nodes.

## Similar Questions

- [根据描述创建二叉树](https://leetcode.cn/problems/create-binary-tree-from-descriptions/) (Medium)
- [图中最大星和](https://leetcode.cn/problems/maximum-star-sum-of-a-graph/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def checkWays(self, pairs: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int checkWays(vector<vector<int>>& pairs) {
        
    }
};
```
