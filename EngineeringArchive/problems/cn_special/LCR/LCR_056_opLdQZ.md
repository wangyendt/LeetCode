---
id: "LCR 056"
slug: "opLdQZ"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","sliding-window"]
ac_rate: 74.22469062173849
likes: 75
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/opLdQZ/"
leetcode_com_url: "https://leetcode.com/problems/opLdQZ/"
---

# LCR 056. 两数之和 IV - 输入二叉搜索树

## 中文题目

给定一个二叉搜索树的 **根节点** `root` 和一个整数 `k` , 请判断该二叉搜索树中是否存在两个节点它们的值之和等于 `k` 。假设二叉搜索树中节点的值均唯一。

**示例 1：**

```
输入: root = [8,6,10,5,7,9,11], k = 12
输出: true
解释: 节点 5 和节点 7 之和等于 12
```

**示例 2：**

```
输入: root = [8,6,10,5,7,9,11], k = 22
输出: false
解释: 不存在两个节点值之和为 22 的节点
```

**提示：**

- 二叉树的节点个数的范围是 `[1, 104]`.
- `-104 <= Node.val <= 104`
- `root` 为二叉搜索树
- `-105 <= k <= 105`

注意：本题与主站 653 题相同： [https://leetcode.cn/problems/two-sum-iv-input-is-a-bst/](https://leetcode.cn/problems/two-sum-iv-input-is-a-bst/)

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
    def findTarget(self, root: TreeNode, k: int) -> bool:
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
    bool findTarget(TreeNode* root, int k) {

    }
};
```
