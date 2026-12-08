---
id: "102"
slug: "binary-tree-level-order-traversal"
difficulty: "Medium"
category: "Algorithms"
tags: ["tree","breadth-first-search","binary-tree"]
ac_rate: 70.87739889661937
likes: 2370
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/binary-tree-level-order-traversal/"
leetcode_com_url: "https://leetcode.com/problems/binary-tree-level-order-traversal/"
---

# 102. 二叉树的层序遍历 / Binary Tree Level Order Traversal

## 中文题目

给你二叉树的根节点 `root` ，返回其节点值的 **层序遍历** 。 （即逐层地，从左到右访问所有节点）。

**示例 1：**

![](https://assets.leetcode.com/uploads/2021/02/19/tree1.jpg)

```
输入：root = [3,9,20,null,null,15,7]
输出：[[3],[9,20],[15,7]]
```

**示例 2：**

```
输入：root = [1]
输出：[[1]]
```

**示例 3：**

```
输入：root = []
输出：[]
```

**提示：**

- 树中节点数目在范围 `[0, 2000]` 内
- `-1000 <= Node.val <= 1000`

## English Statement

Given the `root` of a binary tree, return *the level order traversal of its nodes' values*. (i.e., from left to right, level by level).

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/02/19/tree1.jpg)

```
Input: root = [3,9,20,null,null,15,7]
Output: [[3],[9,20],[15,7]]
```

**Example 2:**

```
Input: root = [1]
Output: [[1]]
```

**Example 3:**

```
Input: root = []
Output: []
```

**Constraints:**

- The number of nodes in the tree is in the range `[0, 2000]`.
- `-1000 <= Node.val <= 1000`

## Hints

- Use a queue to perform BFS.

## Similar Questions

- [二叉树的锯齿形层序遍历](https://leetcode.cn/problems/binary-tree-zigzag-level-order-traversal/) (Medium)
- [二叉树的层序遍历 II](https://leetcode.cn/problems/binary-tree-level-order-traversal-ii/) (Medium)
- [二叉树的最小深度](https://leetcode.cn/problems/minimum-depth-of-binary-tree/) (Easy)
- [二叉树的垂直遍历](https://leetcode.cn/problems/binary-tree-vertical-order-traversal/) (Medium)
- [二叉树的层平均值](https://leetcode.cn/problems/average-of-levels-in-binary-tree/) (Easy)
- [N 叉树的层序遍历](https://leetcode.cn/problems/n-ary-tree-level-order-traversal/) (Medium)
- [二叉树的堂兄弟节点](https://leetcode.cn/problems/cousins-in-binary-tree/) (Easy)
- [逐层排序二叉树所需的最少操作数目](https://leetcode.cn/problems/minimum-number-of-operations-to-sort-a-binary-tree-by-level/) (Medium)
- [将节点分成尽可能多的组](https://leetcode.cn/problems/divide-nodes-into-the-maximum-number-of-groups/) (Hard)

## Python3 Starter Code

```python
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        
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
    vector<vector<int>> levelOrder(TreeNode* root) {
        
    }
};
```
