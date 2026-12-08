---
id: "2816"
slug: "double-a-number-represented-as-a-linked-list"
difficulty: "Medium"
category: "Algorithms"
tags: ["stack","linked-list","math"]
ac_rate: 66.61376333164043
likes: 49
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/double-a-number-represented-as-a-linked-list/"
leetcode_com_url: "https://leetcode.com/problems/double-a-number-represented-as-a-linked-list/"
---

# 2816. 翻倍以链表形式表示的数字 / Double a Number Represented as a Linked List

## 中文题目

给你一个 **非空** 链表的头节点 `head` ，表示一个不含前导零的非负数整数。

将链表 **翻倍** 后，返回头节点 `head` 。

**示例 1：**

![](https://assets.leetcode.com/uploads/2023/05/28/example.png)

```
输入：head = [1,8,9]
输出：[3,7,8]
解释：上图中给出的链表，表示数字 189 。返回的链表表示数字 189 * 2 = 378 。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2023/05/28/example2.png)

```
输入：head = [9,9,9]
输出：[1,9,9,8]
解释：上图中给出的链表，表示数字 999 。返回的链表表示数字 999 * 2 = 1998 。
```

**提示：**

- 链表中节点的数目在范围 `[1, 104]` 内
- `0 <= Node.val <= 9`
- 生成的输入满足：链表表示一个不含前导零的数字，除了数字 `0` 本身。

## English Statement

You are given the `head` of a **non-empty** linked list representing a non-negative integer without leading zeroes.

Return *the* `head` *of the linked list after **doubling** it*.

**Example 1:**

![](https://assets.leetcode.com/uploads/2023/05/28/example.png)

```
Input: head = [1,8,9]
Output: [3,7,8]
Explanation: The figure above corresponds to the given linked list which represents the number 189. Hence, the returned linked list represents the number 189 * 2 = 378.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2023/05/28/example2.png)

```
Input: head = [9,9,9]
Output: [1,9,9,8]
Explanation: The figure above corresponds to the given linked list which represents the number 999. Hence, the returned linked list reprersents the number 999 * 2 = 1998. 
```

**Constraints:**

- The number of nodes in the list is in the range `[1, 104]`
- `0 <= Node.val <= 9`
- The input is generated such that the list represents a number that does not have leading zeros, except the number `0` itself.

## Hints

- Traverse the linked list from the least significant digit to the most significant digit and multiply each node's value by 2
- Handle any carry-over digits that may arise during the doubling process.
- If there is a carry-over digit on the most significant digit, create a new node with that value and point it to the start of the given linked list and return it.

## Similar Questions

- [两数相加](https://leetcode.cn/problems/add-two-numbers/) (Medium)
- [给单链表加一](https://leetcode.cn/problems/plus-one-linked-list/) (Medium)

## Python3 Starter Code

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def doubleIt(self, head: Optional[ListNode]) -> Optional[ListNode]:
        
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
    ListNode* doubleIt(ListNode* head) {
        
    }
};
```
