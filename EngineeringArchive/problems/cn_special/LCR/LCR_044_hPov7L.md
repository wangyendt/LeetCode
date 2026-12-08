---
id: "LCR 044"
slug: "hPov7L"
difficulty: "Medium"
category: "Algorithms"
tags: ["tree","depth-first-search","breadth-first-search","binary-tree"]
ac_rate: 65.71560055223193
likes: 58
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/hPov7L/"
leetcode_com_url: "https://leetcode.com/problems/hPov7L/"
---

# LCR 044. 在每个树行中找最大值

## 中文题目

给定一棵二叉树的根节点 `root` ，请找出该二叉树中每一层的最大值。

**示例 1：**

```
输入: root = [1,3,2,5,3,null,9]
输出: [1,3,9]
解释:
          1
         / \
        3   2
       / \   \  
      5   3   9 
```

**示例 2：**

```
输入: root = [1,2,3]
输出: [1,3]
解释:
          1
         / \
        2   3
```

**示例 3：**

```
输入: root = [1]
输出: [1]
```

**示例 4：**

```
输入: root = [1,null,2]
输出: [1,2]
解释:      
           1 
            \
             2     
```

**示例 5：**

```
输入: root = []
输出: []
```

**提示：**

- 二叉树的节点个数的范围是 `[0,104]`
- `-231 <= Node.val <= 231 - 1`

注意：本题与主站 515 题相同： [https://leetcode.cn/problems/find-largest-value-in-each-tree-row/](https://leetcode.cn/problems/find-largest-value-in-each-tree-row/)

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
    def largestValues(self, root: TreeNode) -> List[int]:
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
    vector<int> largestValues(TreeNode* root) {

    }
};
```
