---
id: "144"
slug: "binary-tree-preorder-traversal"
difficulty: "Easy"
category: "Algorithms"
tags: ["stack","tree","depth-first-search","binary-tree"]
ac_rate: 73.50082749664143
likes: 1424
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/binary-tree-preorder-traversal/"
leetcode_com_url: "https://leetcode.com/problems/binary-tree-preorder-traversal/"
---

# 144. 二叉树的前序遍历 / Binary Tree Preorder Traversal

## 中文题目

给你二叉树的根节点 `root` ，返回它节点值的 **前序** 遍历。

**示例 1：**

**输入：**root = \[1,null,2,3\]

**输出：**\[1,2,3\]

**解释：**

![](https://assets.leetcode.com/uploads/2024/08/29/screenshot-2024-08-29-202743.png)

**示例 2：**

**输入：**root = \[1,2,3,4,5,null,8,null,null,6,7,9\]

**输出：**\[1,2,4,5,6,7,3,8,9\]

**解释：**

![](https://assets.leetcode.com/uploads/2024/08/29/tree_2.png)

**示例 3：**

**输入：**root = \[\]

**输出：**\[\]

**示例 4：**

**输入：**root = \[1\]

**输出：**\[1\]

**提示：**

- 树中节点数目在范围 `[0, 100]` 内
- `-100 <= Node.val <= 100`

**进阶：**递归算法很简单，你可以通过迭代算法完成吗？

## English Statement

Given the `root` of a binary tree, return *the preorder traversal of its nodes' values*.

**Example 1:**

**Input:** root = \[1,null,2,3\]

**Output:** \[1,2,3\]

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/08/29/screenshot-2024-08-29-202743.png)

**Example 2:**

**Input:** root = \[1,2,3,4,5,null,8,null,null,6,7,9\]

**Output:** \[1,2,4,5,6,7,3,8,9\]

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/08/29/tree_2.png)

**Example 3:**

**Input:** root = \[\]

**Output:** \[\]

**Example 4:**

**Input:** root = \[1\]

**Output:** \[1\]

**Constraints:**

- The number of nodes in the tree is in the range `[0, 100]`.
- `-100 <= Node.val <= 100`

**Follow up:** Recursive solution is trivial, could you do it iteratively?

## Hints

_No hints available._

## Similar Questions

- [二叉树的中序遍历](https://leetcode.cn/problems/binary-tree-inorder-traversal/) (Easy)
- [验证二叉搜索树的前序遍历序列](https://leetcode.cn/problems/verify-preorder-sequence-in-binary-search-tree/) (Medium)
- [N 叉树的前序遍历](https://leetcode.cn/problems/n-ary-tree-preorder-traversal/) (Easy)
- [二叉树中的第 K 大层和](https://leetcode.cn/problems/kth-largest-sum-in-a-binary-tree/) (Medium)

## Python3 Starter Code

```python
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        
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
    vector<int> preorderTraversal(TreeNode* root) {
        
    }
};
```
