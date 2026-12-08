---
id: "2487"
slug: "remove-nodes-from-linked-list"
difficulty: "Medium"
category: "Algorithms"
tags: ["stack","recursion","linked-list","monotonic-stack"]
ac_rate: 75.46610710184174
likes: 161
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/remove-nodes-from-linked-list/"
leetcode_com_url: "https://leetcode.com/problems/remove-nodes-from-linked-list/"
---

# 2487. 从链表中移除节点 / Remove Nodes From Linked List

## 中文题目

给你一个链表的头节点 `head` 。

移除每个右侧有一个更大数值的节点。

返回修改后链表的头节点 `head` 。

**示例 1：**

![](https://assets.leetcode.com/uploads/2022/10/02/drawio.png)

```
输入：head = [5,2,13,3,8]
输出：[13,8]
解释：需要移除的节点是 5 ，2 和 3 。
- 节点 13 在节点 5 右侧。
- 节点 13 在节点 2 右侧。
- 节点 8 在节点 3 右侧。
```

**示例 2：**

```
输入：head = [1,1,1,1]
输出：[1,1,1,1]
解释：每个节点的值都是 1 ，所以没有需要移除的节点。
```

**提示：**

- 给定列表中的节点数目在范围 `[1, 105]` 内
- `1 <= Node.val <= 105`

## English Statement

You are given the `head` of a linked list.

Remove every node which has a node with a greater value anywhere to the right side of it.

Return *the* `head` *of the modified linked list.*

**Example 1:**

![](https://assets.leetcode.com/uploads/2022/10/02/drawio.png)

```
Input: head = [5,2,13,3,8]
Output: [13,8]
Explanation: The nodes that should be removed are 5, 2 and 3.
- Node 13 is to the right of node 5.
- Node 13 is to the right of node 2.
- Node 8 is to the right of node 3.
```

**Example 2:**

```
Input: head = [1,1,1,1]
Output: [1,1,1,1]
Explanation: Every node has value 1, so no nodes are removed.
```

**Constraints:**

- The number of the nodes in the given list is in the range `[1, 105]`.
- `1 <= Node.val <= 105`

## Hints

- Iterate on nodes in reversed order.
- When iterating in reversed order, save the maximum value that was passed before.

## Similar Questions

- [反转链表](https://leetcode.cn/problems/reverse-linked-list/) (Easy)
- [删除链表中的节点](https://leetcode.cn/problems/delete-node-in-a-linked-list/) (Medium)
- [下一个更大元素 I](https://leetcode.cn/problems/next-greater-element-i/) (Easy)
- [从链表中移除在数组中存在的节点](https://leetcode.cn/problems/delete-nodes-from-linked-list-present-in-array/) (Medium)

## Python3 Starter Code

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNodes(self, head: ListNode | None) -> ListNode | None:
        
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
    ListNode* removeNodes(ListNode* head) {
        
    }
};
```
