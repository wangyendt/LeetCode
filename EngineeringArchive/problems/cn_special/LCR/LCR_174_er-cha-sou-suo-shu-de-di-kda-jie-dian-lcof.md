---
id: "LCR 174"
slug: "er-cha-sou-suo-shu-de-di-kda-jie-dian-lcof"
difficulty: "Easy"
category: "Algorithms"
tags: ["tree","depth-first-search","binary-search-tree","binary-tree"]
ac_rate: 76.48792646271022
likes: 428
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/er-cha-sou-suo-shu-de-di-kda-jie-dian-lcof/"
leetcode_com_url: "https://leetcode.com/problems/er-cha-sou-suo-shu-de-di-kda-jie-dian-lcof/"
---

# LCR 174. 寻找二叉搜索树中的目标节点

## 中文题目

某公司组织架构以二叉搜索树形式记录，节点值为处于该职位的员工编号。请返回第 `cnt` 大的员工编号。

**示例 1：**

![](https://pic.leetcode.cn/1695101634-kzHKZW-image.png)

```
输入：root = [7, 3, 9, 1, 5], cnt = 2
       7
      / \
     3   9
    / \
   1   5
输出：7
```

**示例 2：**

![](https://pic.leetcode.cn/1695101636-ESZtLa-image.png)

```
输入: root = [10, 5, 15, 2, 7, null, 20, 1, null, 6, 8], cnt = 4
       10
      / \
     5   15
    / \    \
   2   7    20
  /   / \ 
 1   6   8
输出: 8
```

**提示：**

- 1 ≤ cnt ≤ 二叉搜索树元素个数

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
    def findTargetNode(self, root: Optional[TreeNode], cnt: int) -> int:
        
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
    int findTargetNode(TreeNode* root, int cnt) {
        
    }
};
```
