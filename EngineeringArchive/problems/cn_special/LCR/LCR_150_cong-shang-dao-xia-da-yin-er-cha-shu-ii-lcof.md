---
id: "LCR 150"
slug: "cong-shang-dao-xia-da-yin-er-cha-shu-ii-lcof"
difficulty: "Easy"
category: "Algorithms"
tags: ["tree","breadth-first-search","binary-tree"]
ac_rate: 68.72191316638278
likes: 326
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/cong-shang-dao-xia-da-yin-er-cha-shu-ii-lcof/"
leetcode_com_url: "https://leetcode.com/problems/cong-shang-dao-xia-da-yin-er-cha-shu-ii-lcof/"
---

# LCR 150. 彩灯装饰记录 II

## 中文题目

一棵圣诞树记作根节点为 `root` 的二叉树，节点值为该位置装饰彩灯的颜色编号。请按照从左到右的顺序返回每一层彩灯编号，每一层的结果记录于一行。

**示例 1：**

![](https://pic.leetcode.cn/1694758674-XYrUiV-%E5%89%91%E6%8C%87%20Offer%2032%20-%20I_%E7%A4%BA%E4%BE%8B1.png)

```
输入：root = [8,17,21,18,null,null,6]
输出：[[8],[17,21],[18,6]]
```

**提示：**

1. `节点总数 <= 1000`

注意：本题与主站 102 题相同：[https://leetcode.cn/problems/binary-tree-level-order-traversal/](https://leetcode.cn/problems/binary-tree-level-order-traversal/)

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
    def decorateRecord(self, root: Optional[TreeNode]) -> List[List[int]]:
        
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
    vector<vector<int>> decorateRecord(TreeNode* root) {
        
    }
};
```
