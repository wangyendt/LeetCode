---
id: "1130"
slug: "minimum-cost-tree-from-leaf-values"
difficulty: "Medium"
category: "Algorithms"
tags: ["stack","greedy","array","dynamic-programming","cartesian-tree","monotonic-stack"]
ac_rate: 71.57592657768633
likes: 436
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-cost-tree-from-leaf-values/"
leetcode_com_url: "https://leetcode.com/problems/minimum-cost-tree-from-leaf-values/"
---

# 1130. 叶值的最小代价生成树 / Minimum Cost Tree From Leaf Values

## 中文题目

给你一个正整数数组 `arr`，考虑所有满足以下条件的二叉树：

- 每个节点都有 `0` 个或是 `2` 个子节点。
- 数组 `arr` 中的值与树的中序遍历中每个叶节点的值一一对应。
- 每个非叶节点的值等于其左子树和右子树中叶节点的最大值的乘积。

在所有这样的二叉树中，返回每个非叶节点的值的最小可能总和。这个和的值是一个 32 位整数。

如果一个节点有 0 个子节点，那么该节点为叶节点。

**示例 1：**

![](https://assets.leetcode.com/uploads/2021/08/10/tree1.jpg)

```
输入：arr = [6,2,4]
输出：32
解释：有两种可能的树，第一种的非叶节点的总和为 36 ，第二种非叶节点的总和为 32 。 
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2021/08/10/tree2.jpg)

```
输入：arr = [4,11]
输出：44
```

**提示：**

- `2 <= arr.length <= 40`
- `1 <= arr[i] <= 15`
- 答案保证是一个 32 位带符号整数，即小于 `231` 。

## English Statement

Given an array `arr` of positive integers, consider all binary trees such that:

- Each node has either `0` or `2` children;
- The values of `arr` correspond to the values of each **leaf** in an in-order traversal of the tree.
- The value of each non-leaf node is equal to the product of the largest leaf value in its left and right subtree, respectively.

Among all possible binary trees considered, return *the smallest possible sum of the values of each non-leaf node*. It is guaranteed this sum fits into a **32-bit** integer.

A node is a **leaf** if and only if it has zero children.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/08/10/tree1.jpg)

```
Input: arr = [6,2,4]
Output: 32
Explanation: There are two possible trees shown.
The first has a non-leaf node sum 36, and the second has non-leaf node sum 32.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2021/08/10/tree2.jpg)

```
Input: arr = [4,11]
Output: 44
```

**Constraints:**

- `2 <= arr.length <= 40`
- `1 <= arr[i] <= 15`
- It is guaranteed that the answer fits into a **32-bit** signed integer (i.e., it is less than 2<sup>31</sup>).

## Hints

- Do a DP, where dp(i, j) is the answer for the subarray arr\[i\]..arr\[j\].
- For each possible way to partition the subarray i <= k < j, the answer is max(arr\[i\]..arr\[k\]) \* max(arr\[k+1\]..arr\[j\]) + dp(i, k) + dp(k+1, j).

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def mctFromLeafValues(self, arr: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int mctFromLeafValues(vector<int>& arr) {
        
    }
};
```
