---
id: "3165"
slug: "maximum-sum-of-subsequence-with-non-adjacent-elements"
difficulty: "Hard"
category: "Algorithms"
tags: ["segment-tree","array","divide-and-conquer","dynamic-programming"]
ac_rate: 37.15771874419469
likes: 53
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-sum-of-subsequence-with-non-adjacent-elements/"
leetcode_com_url: "https://leetcode.com/problems/maximum-sum-of-subsequence-with-non-adjacent-elements/"
---

# 3165. 不包含相邻元素的子序列的最大和 / Maximum Sum of Subsequence With Non-adjacent Elements

## 中文题目

给你一个整数数组 `nums` 和一个二维数组 `queries`，其中 `queries[i] = [posi, xi]`。

对于每个查询 `i`，首先将 `nums[posi]` 设置为 `xi`，然后计算查询 `i` 的答案，该答案为 `nums` 中 **不包含相邻元素** 的 子序列 的 **最大** 和。

返回所有查询的答案之和。

由于最终答案可能非常大，返回其对 `109 + 7` **取余** 的结果。

**子序列** 是指从另一个数组中删除一些或不删除元素而不改变剩余元素顺序得到的数组。

**示例 1：**

**输入：**nums = \[3,5,9\], queries = \[\[1,-2\],\[0,-3\]\]

**输出：**21

**解释：**  
 执行第 1 个查询后，`nums = [3,-2,9]`，不包含相邻元素的子序列的最大和为 `3 + 9 = 12`。  
 执行第 2 个查询后，`nums = [-3,-2,9]`，不包含相邻元素的子序列的最大和为 9 。

**示例 2：**

**输入：**nums = \[0,-1\], queries = \[\[0,-5\]\]

**输出：**0

**解释：**  
 执行第 1 个查询后，`nums = [-5,-1]`，不包含相邻元素的子序列的最大和为 0（选择空子序列）。

**提示：**

- `1 <= nums.length <= 5 * 104`
- `-105 <= nums[i] <= 105`
- `1 <= queries.length <= 5 * 104`
- `queries[i] == [posi, xi]`
- `0 <= posi <= nums.length - 1`
- `-105 <= xi <= 105`

## English Statement

You are given an array `nums` consisting of integers. You are also given a 2D array `queries`, where `queries[i] = [posi, xi]`.

For query `i`, we first set `nums[posi]` equal to `xi`, then we calculate the answer to query `i` which is the **maximum** sum of a subsequence of `nums` where **no two adjacent elements are selected**.

Return the *sum* of the answers to all queries.

Since the final answer may be very large, return it **modulo** `109 + 7`.

A **subsequence** is an array that can be derived from another array by deleting some or no elements without changing the order of the remaining elements.

**Example 1:**

**Input:** nums = \[3,5,9\], queries = \[\[1,-2\],\[0,-3\]\]

**Output:** 21

**Explanation:**  
 After the 1<sup>st</sup> query, `nums = [3,-2,9]` and the maximum sum of a subsequence with non-adjacent elements is `3 + 9 = 12`.  
 After the 2<sup>nd</sup> query, `nums = [-3,-2,9]` and the maximum sum of a subsequence with non-adjacent elements is 9.

**Example 2:**

**Input:** nums = \[0,-1\], queries = \[\[0,-5\]\]

**Output:** 0

**Explanation:**  
 After the 1<sup>st</sup> query, `nums = [-5,-1]` and the maximum sum of a subsequence with non-adjacent elements is 0 (choosing an empty subsequence).

**Constraints:**

- `1 <= nums.length <= 5 * 104`
- `-105 <= nums[i] <= 105`
- `1 <= queries.length <= 5 * 104`
- `queries[i] == [posi, xi]`
- `0 <= posi <= nums.length - 1`
- `-105 <= xi <= 105`

## Hints

- Can you solve each query in `O(nums.length)` with dynamic programming?
- In order to optimize, we will use segment tree where each node contains the maximum value of (front element has been chosen or not, back element has been chosen or not).

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maximumSumSubsequence(self, nums: List[int], queries: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maximumSumSubsequence(vector<int>& nums, vector<vector<int>>& queries) {
        
    }
};
```
