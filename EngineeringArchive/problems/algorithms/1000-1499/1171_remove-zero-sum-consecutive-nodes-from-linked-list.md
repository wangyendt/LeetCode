---
id: "1171"
slug: "remove-zero-sum-consecutive-nodes-from-linked-list"
difficulty: "Medium"
category: "Algorithms"
tags: ["hash-table","linked-list"]
ac_rate: 53.89248186219077
likes: 362
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/remove-zero-sum-consecutive-nodes-from-linked-list/"
leetcode_com_url: "https://leetcode.com/problems/remove-zero-sum-consecutive-nodes-from-linked-list/"
---

# 1171. 从链表中删去总和值为零的连续节点 / Remove Zero Sum Consecutive Nodes from Linked List

## 中文题目

给你一个链表的头节点 `head`，请你编写代码，反复删去链表中由 **总和** 值为 `0` 的连续节点组成的序列，直到不存在这样的序列为止。

删除完毕后，请你返回最终结果链表的头节点。

你可以返回任何满足题目要求的答案。

（注意，下面示例中的所有序列，都是对 `ListNode` 对象序列化的表示。）

**示例 1：**

```
输入：head = [1,2,-3,3,1]
输出：[3,1]
提示：答案 [1,2,1] 也是正确的。
```

**示例 2：**

```
输入：head = [1,2,3,-3,4]
输出：[1,2,4]
```

**示例 3：**

```
输入：head = [1,2,3,-3,-2]
输出：[1]
```

**提示：**

- 给你的链表中可能有 `1` 到 `1000` 个节点。
- 对于链表中的每个节点，节点的值：`-1000 <= node.val <= 1000`.

## English Statement

Given the `head` of a linked list, we repeatedly delete consecutive sequences of nodes that sum to `0` until there are no such sequences.

After doing so, return the head of the final linked list. You may return any such answer.

(Note that in the examples below, all sequences are serializations of `ListNode` objects.)

**Example 1:**

```
Input: head = [1,2,-3,3,1]
Output: [3,1]
Note: The answer [1,2,1] would also be accepted.
```

**Example 2:**

```
Input: head = [1,2,3,-3,4]
Output: [1,2,4]
```

**Example 3:**

```
Input: head = [1,2,3,-3,-2]
Output: [1]
```

**Constraints:**

- The given linked list will contain between `1` and `1000` nodes.
- Each node in the linked list has `-1000 <= node.val <= 1000`.

## Hints

- Convert the linked list into an array.
- While you can find a non-empty subarray with sum = 0, erase it.
- Convert the array into a linked list.

## Similar Questions

- [删除链表 M 个节点之后的 N 个节点](https://leetcode.cn/problems/delete-n-nodes-after-m-nodes-of-a-linked-list/) (Easy)

## Python3 Starter Code

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeZeroSumSublists(self, head: ListNode | None) -> ListNode | None:
        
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
    ListNode* removeZeroSumSublists(ListNode* head) {
        
    }
};
```
