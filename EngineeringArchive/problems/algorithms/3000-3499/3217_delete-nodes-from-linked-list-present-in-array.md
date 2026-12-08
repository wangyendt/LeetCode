---
id: "3217"
slug: "delete-nodes-from-linked-list-present-in-array"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","linked-list"]
ac_rate: 67.17565657863344
likes: 41
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/delete-nodes-from-linked-list-present-in-array/"
leetcode_com_url: "https://leetcode.com/problems/delete-nodes-from-linked-list-present-in-array/"
---

# 3217. 从链表中移除在数组中存在的节点 / Delete Nodes From Linked List Present in Array

## 中文题目

给你一个整数数组 `nums` 和一个链表的头节点 `head`。从链表中**移除**所有存在于 `nums` 中的节点后，返回修改后的链表的头节点。

**示例 1：**

**输入：** nums = \[1,2,3\], head = \[1,2,3,4,5\]

**输出：** \[4,5\]

**解释：**

**![](https://assets.leetcode.com/uploads/2024/06/11/linkedlistexample0.png)**

移除数值为 1, 2 和 3 的节点。

**示例 2：**

**输入：** nums = \[1\], head = \[1,2,1,2,1,2\]

**输出：** \[2,2,2\]

**解释：**

![](https://assets.leetcode.com/uploads/2024/06/11/linkedlistexample1.png)

移除数值为 1 的节点。

**示例 3：**

**输入：** nums = \[5\], head = \[1,2,3,4\]

**输出：** \[1,2,3,4\]

**解释：**

**![](https://assets.leetcode.com/uploads/2024/06/11/linkedlistexample2.png)**

链表中不存在值为 5 的节点。

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 105`
- `nums` 中的所有元素都是唯一的。
- 链表中的节点数在 `[1, 105]` 的范围内。
- `1 <= Node.val <= 105`
- 输入保证链表中至少有一个值没有在 `nums` 中出现过。

## English Statement

You are given an array of integers `nums` and the `head` of a linked list. Return the `head` of the modified linked list after **removing** all nodes from the linked list that have a value that exists in `nums`.

**Example 1:**

**Input:** nums = \[1,2,3\], head = \[1,2,3,4,5\]

**Output:** \[4,5\]

**Explanation:**

**![](https://assets.leetcode.com/uploads/2024/06/11/linkedlistexample0.png)**

Remove the nodes with values 1, 2, and 3.

**Example 2:**

**Input:** nums = \[1\], head = \[1,2,1,2,1,2\]

**Output:** \[2,2,2\]

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/06/11/linkedlistexample1.png)

Remove the nodes with value 1.

**Example 3:**

**Input:** nums = \[5\], head = \[1,2,3,4\]

**Output:** \[1,2,3,4\]

**Explanation:**

**![](https://assets.leetcode.com/uploads/2024/06/11/linkedlistexample2.png)**

No node has value 5.

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 105`
- All elements in `nums` are unique.
- The number of nodes in the given list is in the range `[1, 105]`.
- `1 <= Node.val <= 105`
- The input is generated such that there is at least one node in the linked list that has a value not present in `nums`.

## Hints

- Add all elements of `nums` into a Set.
- Scan the list to check if the current element should be deleted by checking the Set.

## Similar Questions

- [移除链表元素](https://leetcode.cn/problems/remove-linked-list-elements/) (Easy)
- [删除链表中的节点](https://leetcode.cn/problems/delete-node-in-a-linked-list/) (Medium)
- [从链表中移除节点](https://leetcode.cn/problems/remove-nodes-from-linked-list/) (Medium)

## Python3 Starter Code

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def modifiedList(self, nums: List[int], head: Optional[ListNode]) -> Optional[ListNode]:
        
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
    ListNode* modifiedList(vector<int>& nums, ListNode* head) {
        
    }
};
```
