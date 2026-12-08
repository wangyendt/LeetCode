---
id: "面试题 04.06"
slug: "successor-lcci"
difficulty: "Medium"
category: "LCCI"
tags: ["tree","depth-first-search","binary-search-tree","binary-tree"]
ac_rate: 62.81157809226559
likes: 244
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/successor-lcci/"
leetcode_com_url: "https://leetcode.com/problems/successor-lcci/"
---

# 面试题 04.06. 后继者 / Successor LCCI

## 中文题目

设计一个算法，找出二叉搜索树中指定节点的“下一个”节点（也即中序后继）。

如果指定节点没有对应的“下一个”节点，则返回`null`。

**示例 1：**

```
输入：root = [2,1,3], p = 1

  2
 / \
1   3

输出：2
```

**示例 2：**

```
输入：root = [5,3,6,2,4,null,null,1], p = 6

      5
     / \
    3   6
   / \
  2   4
 /   
1

输出：null
```

## English Statement

Write an algorithm to find the "next" node (i.e., in-order successor) of a given node in a binary search tree.

Return `null` if there's no "next" node for the given node.

**Example 1:**

```
Input: root = [2,1,3], p = 1

  2
 / \
1   3

Output: 2
```

**Example 2:**

```
Input: root = [5,3,6,2,4,null,null,1], p = 6

      5
     / \
    3   6
   / \
  2   4
 /   
1

Output: null
```

## Hints

- 想想中序遍历是如何工作的，并尝试对其进行“逆向工程”。
- 这只是逻辑方法中的一步：一个特定节点的后继节点是右子树的最左节点。如果没有右子树呢？

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def inorderSuccessor(self, root: TreeNode, p: TreeNode) -> TreeNode:
```

## C++ Starter Code

```cpp
/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode(int x) : val(x), left(NULL), right(NULL) {}
 * };
 */
class Solution {
public:
    TreeNode* inorderSuccessor(TreeNode* root, TreeNode* p) {

    }
};
```
