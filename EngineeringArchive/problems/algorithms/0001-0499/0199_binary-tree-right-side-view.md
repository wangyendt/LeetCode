---
id: "199"
slug: "binary-tree-right-side-view"
difficulty: "Medium"
category: "Algorithms"
tags: ["tree","depth-first-search","breadth-first-search","binary-tree"]
ac_rate: 74.05181716945562
likes: 1384
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/binary-tree-right-side-view/"
leetcode_com_url: "https://leetcode.com/problems/binary-tree-right-side-view/"
---

# 199. 二叉树的右视图 / Binary Tree Right Side View

## 中文题目

给定一个二叉树的 **根节点** `root`，想象自己站在它的右侧，按照从顶部到底部的顺序，返回从右侧所能看到的节点值。

**示例 1：**

**输入：**root = \[1,2,3,null,5,null,4\]

**输出：**\[1,3,4\]

**解释：**

![](https://assets.leetcode.com/uploads/2024/11/24/tmpd5jn43fs-1.png)

**示例 2：**

**输入：**root = \[1,2,3,4,null,null,null,5\]

**输出：**\[1,3,4,5\]

**解释：**

![](https://assets.leetcode.com/uploads/2024/11/24/tmpkpe40xeh-1.png)

**示例 3：**

**输入：**root = \[1,null,3\]

**输出：**\[1,3\]

**示例 4：**

**输入：**root = \[\]

**输出：**\[\]

**提示:**

- 二叉树的节点个数的范围是 `[0,100]`
- `-100 <= Node.val <= 100`

## English Statement

Given the `root` of a binary tree, imagine yourself standing on the **right side** of it, return *the values of the nodes you can see ordered from top to bottom*.

**Example 1:**

**Input:** root = \[1,2,3,null,5,null,4\]

**Output:** \[1,3,4\]

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/11/24/tmpd5jn43fs-1.png)

**Example 2:**

**Input:** root = \[1,2,3,4,null,null,null,5\]

**Output:** \[1,3,4,5\]

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/11/24/tmpkpe40xeh-1.png)

**Example 3:**

**Input:** root = \[1,null,3\]

**Output:** \[1,3\]

**Example 4:**

**Input:** root = \[\]

**Output:** \[\]

**Constraints:**

- The number of nodes in the tree is in the range `[0, 100]`.
- `-100 <= Node.val <= 100`

## Hints

_No hints available._

## Similar Questions

- [填充每个节点的下一个右侧节点指针](https://leetcode.cn/problems/populating-next-right-pointers-in-each-node/) (Medium)
- [二叉树的边界](https://leetcode.cn/problems/boundary-of-binary-tree/) (Medium)

## Python3 Starter Code

```python
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        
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
    vector<int> rightSideView(TreeNode* root) {
        
    }
};
```
