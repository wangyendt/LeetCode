---
id: "LCR 027"
slug: "aMhZSa"
difficulty: "Easy"
category: "Algorithms"
tags: ["stack","recursion","linked-list","two-pointers"]
ac_rate: 59.95352021330259
likes: 155
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/aMhZSa/"
leetcode_com_url: "https://leetcode.com/problems/aMhZSa/"
---

# LCR 027. 回文链表

## 中文题目

给定一个链表的 **头节点** `head` **，**请判断其是否为回文链表。

如果一个链表是回文，那么链表节点序列从前往后看和从后往前看是相同的。

**示例 1：**

**![](https://pic.leetcode.cn/1626421737-LjXceN-image.png)**

```
输入: head = [1,2,3,3,2,1]
输出: true
```

**示例 2：**

**![](https://pic.leetcode.cn/1626422231-wgvnWh-image.png)**

```
输入: head = [1,2]
输出: false
```

**提示：**

- 链表 L 的长度范围为 `[1, 105]`
- `0 <= node.val <= 9`

**进阶：**能否用 O(n) 时间复杂度和 O(1) 空间复杂度解决此题？

注意：本题与主站 234 题相同：[https://leetcode.cn/problems/palindrome-linked-list/](https://leetcode.cn/problems/palindrome-linked-list/)

## English Statement

English description is not available for the problem. Please switch to Chinese.

## Hints

_No hints available._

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
    def isPalindrome(self, head: ListNode) -> bool:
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
