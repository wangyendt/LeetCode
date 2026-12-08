---
id: "LCR 175"
slug: "er-cha-shu-de-shen-du-lcof"
difficulty: "Easy"
category: "Algorithms"
tags: ["tree","depth-first-search","breadth-first-search","binary-tree"]
ac_rate: 79.10971485315171
likes: 282
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/er-cha-shu-de-shen-du-lcof/"
leetcode_com_url: "https://leetcode.com/problems/er-cha-shu-de-shen-du-lcof/"
---

# LCR 175. 计算二叉树的深度

## 中文题目

某公司架构以二叉树形式记录，请返回该公司的层级数。

**示例 1：**

![](https://pic.leetcode.cn/1695101942-FSrxqu-image.png)

```
输入：root = [1, 2, 2, 3, null, null, 5, 4, null, null, 4]
输出: 4
解释: 上面示例中的二叉树的最大深度是 4，沿着路径 1 -> 2 -> 3 -> 4 或 1 -> 2 -> 5 -> 4 到达叶节点的最长路径上有 4 个节点。
```

**提示：**

- `节点总数 <= 10000`

注意：本题与主站 104 题相同：[https://leetcode.cn/problems/maximum-depth-of-binary-tree/](https://leetcode.cn/problems/maximum-depth-of-binary-tree/)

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
    def calculateDepth(self, root: Optional[TreeNode]) -> int:
        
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
    int calculateDepth(TreeNode* root) {
        
    }
};
```
