---
id: "109"
slug: "convert-sorted-list-to-binary-search-tree"
difficulty: "Medium"
category: "Algorithms"
tags: ["tree","binary-search-tree","linked-list","divide-and-conquer","binary-tree"]
ac_rate: 77.18307787836204
likes: 985
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/convert-sorted-list-to-binary-search-tree/"
leetcode_com_url: "https://leetcode.com/problems/convert-sorted-list-to-binary-search-tree/"
---

# 109. 有序链表转换二叉搜索树 / Convert Sorted List to Binary Search Tree

## 中文题目

给定一个单链表的头节点 `head` ，其中的元素 **按升序排序** ，将其转换为 平衡 二叉搜索树。

**示例 1:**

![](https://assets.leetcode.com/uploads/2020/08/17/linked.jpg)

```
输入: head = [-10,-3,0,5,9]
输出: [0,-3,9,-10,null,5]
解释: 一个可能的答案是[0，-3,9，-10,null,5]，它表示所示的高度平衡的二叉搜索树。
```

**示例 2:**

```
输入: head = []
输出: []
```

**提示:**

- `head` 中的节点数在`[0, 2 * 104]` 范围内
- `-105 <= Node.val <= 105`

## English Statement

Given the `head` of a singly linked list where elements are sorted in **ascending order**, convert *it to a* ***height-balanced*** *binary search tree*.

**Example 1:**

![](https://assets.leetcode.com/uploads/2020/08/17/linked.jpg)

```
Input: head = [-10,-3,0,5,9]
Output: [0,-3,9,-10,null,5]
Explanation: One possible answer is [0,-3,9,-10,null,5], which represents the shown height balanced BST.
```

**Example 2:**

```
Input: head = []
Output: []
```

**Constraints:**

- The number of nodes in `head` is in the range `[0, 2 * 104]`.
- `-105 <= Node.val <= 105`

## Hints

_No hints available._

## Similar Questions

- [将有序数组转换为二叉搜索树](https://leetcode.cn/problems/convert-sorted-array-to-binary-search-tree/) (Easy)
- [根据描述创建二叉树](https://leetcode.cn/problems/create-binary-tree-from-descriptions/) (Medium)

## Python3 Starter Code

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sortedListToBST(self, head: ListNode | None) -> TreeNode | None:
        
```

## C++ Starter Code

```cpp
/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode() : val(0), next(nullptr) {}
 *     ListNode(int x) : val(x), next(nullptr) {}
 *     ListNode(int x, ListNode *next) : val(x), next(next) {}
 * };
 */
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
    TreeNode* sortedListToBST(ListNode* head) {
        
    }
};
```
