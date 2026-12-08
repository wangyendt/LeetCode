---
id: "1305"
slug: "all-elements-in-two-binary-search-trees"
difficulty: "Medium"
category: "Algorithms"
tags: ["tree","depth-first-search","binary-search-tree","binary-tree","sorting"]
ac_rate: 78.22950377562029
likes: 198
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/all-elements-in-two-binary-search-trees/"
leetcode_com_url: "https://leetcode.com/problems/all-elements-in-two-binary-search-trees/"
---

# 1305. 两棵二叉搜索树中的所有元素 / All Elements in Two Binary Search Trees

## 中文题目

给你 `root1` 和 `root2` 这两棵二叉搜索树。请你返回一个列表，其中包含 **两棵树** 中的所有整数并按 **升序** 排序。.

**示例 1：**

![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2019/12/29/q2-e1.png)

```
输入：root1 = [2,1,4], root2 = [1,0,3]
输出：[0,1,1,2,3,4]
```

**示例 2：**

![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2019/12/29/q2-e5-.png)

```
输入：root1 = [1,null,8], root2 = [8,1]
输出：[1,1,8,8]
```

**提示：**

- 每棵树的节点数在 `[0, 5000]` 范围内
- `-105 <= Node.val <= 105`

## English Statement

Given two binary search trees `root1` and `root2`, return *a list containing all the integers from both trees sorted in **ascending** order*.

**Example 1:**

![](https://assets.leetcode.com/uploads/2019/12/18/q2-e1.png)

```
Input: root1 = [2,1,4], root2 = [1,0,3]
Output: [0,1,1,2,3,4]
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2019/12/18/q2-e5-.png)

```
Input: root1 = [1,null,8], root2 = [8,1]
Output: [1,1,8,8]
```

**Constraints:**

- The number of nodes in each tree is in the range `[0, 5000]`.
- `-105 <= Node.val <= 105`

## Hints

- Traverse the first tree in list1 and the second tree in list2.
- Merge the two trees in one list and sort it.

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
    def getAllElements(self, root1: TreeNode | None, root2: TreeNode | None) -> list[int]:
        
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
    vector<int> getAllElements(TreeNode* root1, TreeNode* root2) {
        
    }
};
```
