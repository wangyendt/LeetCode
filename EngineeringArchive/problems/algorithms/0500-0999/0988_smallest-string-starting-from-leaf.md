---
id: "988"
slug: "smallest-string-starting-from-leaf"
difficulty: "Medium"
category: "Algorithms"
tags: ["tree","depth-first-search","string","backtracking","binary-tree"]
ac_rate: 56.07922727101891
likes: 151
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/smallest-string-starting-from-leaf/"
leetcode_com_url: "https://leetcode.com/problems/smallest-string-starting-from-leaf/"
---

# 988. 从叶结点开始的最小字符串 / Smallest String Starting From Leaf

## 中文题目

给定一颗根结点为 `root` 的二叉树，树中的每一个结点都有一个 `[0, 25]` 范围内的值，分别代表字母 `'a'` 到 `'z'`。

返回 ***按字典序最小** 的字符串，该字符串从这棵树的一个叶结点开始，到根结点结束*。

> 注**：**字符串中任何较短的前缀在 **字典序上** 都是 **较小** 的：
>
> - 例如，在字典序上 `"ab"` 比 `"aba"` 要小。叶结点是指没有子结点的结点。

节点的叶节点是没有子节点的节点。

**示例 1：**

**![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2019/02/02/tree1.png)**

```
输入：root = [0,1,2,3,4,3,4]
输出："dba"
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2019/01/30/tree2.png)

```
输入：root = [25,1,3,1,3,0,2]
输出："adz"
```

**示例 3：**

![](https://assets.leetcode.com/uploads/2019/02/01/tree3.png)

```
输入：root = [2,2,1,null,1,0,null,0]
输出："abc"
```

**提示：**

- 给定树的结点数在 `[1, 8500]` 范围内
- `0 <= Node.val <= 25`

## English Statement

You are given the `root` of a binary tree where each node has a value in the range `[0, 25]` representing the letters `'a'` to `'z'`.

Return *the **lexicographically smallest** string that starts at a leaf of this tree and ends at the root*.

As a reminder, any shorter prefix of a string is **lexicographically smaller**.

- For example, `"ab"` is lexicographically smaller than `"aba"`.

A leaf of a node is a node that has no children.

**Example 1:**

![](https://assets.leetcode.com/uploads/2019/01/30/tree1.png)

```
Input: root = [0,1,2,3,4,3,4]
Output: "dba"
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2019/01/30/tree2.png)

```
Input: root = [25,1,3,1,3,0,2]
Output: "adz"
```

**Example 3:**

![](https://assets.leetcode.com/uploads/2019/02/01/tree3.png)

```
Input: root = [2,2,1,null,1,0,null,0]
Output: "abc"
```

**Constraints:**

- The number of nodes in the tree is in the range `[1, 8500]`.
- `0 <= Node.val <= 25`

## Hints

_No hints available._

## Similar Questions

- [求根节点到叶节点数字之和](https://leetcode.cn/problems/sum-root-to-leaf-numbers/) (Medium)
- [二叉树的所有路径](https://leetcode.cn/problems/binary-tree-paths/) (Easy)

## Python3 Starter Code

```python
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def smallestFromLeaf(self, root: Optional[TreeNode]) -> str:
        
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
    string smallestFromLeaf(TreeNode* root) {
        
    }
};
```
