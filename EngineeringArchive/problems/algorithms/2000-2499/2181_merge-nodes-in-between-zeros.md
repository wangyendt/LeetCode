---
id: "2181"
slug: "merge-nodes-in-between-zeros"
difficulty: "Medium"
category: "Algorithms"
tags: ["linked-list","simulation"]
ac_rate: 86.45726714431935
likes: 92
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/merge-nodes-in-between-zeros/"
leetcode_com_url: "https://leetcode.com/problems/merge-nodes-in-between-zeros/"
---

# 2181. 合并零之间的节点 / Merge Nodes in Between Zeros

## 中文题目

给你一个链表的头节点 `head` ，该链表包含由 `0` 分隔开的一连串整数。链表的 **开端** 和 **末尾** 的节点都满足 `Node.val == 0` 。

对于每两个相邻的 `0` ，请你将它们之间的所有节点合并成一个节点，其值是所有已合并节点的值之和。然后将所有 `0` 移除，修改后的链表不应该含有任何 `0` 。

返回修改后链表的头节点 `head` 。

**示例 1：  
 ![](https://assets.leetcode.com/uploads/2022/02/02/ex1-1.png)**

```
输入：head = [0,3,1,0,4,5,2,0]
输出：[4,11]
解释：
上图表示输入的链表。修改后的链表包含：
- 标记为绿色的节点之和：3 + 1 = 4
- 标记为红色的节点之和：4 + 5 + 2 = 11
```

**示例 2：  
 ![](https://assets.leetcode.com/uploads/2022/02/02/ex2-1.png)**

```
输入：head = [0,1,0,3,0,2,2,0]
输出：[1,3,4]
解释：
上图表示输入的链表。修改后的链表包含：
- 标记为绿色的节点之和：1 = 1
- 标记为红色的节点之和：3 = 3
- 标记为黄色的节点之和：2 + 2 = 4
```

**提示：**

- 列表中的节点数目在范围 `[3, 2 * 105]` 内
- `0 <= Node.val <= 1000`
- **不** 存在连续两个 `Node.val == 0` 的节点
- 链表的 **开端** 和 **末尾** 节点都满足 `Node.val == 0`

## English Statement

You are given the `head` of a linked list, which contains a series of integers **separated** by `0`'s. The **beginning** and **end** of the linked list will have `Node.val == 0`.

For **every** two consecutive `0`'s, **merge** all the nodes lying in between them into a single node whose value is the **sum** of all the merged nodes. The modified list should not contain any `0`'s.

Return *the* `head` *of the modified linked list*.

**Example 1:**

![](https://assets.leetcode.com/uploads/2022/02/02/ex1-1.png)

```
Input: head = [0,3,1,0,4,5,2,0]
Output: [4,11]
Explanation: 
The above figure represents the given linked list. The modified list contains
- The sum of the nodes marked in green: 3 + 1 = 4.
- The sum of the nodes marked in red: 4 + 5 + 2 = 11.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2022/02/02/ex2-1.png)

```
Input: head = [0,1,0,3,0,2,2,0]
Output: [1,3,4]
Explanation: 
The above figure represents the given linked list. The modified list contains
- The sum of the nodes marked in green: 1 = 1.
- The sum of the nodes marked in red: 3 = 3.
- The sum of the nodes marked in yellow: 2 + 2 = 4.
```

**Constraints:**

- The number of nodes in the list is in the range `[3, 2 * 105]`.
- `0 <= Node.val <= 1000`
- There are **no** two consecutive nodes with `Node.val == 0`.
- The **beginning** and **end** of the linked list have `Node.val == 0`.

## Hints

- How can you use two pointers to modify the original list into the new list?
- Have a pointer traverse the entire linked list, while another pointer looks at a node that is currently being modified.
- Keep on summing the values of the nodes between the traversal pointer and the modifying pointer until the former comes across a ‘0’. In that case, the modifying pointer is incremented to modify the next node.
- Do not forget to have the next pointer of the final node of the modified list point to null.

## Similar Questions

- [链表组件](https://leetcode.cn/problems/linked-list-components/) (Medium)

## Python3 Starter Code

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeNodes(self, head: ListNode | None) -> ListNode | None:
        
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
    ListNode* mergeNodes(ListNode* head) {
        
    }
};
```
