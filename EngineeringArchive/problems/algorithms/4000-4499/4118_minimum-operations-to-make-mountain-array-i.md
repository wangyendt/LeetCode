---
id: "4118"
slug: "minimum-operations-to-make-mountain-array-i"
difficulty: "Medium"
category: "Algorithms"
tags: []
ac_rate: 41.21522693997072
likes: 0
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-operations-to-make-mountain-array-i/"
leetcode_com_url: "https://leetcode.com/problems/minimum-operations-to-make-mountain-array-i/"
---

# 4118. 构造山脉数组的最少操作次数 I / Minimum Operations to Make Mountain Array I

## 中文题目

给你一个长度为 `n` 的整数数组 `nums`。

在一次操作中，你可以将 `nums` 中的任意一个元素 **增加** 1 或 **减少** 1。

每次操作后，`nums` 中的所有元素都必须保持为 **正数**（**至少** 为 1）。

如果存在一个下标 `peak` 满足 `0 < peak < n - 1`，并且：

- `nums[0] < nums[1] < ... < nums[peak]`
- `nums[peak] > nums[peak + 1] > ... > nums[n - 1]`

则称该数组为 **山脉数组**。

返回将 `nums` 变为山脉数组所需的 **最少** 操作次数。如果无法做到，返回 -1。

**示例 1：**

**输入：** nums = \[2,2,3\]

**输出：** 2

**解释：**

一种最优方案如下：

- 将 `nums[1]` 增加 1，并将 `nums[2]` 减少 1。
- 得到的数组为 `[2, 3, 2]`，这是一个 `peak = 1` 的山脉数组。
- 因此，总操作次数为 `1 + 1 = 2`。

**示例 2：**

**输入：** nums = \[9,4,9\]

**输出：** 6

**解释：**

一种最优方案如下：

- 将 `nums[1]` 增加 1，共执行六次。
- 得到的数组为 `[9, 10, 9]`，这是一个 `peak = 1` 的山脉数组。
- 因此，总操作次数为 6。

**示例 3：**

**输入：** nums = \[5,7,7,4\]

**输出：** 1

**解释：**

一种最优方案如下：

- 将 `nums[1]` 减少 1。
- 得到的数组为 `[5, 6, 7, 4]`，这是一个 `peak = 2` 的山脉数组。
- 因此，总操作次数为 1。

**示例 4：**

**输入：** nums = \[1,2\]

**输出：** -1

**解释：**

山脉数组必须有一个峰顶，且峰顶两侧各至少有一个元素。由于 `n = 2`，且操作不会改变数组的长度，因此无法构成山脉数组。

**提示：**

- `1 <= n == nums.length <= 1000`
- `1 <= nums[i] <= 1000`

## English Statement

You are given an integer array `nums` of length `n`.

In one operation, you may **increment** or **decrement** any element of `nums` by 1.

All elements of `nums` must remain **positive** (**at least** 1) after every operation.

An array is called a **mountain array** if there exists an index `peak` such that `0 < peak < n - 1` and:

- `nums[0] < nums[1] < ... < nums[peak]`
- `nums[peak] > nums[peak + 1] > ... > nums[n - 1]`

Return the **minimum** number of operations required to transform `nums` into a mountain array. If it is impossible, return -1.

**Example 1:**

**Input:** nums = \[2,2,3\]

**Output:** 2

**Explanation:**

​​​​​​​One optimal way is to:

- Increment `nums[1]` by 1 and decrement `nums[2]` by 1.
- The resulting array is `[2, 3, 2]`, which is a mountain array with `peak = 1`.
- Therefore, the total number of operations is `1 + 1 = 2`.

**Example 2:**

**Input:** nums = \[9,4,9\]

**Output:** 6

**Explanation:**

One optimal way is to:

- Increment `nums[1]` by 1 six times.
- The resulting array is `[9, 10, 9]`, which is a mountain array with `peak = 1`.
- Therefore, the total number of operations is 6.

**Example 3:**

**Input:** nums = \[5,7,7,4\]

**Output:** 1

**Explanation:**

One optimal way is to:

- Decrement `nums[1]` by 1.
- The resulting array is `[5, 6, 7, 4]`, which is a mountain array with `peak = 2`.
- Therefore, the total number of operations is 1.

**Example 4:**

**Input:** nums = \[1,2\]

**Output:** -1

**Explanation:**

A mountain array must have a peak with at least one element on each side. Since `n = 2` and operations do not change the array's length, forming a mountain array is impossible.

**Constraints:**

- `1 <= n == nums.length <= 1000`
- `1 <= nums[i] <= 1000`

## Hints

- If n < 3, forming a mountain is impossible. Otherwise, consider each internal index as the peak.
- Let M = max(nums). It is sufficient to consider final values from 1 to M + n: values above M can be compressed, preserving their order, without increasing the cost.
- Let left\[i\]\[v\] be the minimum cost to make nums\[0..i\] strictly increasing with its last value equal to v. Transition from any previous value u < v, adding abs(nums\[i\] - v).
- Use running prefix minima over v to compute each DP row efficiently. Similarly, compute right\[i\]\[v\] for a strictly decreasing suffix starting at value v.
- For each internal peak i and value v, combine left\[i\]\[v\] + right\[i\]\[v\] - abs(nums\[i\] - v), subtracting the peak's cost because it was counted twice.

## Similar Questions

- [构造山脉数组的最少操作次数 II](https://leetcode.cn/problems/minimum-operations-to-make-mountain-array-ii/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def minOperations(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minOperations(vector<int>& nums) {
        
    }
};
```
