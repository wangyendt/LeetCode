---
id: "206"
slug: "reverse-linked-list"
difficulty: "Easy"
category: "Algorithms"
tags: ["recursion","linked-list"]
ac_rate: 76.56595467564523
likes: 4230
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/reverse-linked-list/"
leetcode_com_url: "https://leetcode.com/problems/reverse-linked-list/"
---

# 206. 反转链表 / Reverse Linked List

## 中文题目

给你单链表的头节点 `head` ，请你反转链表，并返回反转后的链表。

**示例 1：**

![](https://assets.leetcode.com/uploads/2021/02/19/rev1ex1.jpg)

```
输入：head = [1,2,3,4,5]
输出：[5,4,3,2,1]
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2021/02/19/rev1ex2.jpg)

```
输入：head = [1,2]
输出：[2,1]
```

**示例 3：**

```
输入：head = []
输出：[]
```

**提示：**

- 链表中节点的数目范围是 `[0, 5000]`
- `-5000 <= Node.val <= 5000`

**进阶：**链表可以选用迭代或递归方式完成反转。你能否用两种方法解决这道题？

## English Statement

Given the `head` of a singly linked list, reverse the list, and return *the reversed list*.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/02/19/rev1ex1.jpg)

```
Input: head = [1,2,3,4,5]
Output: [5,4,3,2,1]
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2021/02/19/rev1ex2.jpg)

```
Input: head = [1,2]
Output: [2,1]
```

**Example 3:**

```
Input: head = []
Output: []
```

**Constraints:**

- The number of nodes in the list is the range `[0, 5000]`.
- `-5000 <= Node.val <= 5000`

**Follow up:** A linked list can be reversed either iteratively or recursively. Could you implement both?

## Hints

_No hints available._

## Similar Questions

- [反转链表 II](https://leetcode.cn/problems/reverse-linked-list-ii/) (Medium)
- [上下翻转二叉树](https://leetcode.cn/problems/binary-tree-upside-down/) (Medium)
- [回文链表](https://leetcode.cn/problems/palindrome-linked-list/) (Easy)
- [反转偶数长度组的节点](https://leetcode.cn/problems/reverse-nodes-in-even-length-groups/) (Medium)
- [链表最大孪生和](https://leetcode.cn/problems/maximum-twin-sum-of-a-linked-list/) (Medium)
- [从链表中移除节点](https://leetcode.cn/problems/remove-nodes-from-linked-list/) (Medium)
- [在链表中插入最大公约数](https://leetcode.cn/problems/insert-greatest-common-divisors-in-linked-list/) (Medium)

## Python3 Starter Code

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        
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
    ListNode* reverseList(ListNode* head) {
        
    }
};
```
