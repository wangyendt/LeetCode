---
id: "24"
slug: "swap-nodes-in-pairs"
difficulty: "Medium"
category: "Algorithms"
tags: ["recursion","linked-list"]
ac_rate: 75.0595969951227
likes: 2702
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/swap-nodes-in-pairs/"
leetcode_com_url: "https://leetcode.com/problems/swap-nodes-in-pairs/"
---

# 24. 两两交换链表中的节点 / Swap Nodes in Pairs

## 中文题目

给你一个链表，两两交换其中相邻的节点，并返回交换后链表的头节点。你必须在不修改节点内部的值的情况下完成本题（即，只能进行节点交换）。

**示例 1：**

![](https://assets.leetcode.com/uploads/2020/10/03/swap_ex1.jpg)

```
输入：head = [1,2,3,4]
输出：[2,1,4,3]
```

**示例 2：**

```
输入：head = []
输出：[]
```

**示例 3：**

```
输入：head = [1]
输出：[1]
```

**提示：**

- 链表中节点的数目在范围 `[0, 100]` 内
- `0 <= Node.val <= 100`

## English Statement

Given a linked list, swap every two adjacent nodes and return its head. You must solve the problem without modifying the values in the list's nodes (i.e., only nodes themselves may be changed.)

**Example 1:**

**Input:** head = \[1,2,3,4\]

**Output:** \[2,1,4,3\]

**Explanation:**

![](https://assets.leetcode.com/uploads/2020/10/03/swap_ex1.jpg)

**Example 2:**

**Input:** head = \[\]

**Output:** \[\]

**Example 3:**

**Input:** head = \[1\]

**Output:** \[1\]

**Example 4:**

**Input:** head = \[1,2,3\]

**Output:** \[2,1,3\]

**Constraints:**

- The number of nodes in the list is in the range `[0, 100]`.
- `0 <= Node.val <= 100`

## Hints

_No hints available._

## Similar Questions

- [K 个一组翻转链表](https://leetcode.cn/problems/reverse-nodes-in-k-group/) (Hard)
- [交换链表中的节点](https://leetcode.cn/problems/swapping-nodes-in-a-linked-list/) (Medium)

## Python3 Starter Code

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapPairs(self, head: ListNode | None) -> ListNode | None:
        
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
    ListNode* swapPairs(ListNode* head) {
        
    }
};
```
