---
id: "2583"
slug: "kth-largest-sum-in-a-binary-tree"
difficulty: "Medium"
category: "Algorithms"
tags: ["tree","breadth-first-search","binary-tree","sorting"]
ac_rate: 54.367201426024955
likes: 48
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/kth-largest-sum-in-a-binary-tree/"
leetcode_com_url: "https://leetcode.com/problems/kth-largest-sum-in-a-binary-tree/"
---

# 2583. 二叉树中的第 K 大层和 / Kth Largest Sum in a Binary Tree

## 中文题目

给你一棵二叉树的根节点 `root` 和一个正整数 `k` 。

树中的 **层和** 是指 **同一层** 上节点值的总和。

返回树中第 `k` 大的层和（不一定不同）。如果树少于 `k` 层，则返回 `-1` 。

**注意**，如果两个节点与根节点的距离相同，则认为它们在同一层。

**示例 1：**

![](https://assets.leetcode.com/uploads/2022/12/14/binaryytreeedrawio-2.png)

```
输入：root = [5,8,9,2,1,3,7,4,6], k = 2
输出：13
解释：树中每一层的层和分别是：
- Level 1: 5
- Level 2: 8 + 9 = 17
- Level 3: 2 + 1 + 3 + 7 = 13
- Level 4: 4 + 6 = 10
第 2 大的层和等于 13 。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2022/12/14/treedrawio-3.png)

```
输入：root = [1,2,null,3], k = 1
输出：3
解释：最大的层和是 3 。
```

**提示：**

- 树中的节点数为 `n`
- `2 <= n <= 105`
- `1 <= Node.val <= 106`
- `1 <= k <= n`

## English Statement

You are given the `root` of a binary tree and a positive integer `k`.

The **level sum** in the tree is the sum of the values of the nodes that are on the **same** level.

Return *the* `kth` ***largest** level sum in the tree (not necessarily distinct)*. If there are fewer than `k` levels in the tree, return `-1`.

**Note** that two nodes are on the same level if they have the same distance from the root.

**Example 1:**

![](https://assets.leetcode.com/uploads/2022/12/14/binaryytreeedrawio-2.png)

```
Input: root = [5,8,9,2,1,3,7,4,6], k = 2
Output: 13
Explanation: The level sums are the following:
- Level 1: 5.
- Level 2: 8 + 9 = 17.
- Level 3: 2 + 1 + 3 + 7 = 13.
- Level 4: 4 + 6 = 10.
The 2nd largest level sum is 13.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2022/12/14/treedrawio-3.png)

```
Input: root = [1,2,null,3], k = 1
Output: 3
Explanation: The largest level sum is 3.
```

**Constraints:**

- The number of nodes in the tree is `n`.
- `2 <= n <= 105`
- `1 <= Node.val <= 106`
- `1 <= k <= n`

## Hints

- Find the sum of values of nodes on each level and return the kth largest one.
- To find the sum of the values of nodes on each level, you can use a DFS or BFS algorithm to traverse the tree and keep track of the level of each node.

## Similar Questions

- [二叉树的前序遍历](https://leetcode.cn/problems/binary-tree-preorder-traversal/) (Easy)
- [最大层内元素和](https://leetcode.cn/problems/maximum-level-sum-of-a-binary-tree/) (Medium)
- [找到具有最小和的树的层数](https://leetcode.cn/problems/find-the-level-of-tree-with-minimum-sum/) (Medium)

## Python3 Starter Code

```python
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def kthLargestLevelSum(self, root: Optional[TreeNode], k: int) -> int:
        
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
    long long kthLargestLevelSum(TreeNode* root, int k) {
        
    }
};
```
