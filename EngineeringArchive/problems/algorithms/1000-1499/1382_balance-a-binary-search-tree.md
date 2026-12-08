---
id: "1382"
slug: "balance-a-binary-search-tree"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","tree","depth-first-search","binary-search-tree","divide-and-conquer","binary-tree"]
ac_rate: 77.86475951161367
likes: 269
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/balance-a-binary-search-tree/"
leetcode_com_url: "https://leetcode.com/problems/balance-a-binary-search-tree/"
---

# 1382. 将二叉搜索树变平衡 / Balance a Binary Search Tree

## 中文题目

给你一棵二叉搜索树，请你返回一棵 **平衡后** 的二叉搜索树，新生成的树应该与原来的树有着相同的节点值。如果有多种构造方法，请你返回任意一种。

如果一棵二叉搜索树中，每个节点的两棵子树高度差不超过 `1` ，我们就称这棵二叉搜索树是 **平衡的** 。

**示例 1：**

![](https://assets.leetcode.com/uploads/2021/08/10/balance1-tree.jpg)

```
输入：root = [1,null,2,null,3,null,4,null,null]
输出：[2,1,3,null,null,null,4]
解释：这不是唯一的正确答案，[3,1,4,null,2,null,null] 也是一个可行的构造方案。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2021/08/10/balanced2-tree.jpg)

```
输入: root = [2,1,3]
输出: [2,1,3]
```

**提示：**

- 树节点的数目在 `[1, 104]` 范围内。
- `1 <= Node.val <= 105`

## English Statement

Given the `root` of a binary search tree, return *a **balanced** binary search tree with the same node values*. If there is more than one answer, return **any of them**.

A binary search tree is **balanced** if the depth of the two subtrees of every node never differs by more than `1`.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/08/10/balance1-tree.jpg)

```
Input: root = [1,null,2,null,3,null,4,null,null]
Output: [2,1,3,null,null,null,4]
Explanation: This is not the only correct answer, [3,1,4,null,2] is also correct.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2021/08/10/balanced2-tree.jpg)

```
Input: root = [2,1,3]
Output: [2,1,3]
```

**Constraints:**

- The number of nodes in the tree is in the range `[1, 104]`.
- `1 <= Node.val <= 105`

## Hints

- Convert the tree to a sorted array using an in-order traversal.
- Construct a new balanced tree from the sorted array recursively.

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
    def balanceBST(self, root: TreeNode | None) -> TreeNode | None:
        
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
    TreeNode* balanceBST(TreeNode* root) {
        
    }
};
```
