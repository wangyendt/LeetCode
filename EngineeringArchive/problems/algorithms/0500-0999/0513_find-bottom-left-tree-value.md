---
id: "513"
slug: "find-bottom-left-tree-value"
difficulty: "Medium"
category: "Algorithms"
tags: ["tree","depth-first-search","breadth-first-search","binary-tree"]
ac_rate: 73.93530991765259
likes: 666
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-bottom-left-tree-value/"
leetcode_com_url: "https://leetcode.com/problems/find-bottom-left-tree-value/"
---

# 513. 找树左下角的值 / Find Bottom Left Tree Value

## 中文题目

给定一个二叉树的 **根节点** `root`。

请找出该二叉树的 **最底层 最左边** 节点的值。

**示例 1:**

![](https://assets.leetcode.com/uploads/2020/12/14/tree1.jpg)

```
输入：root = [2,1,3]
输出：1
解释：最后一行是 [1, 3]，因此最左边的值是 1。
```

**示例 2:**

![](https://assets.leetcode.com/uploads/2020/12/14/tree2.jpg)

```
输入：[1,2,3,4,null,5,6,null,null,7]
输出：7
解释：最后一层只有节点 7。
```

**提示:**

- 二叉树的节点个数的范围是 `[1, 104]`
- `-231 <= Node.val <= 231 - 1`

## English Statement

You are given the `root` of a binary tree.

Return the **leftmost** value in the **last** row of the tree.

**Example 1:**

![](https://assets.leetcode.com/uploads/2020/12/14/tree1.jpg)

```
Input: root = [2,1,3]
Output: 1
Explanation: The last row is [1,3], so the leftmost value is 1.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2020/12/14/tree2.jpg)

```
Input: root = [1,2,3,4,null,5,6,null,null,7]
Output: 7
Explanation: The last row contains only the node 7.
```

**Constraints:**

- The number of nodes in the tree is in the range `[1, 104]`.
- `-231 <= Node.val <= 231 - 1`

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
    def findBottomLeftValue(self, root: TreeNode | None) -> int:
        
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
    int findBottomLeftValue(TreeNode* root) {
        
    }
};
```
