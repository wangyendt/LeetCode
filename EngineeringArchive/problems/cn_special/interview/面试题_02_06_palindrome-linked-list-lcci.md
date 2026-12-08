---
id: "面试题 02.06"
slug: "palindrome-linked-list-lcci"
difficulty: "Easy"
category: "LCCI"
tags: ["stack","recursion","linked-list","two-pointers"]
ac_rate: 49.543614115660404
likes: 157
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/palindrome-linked-list-lcci/"
leetcode_com_url: "https://leetcode.com/problems/palindrome-linked-list-lcci/"
---

# 面试题 02.06. 回文链表 / Palindrome Linked List LCCI

## 中文题目

编写一个函数，检查输入的链表是否是回文的。

**示例 1：**

```
输入： 1->2
输出： false 
```

**示例 2：**

```
输入： 1->2->2->1
输出： true 
```

**进阶：**  
 你能否用 O(n) 时间复杂度和 O(1) 空间复杂度解决此题？

## English Statement

Implement a function to check if a linked list is a palindrome.

**Example 1:**

```
Input:  1->2
Output:  false 
```

**Example 2:**

```
Input:  1->2->2->1
Output:  true 
```

**Follow up:**  
 Could you do it in O(n) time and O(1) space?

## Hints

- 回文数在向前写和向后写时是相同的。如果你颠倒链表会怎样？
- 用栈试试。
- 假设你有链表的长度。你可以实现这个递归吗？
- 在递归方法中（我们有链表的长度），中点是基线条件，即isPalindrome(middle)是true。节点x是紧挨着middle的左侧的一个节点：该如何检查x -> middle -> y是否形成回文？现在假设检查通过。前一个节点a又该如何检查？如果x -> middle -> y是回文，怎么检查a -> x -> middle -> y -> b是回文？
- 回到前面的提示。记住：返回多个值的方法有很多。你可以用一个新类来实现。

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
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        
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
    bool isPalindrome(ListNode* head) {
        
    }
};
```
