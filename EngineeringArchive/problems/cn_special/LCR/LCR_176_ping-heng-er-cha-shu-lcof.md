---
id: "LCR 176"
slug: "ping-heng-er-cha-shu-lcof"
difficulty: "Easy"
category: "Algorithms"
tags: ["tree","depth-first-search","binary-tree"]
ac_rate: 59.545866343631786
likes: 407
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/ping-heng-er-cha-shu-lcof/"
leetcode_com_url: "https://leetcode.com/problems/ping-heng-er-cha-shu-lcof/"
---

# LCR 176. 判断是否为平衡二叉树

## 中文题目

输入一棵二叉树的根节点，判断该树是不是平衡二叉树。如果某二叉树中任意节点的左右子树的深度相差不超过1，那么它就是一棵平衡二叉树。

**示例 1：**

```
输入：root = [3,9,20,null,null,15,7]
输出：true 
解释：如下图
```

![](https://pic.leetcode.cn/1695102431-vbmWJn-image.png)  
   
 **示例 2：**

```
输入：root = [1,2,2,3,3,null,null,4,4]
输出：false
解释：如下图
```

![](https://pic.leetcode.cn/1695102434-WlaxCo-image.png)

**提示：**

- `0 <= 树的结点个数 <= 10000`

注意：本题与主站 110 题相同：[https://leetcode.cn/problems/balanced-binary-tree/](https://leetcode.cn/problems/balanced-binary-tree/)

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
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        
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
    bool isBalanced(TreeNode* root) {
        
    }
};
```
