---
id: "LCR 142"
slug: "he-bing-liang-ge-pai-xu-de-lian-biao-lcof"
difficulty: "Easy"
category: "Algorithms"
tags: ["recursion","linked-list"]
ac_rate: 71.8026186883675
likes: 400
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/he-bing-liang-ge-pai-xu-de-lian-biao-lcof/"
leetcode_com_url: "https://leetcode.com/problems/he-bing-liang-ge-pai-xu-de-lian-biao-lcof/"
---

# LCR 142. 训练计划 IV

## 中文题目

给定两个以 **有序链表** 形式记录的训练计划 `l1`、`l2`，分别记录了两套核心肌群训练项目编号，请合并这两个训练计划，按训练项目编号 **升序** 记录于链表并返回。

**注意**：新链表是通过拼接给定的两个链表的所有节点组成的。

**示例 1：**

```
输入：l1 = [1,2,4], l2 = [1,3,4]
输出：[1,1,2,3,4,4]
```

**示例 2：**

```
输入：l1 = [], l2 = []
输出：[]
```

**示例 3：**

```
输入：l1 = [], l2 = [0]
输出：[0]
```

**提示：**

`0 <= 链表长度 <= 1000`

注意：本题与主站 21 题相同：[https://leetcode.cn/problems/merge-two-sorted-lists/](https://leetcode.cn/problems/merge-two-sorted-lists/)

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
    def trainningPlan(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        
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
    ListNode* trainningPlan(ListNode* l1, ListNode* l2) {
        
    }
};
```
