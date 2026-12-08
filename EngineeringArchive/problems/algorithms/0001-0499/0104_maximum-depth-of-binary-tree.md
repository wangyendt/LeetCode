---
id: "104"
slug: "maximum-depth-of-binary-tree"
difficulty: "Easy"
category: "Algorithms"
tags: ["tree","depth-first-search","breadth-first-search","binary-tree"]
ac_rate: 79.07452363338625
likes: 2174
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-depth-of-binary-tree/"
leetcode_com_url: "https://leetcode.com/problems/maximum-depth-of-binary-tree/"
---

# 104. 二叉树的最大深度 / Maximum Depth of Binary Tree

## 中文题目

给定一个二叉树 `root` ，返回其最大深度。

二叉树的 **最大深度** 是指从根节点到最远叶子节点的最长路径上的节点数。

**示例 1：**

![](https://assets.leetcode.com/uploads/2020/11/26/tmp-tree.jpg)

```
输入：root = [3,9,20,null,null,15,7]
输出：3
```

**示例 2：**

```
输入：root = [1,null,2]
输出：2
```

**提示：**

- 树中节点的数量在 `[0, 104]` 区间内。
- `-100 <= Node.val <= 100`

## English Statement

Given the `root` of a binary tree, return *its maximum depth*.

A binary tree's **maximum depth** is the number of nodes along the longest path from the root node down to the farthest leaf node.

**Example 1:**

![](https://assets.leetcode.com/uploads/2020/11/26/tmp-tree.jpg)

```
Input: root = [3,9,20,null,null,15,7]
Output: 3
```

**Example 2:**

```
Input: root = [1,null,2]
Output: 2
```

**Constraints:**

- The number of nodes in the tree is in the range `[0, 104]`.
- `-100 <= Node.val <= 100`

## Hints

_No hints available._

## Similar Questions

- [平衡二叉树](https://leetcode.cn/problems/balanced-binary-tree/) (Easy)
- [二叉树的最小深度](https://leetcode.cn/problems/minimum-depth-of-binary-tree/) (Easy)
- [N 叉树的最大深度](https://leetcode.cn/problems/maximum-depth-of-n-ary-tree/) (Easy)
- [通知所有员工所需的时间](https://leetcode.cn/problems/time-needed-to-inform-all-employees/) (Medium)
- [感染二叉树需要的总时间](https://leetcode.cn/problems/amount-of-time-for-binary-tree-to-be-infected/) (Medium)
- [移除子树后的二叉树高度](https://leetcode.cn/problems/height-of-binary-tree-after-subtree-removal-queries/) (Hard)

## Python3 Starter Code

```python
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        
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
    int maxDepth(TreeNode* root) {
        
    }
};
```
