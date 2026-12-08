---
id: "145"
slug: "binary-tree-postorder-traversal"
difficulty: "Easy"
category: "Algorithms"
tags: ["stack","tree","depth-first-search","binary-tree"]
ac_rate: 77.94601383319014
likes: 1296
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/binary-tree-postorder-traversal/"
leetcode_com_url: "https://leetcode.com/problems/binary-tree-postorder-traversal/"
---

# 145. 二叉树的后序遍历 / Binary Tree Postorder Traversal

## 中文题目

给你一棵二叉树的根节点 `root` ，返回其节点值的 **后序遍历** 。

**示例 1：**

**输入：**root = \[1,null,2,3\]

**输出：**\[3,2,1\]

**解释：**

![](https://assets.leetcode.com/uploads/2024/08/29/screenshot-2024-08-29-202743.png)

**示例 2：**

**输入：**root = \[1,2,3,4,5,null,8,null,null,6,7,9\]

**输出：**\[4,6,7,5,2,9,8,3,1\]

**解释：**

![](https://assets.leetcode.com/uploads/2024/08/29/tree_2.png)

**示例 3：**

**输入：**root = \[\]

**输出：**\[\]

**示例 4：**

**输入：**root = \[1\]

**输出：**\[1\]

**提示：**

- 树中节点的数目在范围 `[0, 100]` 内
- `-100 <= Node.val <= 100`

**进阶：**递归算法很简单，你可以通过迭代算法完成吗？

## English Statement

Given the `root` of a binary tree, return *the postorder traversal of its nodes' values*.

**Example 1:**

**Input:** root = \[1,null,2,3\]

**Output:** \[3,2,1\]

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/08/29/screenshot-2024-08-29-202743.png)

**Example 2:**

**Input:** root = \[1,2,3,4,5,null,8,null,null,6,7,9\]

**Output:** \[4,6,7,5,2,9,8,3,1\]

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/08/29/tree_2.png)

**Example 3:**

**Input:** root = \[\]

**Output:** \[\]

**Example 4:**

**Input:** root = \[1\]

**Output:** \[1\]

**Constraints:**

- The number of the nodes in the tree is in the range `[0, 100]`.
- `-100 <= Node.val <= 100`

**Follow up:** Recursive solution is trivial, could you do it iteratively?

## Hints

_No hints available._

## Similar Questions

- [二叉树的中序遍历](https://leetcode.cn/problems/binary-tree-inorder-traversal/) (Easy)
- [N 叉树的后序遍历](https://leetcode.cn/problems/n-ary-tree-postorder-traversal/) (Easy)
- [到达首都的最少油耗](https://leetcode.cn/problems/minimum-fuel-cost-to-report-to-the-capital/) (Medium)

## Python3 Starter Code

```python
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        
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
    vector<int> postorderTraversal(TreeNode* root) {
        
    }
};
```
