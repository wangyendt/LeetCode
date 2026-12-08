---
id: "面试题 04.05"
slug: "legal-binary-search-tree-lcci"
difficulty: "Medium"
category: "LCCI"
tags: ["tree","depth-first-search","binary-search-tree","binary-tree"]
ac_rate: 36.45887412343574
likes: 114
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/legal-binary-search-tree-lcci/"
leetcode_com_url: "https://leetcode.com/problems/legal-binary-search-tree-lcci/"
---

# 面试题 04.05. 合法二叉搜索树 / Legal Binary Search Tree LCCI

## 中文题目

实现一个函数，检查一棵二叉树是否为二叉搜索树。

**示例 1：**

```
输入：
    2
   / \
  1   3
输出：true
```

**示例 2：**

```
输入：
    5
   / \
  1   4
     / \
    3   6
输出：false
解释：输入为: [5,1,4,null,null,3,6]。
     根节点的值为 5 ，但是其右子节点值为 4 。
```

## English Statement

Implement a function to check if a binary tree is a binary search tree.

**Example 1:**

```
Input:
    2
   / \
  1   3
Output: true
```

**Example 2:**

```
Input:
    5
   / \
  1   4
     / \
    3   6
Output: false
Explanation: Input: [5,1,4,null,null,3,6].
     the value of root node is 5, but its right child has value 4.
```

## Hints

- 如果使用前序遍历来遍历树，元素的顺序是正确的，这是否表明树实际上是有序的？有重复元素会发生什么？如果允许重复元素，它们必须位于特定的一边（通常是左边）。
- 作为一个二叉搜索树，并不是说每个节点都满足left.value <= current.value < right就够了。左边的每个节点必须小于当前节点，该节点还必须小于右边的所有节点。
- 如果左边的每个节点必须小于或等于当前节点，那么这就等于左边最大的节点必须小于或等于当前节点。
- 相比于根据leftTree.max和rightTree.min来验证当前节点的值，我们可以翻转逻辑吗？验证左子树的节点以确保其小于current.value。
- 把checkBST函数当作一个递归函数，保证每个节点在允许范围内(最小, 最大)。首先，这个范围是无限的。当我们遍历左边，最小的是负无穷大，最大的是root.value。你能实现这个递归函数，并且随着遍历而适当调整这些范围吗？

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        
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
    bool isValidBST(TreeNode* root) {
        
    }
};
```
