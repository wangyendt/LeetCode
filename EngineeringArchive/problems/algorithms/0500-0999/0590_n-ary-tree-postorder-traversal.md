---
id: "590"
slug: "n-ary-tree-postorder-traversal"
difficulty: "Easy"
category: "Algorithms"
tags: ["stack","tree","depth-first-search"]
ac_rate: 80.02899187349
likes: 348
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/n-ary-tree-postorder-traversal/"
leetcode_com_url: "https://leetcode.com/problems/n-ary-tree-postorder-traversal/"
---

# 590. N 叉树的后序遍历 / N-ary Tree Postorder Traversal

## 中文题目

给定一个 n 叉树的根节点 `root` ，返回 *其节点值的 **后序遍历*** 。

n 叉树 在输入中按层序遍历进行序列化表示，每组子节点由空值 `null` 分隔（请参见示例）。

**示例 1：**

![](https://assets.leetcode.com/uploads/2018/10/12/narytreeexample.png)

```
输入：root = [1,null,3,2,4,null,5,6]
输出：[5,6,3,2,4,1]
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2019/11/08/sample_4_964.png)

```
输入：root = [1,null,2,3,4,5,null,null,6,7,null,8,null,9,10,null,null,11,null,12,null,13,null,null,14]
输出：[2,6,14,11,7,3,12,8,4,13,9,10,5,1]
```

**提示：**

- 节点总数在范围 `[0, 104]` 内
- `0 <= Node.val <= 104`
- n 叉树的高度小于或等于 `1000`

**进阶：**递归法很简单，你可以使用迭代法完成此题吗?

## English Statement

Given the `root` of an n-ary tree, return *the postorder traversal of its nodes' values*.

Nary-Tree input serialization is represented in their level order traversal. Each group of children is separated by the null value (See examples)

**Example 1:**

![](https://assets.leetcode.com/uploads/2018/10/12/narytreeexample.png)

```
Input: root = [1,null,3,2,4,null,5,6]
Output: [5,6,3,2,4,1]
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2019/11/08/sample_4_964.png)

```
Input: root = [1,null,2,3,4,5,null,null,6,7,null,8,null,9,10,null,null,11,null,12,null,13,null,null,14]
Output: [2,6,14,11,7,3,12,8,4,13,9,10,5,1]
```

**Constraints:**

- The number of nodes in the tree is in the range `[0, 104]`.
- `0 <= Node.val <= 104`
- The height of the n-ary tree is less than or equal to `1000`.

**Follow up:** Recursive solution is trivial, could you do it iteratively?

## Hints

_No hints available._

## Similar Questions

- [二叉树的后序遍历](https://leetcode.cn/problems/binary-tree-postorder-traversal/) (Easy)
- [N 叉树的层序遍历](https://leetcode.cn/problems/n-ary-tree-level-order-traversal/) (Medium)
- [N 叉树的前序遍历](https://leetcode.cn/problems/n-ary-tree-preorder-traversal/) (Easy)

## Python3 Starter Code

```python
"""
# Definition for a Node.
class Node:
    def __init__(self, val: Optional[int] = None, children: Optional[List['Node']] = None):
        self.val = val
        self.children = children
"""

class Solution:
    def postorder(self, root: 'Node') -> List[int]:
        
```

## C++ Starter Code

```cpp
/*
// Definition for a Node.
class Node {
public:
    int val;
    vector<Node*> children;

    Node() {}

    Node(int _val) {
        val = _val;
    }

    Node(int _val, vector<Node*> _children) {
        val = _val;
        children = _children;
    }
};
*/

class Solution {
public:
    vector<int> postorder(Node* root) {
        
    }
};
```
