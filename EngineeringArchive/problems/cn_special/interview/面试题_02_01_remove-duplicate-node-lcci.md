---
id: "面试题 02.01"
slug: "remove-duplicate-node-lcci"
difficulty: "Easy"
category: "LCCI"
tags: ["hash-table","linked-list","two-pointers"]
ac_rate: 66.43417158483186
likes: 210
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/remove-duplicate-node-lcci/"
leetcode_com_url: "https://leetcode.com/problems/remove-duplicate-node-lcci/"
---

# 面试题 02.01. 移除重复节点 / Remove Duplicate Node LCCI

## 中文题目

编写代码，移除未排序链表中的重复节点。保留最开始出现的节点。

**示例1：**

```
 输入：[1, 2, 3, 3, 2, 1]
 输出：[1, 2, 3]
```

**示例2：**

```
 输入：[1, 1, 1, 1, 2]
 输出：[1, 2]
```

**提示：**

1. 链表长度在\[0, 20000\]范围内。
2. 链表元素在\[0, 20000\]范围内。

**进阶：**

如果不得使用临时缓冲区，该怎么解决？

## English Statement

Write code to remove duplicates from an unsorted linked list.

**Example1:**

```
 Input: [1, 2, 3, 3, 2, 1]
 Output: [1, 2, 3]
```

**Example2:**

```
 Input: [1, 1, 1, 1, 2]
 Output: [1, 2]
```

**Note:**

1. The length of the list is within the range\[0, 20000\].
2. The values of the list elements are within the range \[0, 20000\].

**Follow Up:**

How would you solve this problem if a temporary buffer is not allowed?

## Hints

- 你有没有试过一个散列表？你应该可以通过一次链表遍历做到这一点。
- 没有额外的空间，你需要O(N2)的时间。尝试使用两个指针，其中第二个指针在第一个指针之前搜索。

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
    def removeDuplicateNodes(self, head: Optional[ListNode]) -> Optional[ListNode]:
        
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
    ListNode* removeDuplicateNodes(ListNode* head) {
        
    }
};
```
