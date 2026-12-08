---
id: "2095"
slug: "delete-the-middle-node-of-a-linked-list"
difficulty: "Medium"
category: "Algorithms"
tags: ["linked-list","two-pointers"]
ac_rate: 60.83967208266934
likes: 124
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/delete-the-middle-node-of-a-linked-list/"
leetcode_com_url: "https://leetcode.com/problems/delete-the-middle-node-of-a-linked-list/"
---

# 2095. 删除链表的中间节点 / Delete the Middle Node of a Linked List

## 中文题目

给你一个链表的头节点 `head` 。**删除** 链表的 **中间节点** ，并返回修改后的链表的头节点 `head` 。

长度为 `n` 链表的中间节点是从头数起第 `⌊n / 2⌋` 个节点（下标从 **0** 开始），其中 `⌊x⌋` 表示小于或等于 `x` 的最大整数。

- 对于 `n` = `1`、`2`、`3`、`4` 和 `5` 的情况，中间节点的下标分别是 `0`、`1`、`1`、`2` 和 `2` 。

**示例 1：**

![](https://assets.leetcode.com/uploads/2021/11/16/eg1drawio.png)

```
输入：head = [1,3,4,7,1,2,6]
输出：[1,3,4,1,2,6]
解释：
上图表示给出的链表。节点的下标分别标注在每个节点的下方。
由于 n = 7 ，值为 7 的节点 3 是中间节点，用红色标注。
返回结果为移除节点后的新链表。 
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2021/11/16/eg2drawio.png)

```
输入：head = [1,2,3,4]
输出：[1,2,4]
解释：
上图表示给出的链表。
对于 n = 4 ，值为 3 的节点 2 是中间节点，用红色标注。
```

**示例 3：**

![](https://assets.leetcode.com/uploads/2021/11/16/eg3drawio.png)

```
输入：head = [2,1]
输出：[2]
解释：
上图表示给出的链表。
对于 n = 2 ，值为 1 的节点 1 是中间节点，用红色标注。
值为 2 的节点 0 是移除节点 1 后剩下的唯一一个节点。
```

**提示：**

- 链表中节点的数目在范围 `[1, 105]` 内
- `1 <= Node.val <= 105`

## English Statement

You are given the `head` of a linked list. **Delete** the **middle node**, and return *the* `head` *of the modified linked list*.

The **middle node** of a linked list of size `n` is the `⌊n / 2⌋th` node from the **start** using **0-based indexing**, where `⌊x⌋` denotes the largest integer less than or equal to `x`.

- For `n` = `1`, `2`, `3`, `4`, and `5`, the middle nodes are `0`, `1`, `1`, `2`, and `2`, respectively.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/11/16/eg1drawio.png)

```
Input: head = [1,3,4,7,1,2,6]
Output: [1,3,4,1,2,6]
Explanation:
The above figure represents the given linked list. The indices of the nodes are written below.
Since n = 7, node 3 with value 7 is the middle node, which is marked in red.
We return the new list after removing this node. 
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2021/11/16/eg2drawio.png)

```
Input: head = [1,2,3,4]
Output: [1,2,4]
Explanation:
The above figure represents the given linked list.
For n = 4, node 2 with value 3 is the middle node, which is marked in red.
```

**Example 3:**

![](https://assets.leetcode.com/uploads/2021/11/16/eg3drawio.png)

```
Input: head = [2,1]
Output: [2]
Explanation:
The above figure represents the given linked list.
For n = 2, node 1 with value 1 is the middle node, which is marked in red.
Node 0 with value 2 is the only node remaining after removing node 1.
```

**Constraints:**

- The number of nodes in the list is in the range `[1, 105]`.
- `1 <= Node.val <= 105`

## Hints

- If a point with a speed s moves n units in a given time, a point with speed 2 \* s will move 2 \* n units at the same time. Can you use this to find the middle node of a linked list?
- If you are given the middle node, the node before it, and the node after it, how can you modify the linked list?

## Similar Questions

- [删除链表的倒数第 N 个结点](https://leetcode.cn/problems/remove-nth-node-from-end-of-list/) (Medium)
- [重排链表](https://leetcode.cn/problems/reorder-list/) (Medium)
- [移除链表元素](https://leetcode.cn/problems/remove-linked-list-elements/) (Easy)
- [链表的中间结点](https://leetcode.cn/problems/middle-of-the-linked-list/) (Easy)

## Python3 Starter Code

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteMiddle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        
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
    ListNode* deleteMiddle(ListNode* head) {
        
    }
};
```
