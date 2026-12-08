---
id: "606"
slug: "construct-string-from-binary-tree"
difficulty: "Medium"
category: "Algorithms"
tags: ["tree","depth-first-search","string","binary-tree"]
ac_rate: 62.14195507308684
likes: 427
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/construct-string-from-binary-tree/"
leetcode_com_url: "https://leetcode.com/problems/construct-string-from-binary-tree/"
---

# 606. 根据二叉树创建字符串 / Construct String from Binary Tree

## 中文题目

给定二叉树的根节点 `root`，你的任务是按照一组特定的格式规则创建该树的字符串表示。该表示应基于二叉树的前序遍历，并且必须遵循以下规则：

- **节点表示**：树中的每个节点都应使用其整数值表示。
- **子节点的括号表示**：如果一个节点至少有一个子节点（左子节点或右子节点），则其子节点应使用括号表示。具体来说：

  - 如果一个节点存在左子节点，则应将左子节点的表示放在括号中，并紧跟在当前节点的值之后。
  - 如果一个节点存在右子节点，则也应将右子节点的表示放在括号中。右子节点对应的括号应位于左子节点对应括号之后。
- **省略空括号**：最终的树字符串表示中，应省略所有空括号对（即 `()`），但有一种特殊情况除外：当一个节点存在右子节点但不存在左子节点时，必须保留一对空括号，以表示左子节点缺失。这样可以保证字符串表示与原二叉树结构之间的一一对应关系。

  总而言之，当一个节点只有左子节点或者没有任何子节点时，应省略空括号对。但是，当一个节点只有右子节点而没有左子节点时，必须在右子节点的表示之前添加一对空括号，以准确表示树的结构。

**示例 1：**

![](https://assets.leetcode.com/uploads/2021/05/03/cons1-tree.jpg)

```
输入： root = [1,2,3,4]
输出： "1(2(4))(3)"
解释： 原本需要表示为 "1(2(4)())(3()())"，但需要省略所有空括号对。因此最终得到 "1(2(4))(3)"。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2021/05/03/cons2-tree.jpg)

```
输入： root = [1,2,3,null,4]
输出： "1(2()(4))(3)"
解释： 与第一个示例基本相同，不同之处在于 2 后面的 () 是必须保留的，因为它表示节点 2 不存在左子节点，但存在右子节点。
```

**提示：**

- 树中节点的数量范围为 `[1, 104]`。
- `-1000 <= Node.val <= 1000`

## English Statement

Given the `root` node of a binary tree, your task is to create a string representation of the tree following a specific set of formatting rules. The representation should be based on a preorder traversal of the binary tree and must adhere to the following guidelines:

- **Node Representation**: Each node in the tree should be represented by its integer value.
- **Parentheses for Children**: If a node has at least one child (either left or right), its children should be represented inside parentheses. Specifically:

  - If a node has a left child, the value of the left child should be enclosed in parentheses immediately following the node's value.
  - If a node has a right child, the value of the right child should also be enclosed in parentheses. The parentheses for the right child should follow those of the left child.
- **Omitting Empty Parentheses**: Any empty parentheses pairs (i.e., `()`) should be omitted from the final string representation of the tree, with one specific exception: when a node has a right child but no left child. In such cases, you must include an empty pair of parentheses to indicate the absence of the left child. This ensures that the one-to-one mapping between the string representation and the original binary tree structure is maintained.

  In summary, empty parentheses pairs should be omitted when a node has only a left child or no children. However, when a node has a right child but no left child, an empty pair of parentheses must precede the representation of the right child to reflect the tree's structure accurately.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/05/03/cons1-tree.jpg)

```
Input: root = [1,2,3,4]
Output: "1(2(4))(3)"
Explanation: Originally, it needs to be "1(2(4)())(3()())", but you need to omit all the empty parenthesis pairs. And it will be "1(2(4))(3)".
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2021/05/03/cons2-tree.jpg)

```
Input: root = [1,2,3,null,4]
Output: "1(2()(4))(3)"
Explanation: Almost the same as the first example, except the () after 2 is necessary to indicate the absence of a left child for 2 and the presence of a right child.
```

**Constraints:**

- The number of nodes in the tree is in the range `[1, 104]`.
- `-1000 <= Node.val <= 1000`

## Hints

_No hints available._

## Similar Questions

- [从字符串生成二叉树](https://leetcode.cn/problems/construct-binary-tree-from-string/) (Medium)
- [寻找重复的子树](https://leetcode.cn/problems/find-duplicate-subtrees/) (Medium)

## Python3 Starter Code

```python
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def tree2str(self, root: Optional[TreeNode]) -> str:
        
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
    string tree2str(TreeNode* root) {
        
    }
};
```
