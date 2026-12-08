---
id: "508"
slug: "most-frequent-subtree-sum"
difficulty: "Medium"
category: "Algorithms"
tags: ["tree","depth-first-search","hash-table","binary-tree","dp-on-trees"]
ac_rate: 76.56342127381983
likes: 279
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/most-frequent-subtree-sum/"
leetcode_com_url: "https://leetcode.com/problems/most-frequent-subtree-sum/"
---

# 508. 出现次数最多的子树元素和 / Most Frequent Subtree Sum

## 中文题目

给你一个二叉树的根结点 `root` ，请返回出现次数最多的子树元素和。如果有多个元素出现的次数相同，返回所有出现次数最多的子树元素和（不限顺序）。

一个结点的 **「子树元素和」** 定义为以该结点为根的二叉树上所有结点的元素之和（包括结点本身）。

**示例 1：**

![](https://assets.leetcode.com/uploads/2021/04/24/freq1-tree.jpg)

```
输入: root = [5,2,-3]
输出: [2,-3,4]
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2021/04/24/freq2-tree.jpg)

```
输入: root = [5,2,-5]
输出: [2]
```

**提示:**

- 节点数在 `[1, 104]` 范围内
- `-105 <= Node.val <= 105`

## English Statement

Given the `root` of a binary tree, return the most frequent **subtree sum**. If there is a tie, return all the values with the highest frequency in any order.

The **subtree sum** of a node is defined as the sum of all the node values formed by the subtree rooted at that node (including the node itself).

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/04/24/freq1-tree.jpg)

```
Input: root = [5,2,-3]
Output: [2,-3,4]
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2021/04/24/freq2-tree.jpg)

```
Input: root = [5,2,-5]
Output: [2]
```

**Constraints:**

- The number of nodes in the tree is in the range `[1, 104]`.
- `-105 <= Node.val <= 105`

## Hints

_No hints available._

## Similar Questions

- [另一棵树的子树](https://leetcode.cn/problems/subtree-of-another-tree/) (Easy)
- [值等于子节点值之和的节点数量](https://leetcode.cn/problems/count-nodes-equal-to-sum-of-descendants/) (Medium)

## Python3 Starter Code

```python
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findFrequentTreeSum(self, root: TreeNode | None) -> list[int]:
        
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
    vector<int> findFrequentTreeSum(TreeNode* root) {
        
    }
};
```
