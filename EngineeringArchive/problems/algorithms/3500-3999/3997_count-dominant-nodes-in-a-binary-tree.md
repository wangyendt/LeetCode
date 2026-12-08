---
id: "3997"
slug: "count-dominant-nodes-in-a-binary-tree"
difficulty: "Medium"
category: "Algorithms"
tags: ["tree","depth-first-search","binary-tree"]
ac_rate: 80.0705467372134
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-dominant-nodes-in-a-binary-tree/"
leetcode_com_url: "https://leetcode.com/problems/count-dominant-nodes-in-a-binary-tree/"
---

# 3997. 统计二叉树中支配节点的数量 / Count Dominant Nodes in a Binary Tree

## 中文题目

给你一棵 **完全二叉树** 的根节点 `root`。

如果节点 `x` 的值等于以 `x` 为根的子树中所有节点值的 **最大值**，则称节点 `x` 为 **支配节点** 。

返回给定树中 **支配节点** 的数量。

**完全二叉树** 是指除最后一层外，其余各层都被完全填满，并且最后一层的所有节点都尽可能靠左排列的二叉树。

树中以节点 `x` 为根的 **子树** 由节点 `x` 及其所有后代节点组成。

**示例 1：**

![](https://assets.leetcode.com/uploads/2026/06/13/tnew.png)

**输入：** root = \[5,3,8,2,4,7,1\]

**输出：** 5

**解释：**

- 值为 2、4、7 和 1 的叶节点都是支配节点。
- 值为 8 的节点是支配节点，因为它的值是其子树 `[8, 7, 1]` 中的最大值。
- 因此，答案为 5。

**示例 2：**

![](https://assets.leetcode.com/uploads/2026/06/15/t9.png)

**输入：** root = \[1,2,3,1,2\]

**输出：** 4

**解释：**

- 值为 1、2 和 3 的叶节点都是支配节点。
- 子树为 `[2, 1, 2]` 的值为 2 的节点是支配节点，因为它的值是该子树中的最大值。
- 因此，答案为 4。

**提示：**

- 树中的节点数量在范围 `[1, 105]` 内。
- `1 <= Node.val <= 109`
- 保证给定的树是一棵完全二叉树。

## English Statement

You are given the `root` of a complete binary tree.

A node `x` is called **dominant** if its value is equal to the maximum value among all nodes in the subtree rooted at `x`.

Return the number of dominant nodes in the tree.

**Example 1:**

![](https://assets.leetcode.com/uploads/2026/06/13/tnew.png)

**Input:** root = \[5,3,8,2,4,7,1\]

**Output:** 5

**Explanation:**

- The leaf nodes with values 2, 4, 7, and 1 are dominant.
- The node with value 8 is dominant because its value is the maximum value in its subtree `[8, 7, 1]`.
- Thus, the answer is 5.

**Example 2:**

![](https://assets.leetcode.com/uploads/2026/06/15/t9.png)

**Input:** root = \[1,2,3,1,2\]

**Output:** 4

**Explanation:**

- The leaf nodes with values 1, 2, and 3 are dominant.
- The node with value 2 whose subtree is `[2, 1, 2]` is dominant because its value is the maximum value in its subtree.
- Thus, the answer is 4.

**Constraints:**

- The number of nodes in the tree is in the range `[1, 105]`.
- `1 <= Node.val <= 109`
- The tree is guaranteed to be a complete binary tree.

## Hints

- Process the tree using postorder traversal, so both child subtrees are handled before their parent.
- For each node, compute the maximum value in its subtree from its own value and the maximum values returned by its children.
- A node is dominant if its value is equal to this subtree maximum.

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
    def countDominantNodes(self, root: TreeNode | None) -> int:
        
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
    int countDominantNodes(TreeNode* root) {
        
    }
};
```
