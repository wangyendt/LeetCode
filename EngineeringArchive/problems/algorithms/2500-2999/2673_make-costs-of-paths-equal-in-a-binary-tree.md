---
id: "2673"
slug: "make-costs-of-paths-equal-in-a-binary-tree"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","tree","array","dynamic-programming","binary-tree"]
ac_rate: 71.14883679152071
likes: 96
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/make-costs-of-paths-equal-in-a-binary-tree/"
leetcode_com_url: "https://leetcode.com/problems/make-costs-of-paths-equal-in-a-binary-tree/"
---

# 2673. 使二叉树所有路径值相等的最小代价 / Make Costs of Paths Equal in a Binary Tree

## 中文题目

给你一个整数 `n` 表示一棵 **满二叉树** 里面节点的数目，节点编号从 `1` 到 `n` 。根节点编号为 `1` ，树中每个非叶子节点 `i` 都有两个孩子，分别是左孩子 `2 * i` 和右孩子 `2 * i + 1` 。

树中每个节点都有一个值，用下标从 **0** 开始、长度为 `n` 的整数数组 `cost` 表示，其中 `cost[i]` 是第 `i + 1` 个节点的值。每次操作，你可以将树中 **任意** 节点的值 **增加** `1` 。你可以执行操作 **任意** 次。

你的目标是让根到每一个 **叶子结点** 的路径值相等。请你返回 **最少** 需要执行增加操作多少次。

**注意：**

- **满二叉树** 指的是一棵树，它满足树中除了叶子节点外每个节点都恰好有 2 个子节点，且所有叶子节点距离根节点距离相同。
- **路径值** 指的是路径上所有节点的值之和。

**示例 1：**

![](https://assets.leetcode.com/uploads/2023/04/04/binaryytreeedrawio-4.png)

```
输入：n = 7, cost = [1,5,2,2,3,3,1]
输出：6
解释：我们执行以下的增加操作：
- 将节点 4 的值增加一次。
- 将节点 3 的值增加三次。
- 将节点 7 的值增加两次。
从根到叶子的每一条路径值都为 9 。
总共增加次数为 1 + 3 + 2 = 6 。
这是最小的答案。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2023/04/04/binaryytreee2drawio.png)

```
输入：n = 3, cost = [5,3,3]
输出：0
解释：两条路径已经有相等的路径值，所以不需要执行任何增加操作。
```

**提示：**

- `3 <= n <= 105`
- `n + 1` 是 `2` 的幂
- `cost.length == n`
- `1 <= cost[i] <= 104`

## English Statement

You are given an integer `n` representing the number of nodes in a **perfect binary tree** consisting of nodes numbered from `1` to `n`. The root of the tree is node `1` and each node `i` in the tree has two children where the left child is the node `2 * i` and the right child is `2 * i + 1`.

Each node in the tree also has a **cost** represented by a given **0-indexed** integer array `cost` of size `n` where `cost[i]` is the cost of node `i + 1`. You are allowed to **increment** the cost of **any** node by `1` **any** number of times.

Return *the **minimum** number of increments you need to make the cost of paths from the root to each **leaf** node equal*.

**Note**:

- A **perfect binary tree** is a tree where each node, except the leaf nodes, has exactly 2 children.
- The **cost of a path** is the sum of costs of nodes in the path.

**Example 1:**

![](https://assets.leetcode.com/uploads/2023/04/04/binaryytreeedrawio-4.png)

```
Input: n = 7, cost = [1,5,2,2,3,3,1]
Output: 6
Explanation: We can do the following increments:
- Increase the cost of node 4 one time.
- Increase the cost of node 3 three times.
- Increase the cost of node 7 two times.
Each path from the root to a leaf will have a total cost of 9.
The total increments we did is 1 + 3 + 2 = 6.
It can be shown that this is the minimum answer we can achieve.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2023/04/04/binaryytreee2drawio.png)

```
Input: n = 3, cost = [5,3,3]
Output: 0
Explanation: The two paths already have equal total costs, so no increments are needed.
```

**Constraints:**

- `3 <= n <= 105`
- `n + 1` is a power of `2`
- `cost.length == n`
- `1 <= cost[i] <= 104`

## Hints

- The path from the root to a leaf that has the maximum cost should not be modified.
- The optimal way is to increase all other paths to make their costs equal to the path with maximum cost.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minIncrements(self, n: int, cost: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minIncrements(int n, vector<int>& cost) {
        
    }
};
```
