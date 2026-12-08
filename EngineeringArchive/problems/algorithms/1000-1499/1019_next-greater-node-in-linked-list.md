---
id: "1019"
slug: "next-greater-node-in-linked-list"
difficulty: "Medium"
category: "Algorithms"
tags: ["stack","array","linked-list","monotonic-stack"]
ac_rate: 67.32423320450621
likes: 387
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/next-greater-node-in-linked-list/"
leetcode_com_url: "https://leetcode.com/problems/next-greater-node-in-linked-list/"
---

# 1019. 链表中的下一个更大节点 / Next Greater Node In Linked List

## 中文题目

给定一个长度为 `n` 的链表 `head`

对于列表中的每个节点，查找下一个 **更大节点** 的值。也就是说，对于每个节点，找到它旁边的第一个节点的值，这个节点的值 **严格大于** 它的值。

返回一个整数数组 `answer` ，其中 `answer[i]` 是第 `i` 个节点( **从1开始** )的下一个更大的节点的值。如果第 `i` 个节点没有下一个更大的节点，设置 `answer[i] = 0` 。

**示例 1：**

![](https://assets.leetcode.com/uploads/2021/08/05/linkedlistnext1.jpg)

```
输入：head = [2,1,5]
输出：[5,5,0]
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2021/08/05/linkedlistnext2.jpg)

```
输入：head = [2,7,4,3,5]
输出：[7,0,5,5,0]
```

**提示：**

- 链表中节点数为 `n`
- `1 <= n <= 104`
- `1 <= Node.val <= 109`

## English Statement

You are given the `head` of a linked list with `n` nodes.

For each node in the list, find the value of the **next greater node**. That is, for each node, find the value of the first node that is next to it and has a **strictly larger** value than it.

Return an integer array `answer` where `answer[i]` is the value of the next greater node of the `ith` node (**1-indexed**). If the `ith` node does not have a next greater node, set `answer[i] = 0`.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/08/05/linkedlistnext1.jpg)

```
Input: head = [2,1,5]
Output: [5,5,0]
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2021/08/05/linkedlistnext2.jpg)

```
Input: head = [2,7,4,3,5]
Output: [7,0,5,5,0]
```

**Constraints:**

- The number of nodes in the list is `n`.
- `1 <= n <= 104`
- `1 <= Node.val <= 109`

## Hints

- We can use a stack that stores nodes in monotone decreasing order of value. When we see a node\_j with a larger value, every node\_i in the stack has next\_larger(node\_i) = node\_j .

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
    def nextLargerNodes(self, head: Optional[ListNode]) -> List[int]:
        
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
    vector<int> nextLargerNodes(ListNode* head) {
        
    }
};
```
