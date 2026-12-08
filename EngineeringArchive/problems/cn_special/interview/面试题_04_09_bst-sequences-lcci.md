---
id: "面试题 04.09"
slug: "bst-sequences-lcci"
difficulty: "Hard"
category: "LCCI"
tags: ["tree","binary-search-tree","backtracking","binary-tree"]
ac_rate: 50.11060417530762
likes: 130
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/bst-sequences-lcci/"
leetcode_com_url: "https://leetcode.com/problems/bst-sequences-lcci/"
---

# 面试题 04.09. 二叉搜索树序列 / BST Sequences LCCI

## 中文题目

从左向右遍历一个数组，通过不断将其中的元素插入树中可以逐步地生成一棵二叉搜索树。

给定一个由**不同节点**组成的二叉搜索树 `root`，输出所有可能生成此树的数组。

**示例 1：**

```
输入：root = [2,1,3]
输出：[[2,1,3],[2,3,1]]
解释：数组 [2,1,3]、[2,3,1] 均可以通过从左向右遍历元素插入树中形成以下二叉搜索树
       2 
      / \ 
     1   3
```

**示例** **2：**

```
输入：root = [4,1,null,null,3,2]
输出：[[4,1,3,2]]
```

**提示：**

- 二叉搜索树中的节点数在 `[0, 1000]` 的范围内
- `1 <= 节点值 <= 106`
- 用例保证符合要求的数组数量不超过 `5000`

## English Statement

A binary search tree was created by traversing through an array from left to right and inserting each element. Given a binary search tree with distinct elements, print all possible arrays that could have led to this tree.

**Example:**  
 Given the following tree:

```
        2
       / \
      1   3
```

Output:

```
[
   [2,1,3],
   [2,3,1]
]
```

## Hints

- 每个数组中的第一个值是多少？
- 根是每个数组中必须包含的第一个值。相对于右子树中的值，左子树中的值顺序如何？左子树值是否需要在右子树之前插入？
- 左子树值与右子树值之间本质上可以是任何关系。可以在右子树之前插入左子树值，也可以反转（右子树的值在左边）或采用任意其他顺序。
- 把这个分解成子问题。使用递归法。如果你有左右子树的所有可能的序列，那么如何为整个树创建所有可能的序列呢？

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
    def BSTSequences(self, root: Optional[TreeNode]) -> List[List[int]]:
        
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
    vector<vector<int>> BSTSequences(TreeNode* root) {
        
    }
};
```
