---
id: "1932"
slug: "merge-bsts-to-create-single-bst"
difficulty: "Hard"
category: "Algorithms"
tags: ["tree","depth-first-search","binary-search-tree","array","hash-table","binary-tree"]
ac_rate: 36.33232888506242
likes: 41
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/merge-bsts-to-create-single-bst/"
leetcode_com_url: "https://leetcode.com/problems/merge-bsts-to-create-single-bst/"
---

# 1932. 合并多棵二叉搜索树 / Merge BSTs to Create Single BST

## 中文题目

给你 `n` 个 **二叉搜索树的根节点** ，存储在数组 `trees` 中（**下标从 0 开始**），对应 `n` 棵不同的二叉搜索树。`trees` 中的每棵二叉搜索树 **最多有 3 个节点** ，且不存在值相同的两个根节点。在一步操作中，将会完成下述步骤：

- 选择两个 **不同的** 下标 `i` 和 `j` ，要求满足在 `trees[i]` 中的某个 **叶节点** 的值等于 `trees[j]` 的 **根节点的值** 。
- 用 `trees[j]` 替换 `trees[i]` 中的那个叶节点。
- 从 `trees` 中移除 `trees[j]` 。

如果在执行 `n - 1` 次操作后，能形成一棵有效的二叉搜索树，则返回结果二叉树的 **根节点** ；如果无法构造一棵有效的二叉搜索树*，*返回 `null` 。

二叉搜索树是一种二叉树，且树中每个节点均满足下述属性：

- 任意节点的左子树中的值都 **严格小于** 此节点的值。
- 任意节点的右子树中的值都 **严格大于** 此节点的值。

叶节点是不含子节点的节点。

**示例 1：**

![](https://assets.leetcode.com/uploads/2021/06/08/d1.png)

```
输入：trees = [[2,1],[3,2,5],[5,4]]
输出：[3,2,5,1,null,4]
解释：
第一步操作中，选出 i=1 和 j=0 ，并将 trees[0] 合并到 trees[1] 中。
删除 trees[0] ，trees = [[3,2,5,1],[5,4]] 。

在第二步操作中，选出 i=0 和 j=1 ，将 trees[1] 合并到 trees[0] 中。
删除 trees[1] ，trees = [[3,2,5,1,null,4]] 。

结果树如上图所示，为一棵有效的二叉搜索树，所以返回该树的根节点。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2021/06/08/d2.png)

```
输入：trees = [[5,3,8],[3,2,6]]
输出：[]
解释：
选出 i=0 和 j=1 ，然后将 trees[1] 合并到 trees[0] 中。
删除 trees[1] ，trees = [[5,3,8,2,6]] 。

结果树如上图所示。仅能执行一次有效的操作，但结果树不是一棵有效的二叉搜索树，所以返回 null 。
```

**示例 3：**

![](https://assets.leetcode.com/uploads/2021/06/08/d3.png)

```
输入：trees = [[5,4],[3]]
输出：[]
解释：无法执行任何操作。
```

**提示：**

- `n == trees.length`
- `1 <= n <= 5 * 104`
- 每棵树中节点数目在范围 `[1, 3]` 内。
- 输入数据的每个节点可能有子节点但不存在子节点的子节点
- `trees` 中不存在两棵树根节点值相同的情况。
- 输入中的所有树都是 **有效的二叉树搜索树** 。
- `1 <= TreeNode.val <= 5 * 104`.

## English Statement

You are given `n` **BST (binary search tree) root nodes** for `n` separate BSTs stored in an array `trees` (**0-indexed**). Each BST in `trees` has **at most 3 nodes**, and no two roots have the same value. In one operation, you can:

- Select two **distinct** indices `i` and `j` such that the value stored at one of the **leaves** of `trees[i]` is equal to the **root value** of `trees[j]`.
- Replace the leaf node in `trees[i]` with `trees[j]`.
- Remove `trees[j]` from `trees`.

Return *the **root** of the resulting BST if it is possible to form a valid BST after performing* `n - 1` *operations, or* `null` *if it is impossible to create a valid BST*.

A BST (binary search tree) is a binary tree where each node satisfies the following property:

- Every node in the node's left subtree has a value **strictly less** than the node's value.
- Every node in the node's right subtree has a value **strictly greater** than the node's value.

A leaf is a node that has no children.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/06/08/d1.png)

```
Input: trees = [[2,1],[3,2,5],[5,4]]
Output: [3,2,5,1,null,4]
Explanation:
In the first operation, pick i=1 and j=0, and merge trees[0] into trees[1].
Delete trees[0], so trees = [[3,2,5,1],[5,4]].

In the second operation, pick i=0 and j=1, and merge trees[1] into trees[0].
Delete trees[1], so trees = [[3,2,5,1,null,4]].

The resulting tree, shown above, is a valid BST, so return its root.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2021/06/08/d2.png)

```
Input: trees = [[5,3,8],[3,2,6]]
Output: []
Explanation:
Pick i=0 and j=1 and merge trees[1] into trees[0].
Delete trees[1], so trees = [[5,3,8,2,6]].

The resulting tree is shown above. This is the only valid operation that can be performed, but the resulting tree is not a valid BST, so return null.
```

**Example 3:**

![](https://assets.leetcode.com/uploads/2021/06/08/d3.png)

```
Input: trees = [[5,4],[3]]
Output: []
Explanation: It is impossible to perform any operations.
```

**Constraints:**

- `n == trees.length`
- `1 <= n <= 5 * 104`
- The number of nodes in each tree is in the range `[1, 3]`.
- Each node in the input may have children but no grandchildren.
- No two roots of `trees` have the same value.
- All the trees in the input are **valid BSTs**.
- `1 <= TreeNode.val <= 5 * 104`.

## Hints

- Is it possible to have multiple leaf nodes with the same values?
- How many possible positions are there for each tree?
- The root value of the final tree does not occur as a value in any of the leaves of the original tree.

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
    def canMerge(self, trees: List[TreeNode]) -> Optional[TreeNode]:
        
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
    TreeNode* canMerge(vector<TreeNode*>& trees) {
        
    }
};
```
