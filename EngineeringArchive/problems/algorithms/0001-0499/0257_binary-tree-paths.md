---
id: "257"
slug: "binary-tree-paths"
difficulty: "Easy"
category: "Algorithms"
tags: ["tree","depth-first-search","string","backtracking","binary-tree"]
ac_rate: 71.57659434234453
likes: 1325
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/binary-tree-paths/"
leetcode_com_url: "https://leetcode.com/problems/binary-tree-paths/"
---

# 257. 二叉树的所有路径 / Binary Tree Paths

## 中文题目

给你一个二叉树的根节点 `root`。

按 **任意顺序** ，返回所有 **从根节点到叶子节点** 的路径。

**叶子节点** 是指没有子节点的节点。

**示例 1：**

![](https://assets.leetcode.com/uploads/2021/03/12/paths-tree.jpg)

```
输入：root = [1,2,3,null,5]
输出：["1->2->5","1->3"]
```

**示例 2：**

```
输入：root = [1]
输出：["1"]
```

**提示：**

- 树中节点的数目在范围 `[1, 100]` 内
- `-100 <= Node.val <= 100`

## English Statement

You are given the `root` of a binary tree.

Return all **root-to-leaf** paths in **any order**.

A **leaf** is a node with no children.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/03/12/paths-tree.jpg)

```
Input: root = [1,2,3,null,5]
Output: ["1->2->5","1->3"]
```

**Example 2:**

```
Input: root = [1]
Output: ["1"]
```

**Constraints:**

- The number of nodes in the tree is in the range `[1, 100]`.
- `-100 <= Node.val <= 100`

## Hints

_No hints available._

## Similar Questions

- [路径总和 II](https://leetcode.cn/problems/path-sum-ii/) (Medium)
- [从叶结点开始的最小字符串](https://leetcode.cn/problems/smallest-string-starting-from-leaf/) (Medium)
- [从二叉树一个节点到另一个节点每一步的方向](https://leetcode.cn/problems/step-by-step-directions-from-a-binary-tree-node-to-another/) (Medium)

## Python3 Starter Code

```python
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def binaryTreePaths(self, root: TreeNode | None) -> list[str]:
        
```

## C++ Starter Code

```cpp
/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode() : val(0), left(nullptr), right(nullptr) {}
 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 *     TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
 * };
 */
class Solution {
public:
    vector<string> binaryTreePaths(TreeNode* root) {
        
    }
};
```
