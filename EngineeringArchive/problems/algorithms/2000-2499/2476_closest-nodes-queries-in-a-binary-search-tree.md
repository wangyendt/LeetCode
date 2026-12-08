---
id: "2476"
slug: "closest-nodes-queries-in-a-binary-search-tree"
difficulty: "Medium"
category: "Algorithms"
tags: ["tree","depth-first-search","binary-search-tree","array","binary-search","binary-tree"]
ac_rate: 52.81291097725317
likes: 104
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/closest-nodes-queries-in-a-binary-search-tree/"
leetcode_com_url: "https://leetcode.com/problems/closest-nodes-queries-in-a-binary-search-tree/"
---

# 2476. 二叉搜索树最近节点查询 / Closest Nodes Queries in a Binary Search Tree

## 中文题目

给你一个 **二叉搜索树** 的根节点 `root` ，和一个由正整数组成、长度为 `n` 的数组 `queries` 。

请你找出一个长度为 `n` 的 **二维** 答案数组 `answer` ，其中 `answer[i] = [mini, maxi]` ：

- `mini` 是树中小于等于 `queries[i]` 的 **最大值** 。如果不存在这样的值，则使用 `-1` 代替。
- `maxi` 是树中大于等于 `queries[i]` 的 **最小值** 。如果不存在这样的值，则使用 `-1` 代替。

返回数组 `answer` 。

**示例 1 ：**

![](https://assets.leetcode.com/uploads/2022/09/28/bstreeedrawioo.png)

```
输入：root = [6,2,13,1,4,9,15,null,null,null,null,null,null,14], queries = [2,5,16]
输出：[[2,2],[4,6],[15,-1]]
解释：按下面的描述找出并返回查询的答案：
- 树中小于等于 2 的最大值是 2 ，且大于等于 2 的最小值也是 2 。所以第一个查询的答案是 [2,2] 。
- 树中小于等于 5 的最大值是 4 ，且大于等于 5 的最小值是 6 。所以第二个查询的答案是 [4,6] 。
- 树中小于等于 16 的最大值是 15 ，且大于等于 16 的最小值不存在。所以第三个查询的答案是 [15,-1] 。
```

**示例 2 ：**

![](https://assets.leetcode.com/uploads/2022/09/28/bstttreee.png)

```
输入：root = [4,null,9], queries = [3]
输出：[[-1,4]]
解释：树中不存在小于等于 3 的最大值，且大于等于 3 的最小值是 4 。所以查询的答案是 [-1,4] 。
```

**提示：**

- 树中节点的数目在范围 `[2, 105]` 内
- `1 <= Node.val <= 106`
- `n == queries.length`
- `1 <= n <= 105`
- `1 <= queries[i] <= 106`

## English Statement

You are given the `root` of a **binary search tree** and an array `queries` of size `n` consisting of positive integers.

Find a **2D** array `answer` of size `n` where `answer[i] = [mini, maxi]`:

- `mini` is the **largest** value in the tree that is smaller than or equal to `queries[i]`. If a such value does not exist, add `-1` instead.
- `maxi` is the **smallest** value in the tree that is greater than or equal to `queries[i]`. If a such value does not exist, add `-1` instead.

Return *the array* `answer`.

**Example 1:**

![](https://assets.leetcode.com/uploads/2022/09/28/bstreeedrawioo.png)

```
Input: root = [6,2,13,1,4,9,15,null,null,null,null,null,null,14], queries = [2,5,16]
Output: [[2,2],[4,6],[15,-1]]
Explanation: We answer the queries in the following way:
- The largest number that is smaller or equal than 2 in the tree is 2, and the smallest number that is greater or equal than 2 is still 2. So the answer for the first query is [2,2].
- The largest number that is smaller or equal than 5 in the tree is 4, and the smallest number that is greater or equal than 5 is 6. So the answer for the second query is [4,6].
- The largest number that is smaller or equal than 16 in the tree is 15, and the smallest number that is greater or equal than 16 does not exist. So the answer for the third query is [15,-1].
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2022/09/28/bstttreee.png)

```
Input: root = [4,null,9], queries = [3]
Output: [[-1,4]]
Explanation: The largest number that is smaller or equal to 3 in the tree does not exist, and the smallest number that is greater or equal to 3 is 4. So the answer for the query is [-1,4].
```

**Constraints:**

- The number of nodes in the tree is in the range `[2, 105]`.
- `1 <= Node.val <= 106`
- `n == queries.length`
- `1 <= n <= 105`
- `1 <= queries[i] <= 106`

## Hints

- Try to first convert the tree into a sorted array.
- How do you solve each query in O(log(n)) time using the array of the tree?

## Similar Questions

- [最接近的二叉搜索树值](https://leetcode.cn/problems/closest-binary-search-tree-value/) (Easy)
- [最接近的二叉搜索树值 II](https://leetcode.cn/problems/closest-binary-search-tree-value-ii/) (Hard)
- [二叉搜索树中的搜索](https://leetcode.cn/problems/search-in-a-binary-search-tree/) (Easy)

## Python3 Starter Code

```python
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def closestNodes(self, root: Optional[TreeNode], queries: List[int]) -> List[List[int]]:
        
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
    vector<vector<int>> closestNodes(TreeNode* root, vector<int>& queries) {
        
    }
};
```
