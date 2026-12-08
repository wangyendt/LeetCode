---
id: "3319"
slug: "k-th-largest-perfect-subtree-size-in-binary-tree"
difficulty: "Medium"
category: "Algorithms"
tags: ["tree","depth-first-search","binary-tree","sorting"]
ac_rate: 64.51417704011065
likes: 18
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/k-th-largest-perfect-subtree-size-in-binary-tree/"
leetcode_com_url: "https://leetcode.com/problems/k-th-largest-perfect-subtree-size-in-binary-tree/"
---

# 3319. 第 K 大的完美二叉子树的大小 / K-th Largest Perfect Subtree Size in Binary Tree

## 中文题目

给你一棵 **二叉树** 的根节点 `root` 和一个整数`k`。

返回第 `k` 大的 **完美二叉****子树** 的大小，如果不存在则返回 `-1`。

**完美二叉树** 是指所有叶子节点都在同一层级的树，且每个父节点恰有两个子节点。

**示例 1：**

**输入：** root = \[5,3,6,5,2,5,7,1,8,null,null,6,8\], k = 2

**输出：** 3

**解释：**

![](https://assets.leetcode.com/uploads/2024/10/14/tmpresl95rp-1.png)

完美二叉子树的根节点在图中以黑色突出显示。它们的大小按非递增顺序排列为 `[3, 3, 1, 1, 1, 1, 1, 1]`。  
 第 `2` 大的完美二叉子树的大小是 3。

**示例 2：**

**输入：** root = \[1,2,3,4,5,6,7\], k = 1

**输出：** 7

**解释：**

![](https://assets.leetcode.com/uploads/2024/10/14/tmp_s508x9e-1.png)

完美二叉子树的大小按非递增顺序排列为 `[7, 3, 3, 1, 1, 1, 1]`。最大的完美二叉子树的大小是 7。

**示例 3：**

**输入：** root = \[1,2,3,null,4\], k = 3

**输出：** -1

**解释：**

![](https://assets.leetcode.com/uploads/2024/10/14/tmp74xnmpj4-1.png)

完美二叉子树的大小按非递增顺序排列为 `[1, 1]`。完美二叉子树的数量少于 3。

**提示：**

- 树中的节点数目在 `[1, 2000]` 范围内。
- `1 <= Node.val <= 2000`
- `1 <= k <= 1024`

## English Statement

You are given the `root` of a **binary tree** and an integer `k`.

Return an integer denoting the size of the `kth` **largest perfect binary** subtree, or `-1` if it doesn't exist.

A **perfect binary tree** is a tree where all leaves are on the same level, and every parent has two children.

**Example 1:**

**Input:** root = \[5,3,6,5,2,5,7,1,8,null,null,6,8\], k = 2

**Output:** 3

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/10/14/tmpresl95rp-1.png)

The roots of the perfect binary subtrees are highlighted in black. Their sizes, in non-increasing order are `[3, 3, 1, 1, 1, 1, 1, 1]`.  
 The `2nd` largest size is 3.

**Example 2:**

**Input:** root = \[1,2,3,4,5,6,7\], k = 1

**Output:** 7

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/10/14/tmp_s508x9e-1.png)

The sizes of the perfect binary subtrees in non-increasing order are `[7, 3, 3, 1, 1, 1, 1]`. The size of the largest perfect binary subtree is 7.

**Example 3:**

**Input:** root = \[1,2,3,null,4\], k = 3

**Output:** -1

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/10/14/tmp74xnmpj4-1.png)

The sizes of the perfect binary subtrees in non-increasing order are `[1, 1]`. There are fewer than 3 perfect binary subtrees.

**Constraints:**

- The number of nodes in the tree is in the range `[1, 2000]`.
- `1 <= Node.val <= 2000`
- `1 <= k <= 1024`

## Hints

- For a subtree to form a perfect binary subtree, its children should also be perfect binary subtrees.
- Check recursively that both the node and its children are perfect binary subtrees.
- Gather all the perfect binary subtrees and return the kth largest.

## Similar Questions

- [平衡二叉树](https://leetcode.cn/problems/balanced-binary-tree/) (Easy)

## Python3 Starter Code

```python
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def kthLargestPerfectSubtree(self, root: Optional[TreeNode], k: int) -> int:
        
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
    int kthLargestPerfectSubtree(TreeNode* root, int k) {
        
    }
};
```
