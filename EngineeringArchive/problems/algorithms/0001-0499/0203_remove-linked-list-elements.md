---
id: "203"
slug: "remove-linked-list-elements"
difficulty: "Easy"
category: "Algorithms"
tags: ["recursion","linked-list"]
ac_rate: 59.57462567811935
likes: 1635
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/remove-linked-list-elements/"
leetcode_com_url: "https://leetcode.com/problems/remove-linked-list-elements/"
---

# 203. 移除链表元素 / Remove Linked List Elements

## 中文题目

给你一个链表的头节点 `head` 和一个整数 `val` ，请你删除链表中所有满足 `Node.val == val` 的节点，并返回 **新的头节点** 。

**示例 1：**

![](https://assets.leetcode.com/uploads/2021/03/06/removelinked-list.jpg)

```
输入：head = [1,2,6,3,4,5,6], val = 6
输出：[1,2,3,4,5]
```

**示例 2：**

```
输入：head = [], val = 1
输出：[]
```

**示例 3：**

```
输入：head = [7,7,7,7], val = 7
输出：[]
```

**提示：**

- 列表中的节点数目在范围 `[0, 104]` 内
- `1 <= Node.val <= 50`
- `0 <= val <= 50`

## English Statement

Given the `head` of a linked list and an integer `val`, remove all the nodes of the linked list that has `Node.val == val`, and return *the new head*.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/03/06/removelinked-list.jpg)

```
Input: head = [1,2,6,3,4,5,6], val = 6
Output: [1,2,3,4,5]
```

**Example 2:**

```
Input: head = [], val = 1
Output: []
```

**Example 3:**

```
Input: head = [7,7,7,7], val = 7
Output: []
```

**Constraints:**

- The number of nodes in the list is in the range `[0, 104]`.
- `1 <= Node.val <= 50`
- `0 <= val <= 50`

## Hints

_No hints available._

## Similar Questions

- [移除元素](https://leetcode.cn/problems/remove-element/) (Easy)
- [删除链表中的节点](https://leetcode.cn/problems/delete-node-in-a-linked-list/) (Medium)
- [删除链表的中间节点](https://leetcode.cn/problems/delete-the-middle-node-of-a-linked-list/) (Medium)
- [从链表中移除在数组中存在的节点](https://leetcode.cn/problems/delete-nodes-from-linked-list-present-in-array/) (Medium)
- [将双链表转换为数组 I](https://leetcode.cn/problems/convert-doubly-linked-list-to-array-i/) (Easy)
- [将双链表转换为数组 II](https://leetcode.cn/problems/convert-doubly-linked-list-to-array-ii/) (Medium)

## Python3 Starter Code

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeElements(self, head: ListNode | None, val: int) -> ListNode | None:
        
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
class Solution {
public:
    ListNode* removeElements(ListNode* head, int val) {
        
    }
};
```
