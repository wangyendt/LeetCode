---
id: "1569"
slug: "number-of-ways-to-reorder-array-to-get-same-bst"
difficulty: "Hard"
category: "Algorithms"
tags: ["tree","union-find","binary-search-tree","memoization","array","math","divide-and-conquer","dynamic-programming","binary-tree","combinatorics","fermats-little-theorem"]
ac_rate: 61.25008759021792
likes: 93
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/number-of-ways-to-reorder-array-to-get-same-bst/"
leetcode_com_url: "https://leetcode.com/problems/number-of-ways-to-reorder-array-to-get-same-bst/"
---

# 1569. 将子数组重新排列得到同一个二叉搜索树的方案数 / Number of Ways to Reorder Array to Get Same BST

## 中文题目

给你一个数组 `nums` 表示 `1` 到 `n` 的一个排列。我们按照元素在 `nums` 中的顺序依次插入一个初始为空的二叉搜索树（BST）。请你统计将 `nums` 重新排列后，统计满足如下条件的方案数：重排后得到的二叉搜索树与 `nums` 原本数字顺序得到的二叉搜索树相同。

- 比方说，给你 `nums = [2,1,3]`，我们得到一棵 2 为根，1 为左孩子，3 为右孩子的树。数组 `[2,3,1]` 也能得到相同的 BST，但 `[3,2,1]` 会得到一棵不同的 BST 。

请你返回重排 `nums` 后，与原数组 `nums` 得到相同二叉搜索树的方案数。

由于答案可能会很大，请将结果对 `109 + 7` 取余数。

**示例 1：**

![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/08/30/bb.png)

```
输入：nums = [2,1,3]
输出：1
解释：我们将 nums 重排， [2,3,1] 能得到相同的 BST 。没有其他得到相同 BST 的方案了。
```

**示例 2：**

**![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/08/30/ex1.png)**

```
输入：nums = [3,4,5,1,2]
输出：5
解释：下面 5 个数组会得到相同的 BST：
[3,1,2,4,5]
[3,1,4,2,5]
[3,1,4,5,2]
[3,4,1,2,5]
[3,4,1,5,2]
```

**示例 3：**

**![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/08/30/ex4.png)**

```
输入：nums = [1,2,3]
输出：0
解释：没有别的排列顺序能得到相同的 BST 。
```

**提示：**

- `1 <= nums.length <= 1000`
- `1 <= nums[i] <= nums.length`
- `nums` 中所有数 **互不相同** 。

## English Statement

Given an array `nums` that represents a permutation of integers from `1` to `n`. We are going to construct a binary search tree (BST) by inserting the elements of `nums` in order into an initially empty BST. Find the number of different ways to reorder `nums` so that the constructed BST is identical to that formed from the original array `nums`.

- For example, given `nums = [2,1,3]`, we will have 2 as the root, 1 as a left child, and 3 as a right child. The array `[2,3,1]` also yields the same BST but `[3,2,1]` yields a different BST.

Return *the number of ways to reorder* `nums` *such that the BST formed is identical to the original BST formed from* `nums`.

Since the answer may be very large, **return it modulo** `109 + 7`.

**Example 1:**

![](https://assets.leetcode.com/uploads/2026/02/23/1569_ex0.png)

```
Input: nums = [2,1,3]
Output: 1
Explanation: We can reorder nums to be [2,3,1] which will yield the same BST. There are no other ways to reorder nums which will yield the same BST.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2026/02/23/1569_ex.png)

```
Input: nums = [3,4,5,1,2]
Output: 5
Explanation: The following 5 arrays will yield the same BST: 
[3,1,2,4,5]
[3,1,4,2,5]
[3,1,4,5,2]
[3,4,1,2,5]
[3,4,1,5,2]
```

**Example 3:**

![](https://assets.leetcode.com/uploads/2026/02/23/1569_ex2.png)

```
Input: nums = [1,2,3]
Output: 0
Explanation: There are no other orderings of nums that will yield the same BST.
```

**Constraints:**

- `1 <= nums.length <= 1000`
- `1 <= nums[i] <= nums.length`
- All integers in `nums` are **distinct**.

## Hints

- Use a divide and conquer strategy.
- The first number will always be the root. Consider the numbers smaller and larger than the root separately. When merging the results together, how many ways can you order x elements in x+y positions?

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def numOfWays(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numOfWays(vector<int>& nums) {
        
    }
};
```
