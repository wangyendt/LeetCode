---
id: "1530"
slug: "number-of-good-leaf-nodes-pairs"
difficulty: "Medium"
category: "Algorithms"
tags: ["tree","depth-first-search","binary-tree","dp-on-trees"]
ac_rate: 62.52626752760478
likes: 174
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/number-of-good-leaf-nodes-pairs/"
leetcode_com_url: "https://leetcode.com/problems/number-of-good-leaf-nodes-pairs/"
---

# 1530. 好叶子节点对的数量 / Number of Good Leaf Nodes Pairs

## 中文题目

给你二叉树的根节点 `root` 和一个整数 `distance` 。

如果二叉树中两个 **叶** 节点之间的 **最短路径长度** 小于或者等于 `distance` ，那它们就可以构成一组 **好叶子节点对** 。

返回树中 **好叶子节点对的数量** 。

**示例 1：**

![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/07/26/e1.jpg)

```
输入：root = [1,2,3,null,4], distance = 3
输出：1
解释：树的叶节点是 3 和 4 ，它们之间的最短路径的长度是 3 。这是唯一的好叶子节点对。
```

**示例 2：**

![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/07/26/e2.jpg)

```
输入：root = [1,2,3,4,5,6,7], distance = 3
输出：2
解释：好叶子节点对为 [4,5] 和 [6,7] ，最短路径长度都是 2 。但是叶子节点对 [4,6] 不满足要求，因为它们之间的最短路径长度为 4 。
```

**示例 3：**

```
输入：root = [7,1,4,6,null,5,3,null,null,null,null,null,2], distance = 3
输出：1
解释：唯一的好叶子节点对是 [2,5] 。
```

**示例 4：**

```
输入：root = [100], distance = 1
输出：0
```

**示例 5：**

```
输入：root = [1,1,1], distance = 2
输出：1
```

**提示：**

- `tree` 的节点数在 `[1, 2^10]` 范围内。
- 每个节点的值都在 `[1, 100]` 之间。
- `1 <= distance <= 10`

## English Statement

You are given the `root` of a binary tree and an integer `distance`. A pair of two different **leaf** nodes of a binary tree is said to be good if the length of **the shortest path** between them is less than or equal to `distance`.

Return *the number of good leaf node pairs* in the tree.

**Example 1:**

![](https://assets.leetcode.com/uploads/2020/07/09/e1.jpg)

```
Input: root = [1,2,3,null,4], distance = 3
Output: 1
Explanation: The leaf nodes of the tree are 3 and 4 and the length of the shortest path between them is 3. This is the only good pair.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2020/07/09/e2.jpg)

```
Input: root = [1,2,3,4,5,6,7], distance = 3
Output: 2
Explanation: The good pairs are [4,5] and [6,7] with shortest path = 2. The pair [4,6] is not good because the length of ther shortest path between them is 4.
```

**Example 3:**

```
Input: root = [7,1,4,6,null,5,3,null,null,null,null,null,2], distance = 3
Output: 1
Explanation: The only good pair is [2,5].
```

**Constraints:**

- The number of nodes in the `tree` is in the range `[1, 210].`
- `1 <= Node.val <= 100`
- `1 <= distance <= 10`

## Hints

- Start DFS from each leaf node. stop the DFS when the number of steps done > distance.
- If you reach another leaf node within distance steps, add 1 to the answer.
- Note that all pairs will be counted twice so divide the answer by 2.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def countPairs(self, root: TreeNode | None, distance: int) -> int:
        
```

## C++ Starter Code

```cpp
/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode() : val(0), left(nullptr), right(nullptr) {}
 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 *     TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
 * };
 */
class Solution {
public:
    int countPairs(TreeNode* root, int distance) {
        
    }
};
```
