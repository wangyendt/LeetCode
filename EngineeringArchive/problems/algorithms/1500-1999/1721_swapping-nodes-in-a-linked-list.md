---
id: "1721"
slug: "swapping-nodes-in-a-linked-list"
difficulty: "Medium"
category: "Algorithms"
tags: ["linked-list","two-pointers"]
ac_rate: 65.42772207758637
likes: 130
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/swapping-nodes-in-a-linked-list/"
leetcode_com_url: "https://leetcode.com/problems/swapping-nodes-in-a-linked-list/"
---

# 1721. 交换链表中的节点 / Swapping Nodes in a Linked List

## 中文题目

给你链表的头节点 `head` 和一个整数 `k` 。

**交换** 链表正数第 `k` 个节点和倒数第 `k` 个节点的值后，返回链表的头节点（链表 **从 1 开始索引**）。

**示例 1：**

![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2021/01/10/linked1.jpg)

```
输入：head = [1,2,3,4,5], k = 2
输出：[1,4,3,2,5]
```

**示例 2：**

```
输入：head = [7,9,6,6,7,8,3,0,9,5], k = 5
输出：[7,9,6,6,8,7,3,0,9,5]
```

**示例 3：**

```
输入：head = [1], k = 1
输出：[1]
```

**示例 4：**

```
输入：head = [1,2], k = 1
输出：[2,1]
```

**示例 5：**

```
输入：head = [1,2,3], k = 2
输出：[1,2,3]
```

**提示：**

- 链表中节点的数目是 `n`
- `1 <= k <= n <= 105`
- `0 <= Node.val <= 100`

## English Statement

You are given the `head` of a linked list, and an integer `k`.

Return *the head of the linked list after **swapping** the values of the* `kth` *node from the beginning and the* `kth` *node from the end (the list is **1-indexed**).*

**Example 1:**

![](https://assets.leetcode.com/uploads/2020/09/21/linked1.jpg)

```
Input: head = [1,2,3,4,5], k = 2
Output: [1,4,3,2,5]
```

**Example 2:**

```
Input: head = [7,9,6,6,7,8,3,0,9,5], k = 5
Output: [7,9,6,6,8,7,3,0,9,5]
```

**Constraints:**

- The number of nodes in the list is `n`.
- `1 <= k <= n <= 105`
- `0 <= Node.val <= 100`

## Hints

- We can traverse the linked list and store the elements in an array.
- Upon conversion to an array, we can swap the required elements by indexing the array.
- We can rebuild the linked list using the order of the elements in the array.

## Similar Questions

- [删除链表的倒数第 N 个结点](https://leetcode.cn/problems/remove-nth-node-from-end-of-list/) (Medium)
- [两两交换链表中的节点](https://leetcode.cn/problems/swap-nodes-in-pairs/) (Medium)
- [K 个一组翻转链表](https://leetcode.cn/problems/reverse-nodes-in-k-group/) (Hard)

## Python3 Starter Code

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapNodes(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        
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
    ListNode* swapNodes(ListNode* head, int k) {
        
    }
};
```
