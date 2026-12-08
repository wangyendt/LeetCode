---
id: "LCR 052"
slug: "NYBBNL"
difficulty: "Easy"
category: "Algorithms"
tags: ["stack","tree","depth-first-search","binary-search-tree","binary-tree"]
ac_rate: 73.68163036627215
likes: 86
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/NYBBNL/"
leetcode_com_url: "https://leetcode.com/problems/NYBBNL/"
---

# LCR 052. 递增顺序搜索树

## 中文题目

给你一棵二叉搜索树，请 **按中序遍历** 将其重新排列为一棵递增顺序搜索树，使树中最左边的节点成为树的根节点，并且每个节点没有左子节点，只有一个右子节点。

**示例 1：**

![](https://assets.leetcode.com/uploads/2020/11/17/ex1.jpg)

```
输入：root = [5,3,6,2,4,null,8,1,null,null,null,7,9]
输出：[1,null,2,null,3,null,4,null,5,null,6,null,7,null,8,null,9]
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2020/11/17/ex2.jpg)

```
输入：root = [5,1,7]
输出：[1,null,5,null,7]
```

**提示：**

- 树中节点数的取值范围是 `[1, 100]`
- `0 <= Node.val <= 1000`

注意：本题与主站 897 题相同： [https://leetcode.cn/problems/increasing-order-search-tree/](https://leetcode.cn/problems/increasing-order-search-tree/)

## English Statement

English description is not available for the problem. Please switch to Chinese.

## Hints

_No hints available._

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
    def increasingBST(self, root: TreeNode) -> TreeNode:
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
    TreeNode* increasingBST(TreeNode* root) {

    }
};
```
