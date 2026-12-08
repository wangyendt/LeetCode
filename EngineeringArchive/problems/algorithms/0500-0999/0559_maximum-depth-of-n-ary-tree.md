---
id: "559"
slug: "maximum-depth-of-n-ary-tree"
difficulty: "Easy"
category: "Algorithms"
tags: ["tree","depth-first-search","breadth-first-search"]
ac_rate: 75.61603240992554
likes: 418
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-depth-of-n-ary-tree/"
leetcode_com_url: "https://leetcode.com/problems/maximum-depth-of-n-ary-tree/"
---

# 559. N 叉树的最大深度 / Maximum Depth of N-ary Tree

## 中文题目

给定一个 N 叉树，找到其最大深度。

最大深度是指从根节点到最远叶子节点的最长路径上的节点总数。

N 叉树输入按层序遍历序列化表示，每组子节点由空值分隔（请参见示例）。

**示例 1：**

![](https://assets.leetcode.com/uploads/2018/10/12/narytreeexample.png)

```
输入：root = [1,null,3,2,4,null,5,6]
输出：3
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2019/11/08/sample_4_964.png)

```
输入：root = [1,null,2,3,4,5,null,null,6,7,null,8,null,9,10,null,null,11,null,12,null,13,null,null,14]
输出：5
```

**提示：**

- 树的深度不会超过 `1000` 。
- 树的节点数目位于 `[0, 104]` 之间。

## English Statement

Given a n-ary tree, find its maximum depth.

The maximum depth is the number of nodes along the longest path from the root node down to the farthest leaf node.

*Nary-Tree input serialization is represented in their level order traversal, each group of children is separated by the null value (See examples).*

**Example 1:**

![](https://assets.leetcode.com/uploads/2018/10/12/narytreeexample.png)

```
Input: root = [1,null,3,2,4,null,5,6]
Output: 3
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2019/11/08/sample_4_964.png)

```
Input: root = [1,null,2,3,4,5,null,null,6,7,null,8,null,9,10,null,null,11,null,12,null,13,null,null,14]
Output: 5
```

**Constraints:**

- The total number of nodes is in the range `[0, 104]`.
- The depth of the n-ary tree is less than or equal to `1000`.

## Hints

_No hints available._

## Similar Questions

- [二叉树的最大深度](https://leetcode.cn/problems/maximum-depth-of-binary-tree/) (Easy)
- [网络空闲的时刻](https://leetcode.cn/problems/the-time-when-the-network-becomes-idle/) (Medium)
- [统计好节点的数目](https://leetcode.cn/problems/count-the-number-of-good-nodes/) (Medium)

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
    def maxDepth(self, root: 'Node') -> int:
        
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
    int maxDepth(Node* root) {
        
    }
};
```
