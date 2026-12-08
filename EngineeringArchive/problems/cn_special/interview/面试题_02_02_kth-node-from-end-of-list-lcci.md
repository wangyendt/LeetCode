---
id: "面试题 02.02"
slug: "kth-node-from-end-of-list-lcci"
difficulty: "Easy"
category: "LCCI"
tags: ["linked-list","two-pointers"]
ac_rate: 76.2426955839172
likes: 161
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/kth-node-from-end-of-list-lcci/"
leetcode_com_url: "https://leetcode.com/problems/kth-node-from-end-of-list-lcci/"
---

# 面试题 02.02. 返回倒数第 k 个节点 / Kth Node From End of List LCCI

## 中文题目

实现一种算法，找出单向链表中倒数第 k 个节点。返回该节点的值。

**注意：**本题相对原题稍作改动

**示例：**

```
输入： 1->2->3->4->5 和 k = 2
输出： 4
```

**说明：**

给定的 *k* 保证是有效的。

## English Statement

Implement an algorithm to find the kth to last element of a singly linked list. Return the value of the element.

**Note:** This problem is slightly different from the original one in the book.

**Example:**

```
Input:  1->2->3->4->5 和 k = 2
Output:  4
```

**Note:**

k is always valid.

## Hints

- 如果你知道链表大小，会怎么样？找到最后第k个元素和找到第x个元素有何区别？
- 如果你不知道链表的大小，你能计算它吗？这将如何影响运行时间？
- 尝试用递归法实现。如果你能找到(k − 1)到最后一个元素，可以找到第k个元素吗？
- 你可能会发现返回多个值大有用处。有些语言不直接支持这一点，但基本上使用任何语言都有解决方法。这些解决方法有哪些？
- 你能通过递归做到吗？想象一下，如果有两个指针指向相邻节点，它们通过链表以相同的速度移动。当一个到达链表的结尾时，另一个在哪里？

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def kthToLast(self, head: Optional[ListNode], k: int) -> int:
        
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
    int kthToLast(ListNode* head, int k) {
        
    }
};
```
