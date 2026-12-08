---
id: "3962"
slug: "maximum-subarray-sum-after-at-most-k-swaps"
difficulty: "Hard"
category: "Algorithms"
tags: ["greedy","binary-indexed-tree","array","hash-table","ordered-set","sorting","heap-priority-queue"]
ac_rate: 50.469043151969984
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-subarray-sum-after-at-most-k-swaps/"
leetcode_com_url: "https://leetcode.com/problems/maximum-subarray-sum-after-at-most-k-swaps/"
---

# 3962. 至多 K 次交换后最大子数组和 / Maximum Subarray Sum After at Most K Swaps

## 中文题目

给你一个整数数组 `nums` 和一个整数 `k`。

你可以对数组执行 **至多** `k` 次交换操作。

在一次交换操作中，你可以选择任意两个下标 `i` 和 `j` 并交换 `nums[i]` 和 `nums[j]`。

返回一个整数，表示在执行交换后 **可能的最大 子数组 和**。

**示例 1：**

**输入：** nums = \[1,-1,0,2\], k = 1

**输出：** 3

**解释：**

- 我们可以交换下标 1 和 3，得到数组 `[1, 2, 0, -1]`。
- 子数组 `[1, 2]` 的和为 3，这是在至多 `k = 1` 次交换后可能的最大子数组和。

**示例 2：**

**输入：** nums = \[4,3,2,4\], k = 2

**输出：** 13

**解释：**

在至多 `k = 2` 次交换后，可能的最大子数组和是整个数组的和，即 13。

**示例 3：**

**输入：** nums = \[-1,-2\], k = 0

**输出：** -1

**解释：**

- 允许进行 `k = 0` 次交换。
- 可能的子数组为 `[-1]`、`[-2]` 和 `[-1, -2]`，其和分别为 -1、-2 和 -3。
- 在这些和中，最大值为 -1。

**提示：**

- `1 <= nums.length <= 1500`
- `-105 <= nums[i] <= 105`
- `0 <= k <= nums.length`

## English Statement

You are given an integer array `nums` and an integer `k`.

You are allowed to perform **at most** `k` swap operations on the array.

In one swap operation, you may choose any two indices `i` and `j` and swap `nums[i]` and `nums[j]`.

Return an integer denoting the **maximum possible subarray sum** after performing the swaps.

**Example 1:**

**Input:** nums = \[1,-1,0,2\], k = 1

**Output:** 3

**Explanation:**

- We can swap on indices 1 and 3, resulting in the array `[1, 2, 0, -1]`.
- The subarray `[1, 2]` has a sum of 3, which is the maximum possible subarray sum after at most `k = 1`​​​​​​​ swap.

**Example 2:**

**Input:** nums = \[4,3,2,4\], k = 2

**Output:** 13

**Explanation:**

The maximum possible subarray sum after at most `k = 2` swaps is the sum of the entire array, which is 13.

**Example 3:**

**Input:** nums = \[-1,-2\], k = 0

**Output:** -1

**Explanation:**

- `k = 0` swaps are allowed.
- The possible subarrays are `[-1]`, `[-2]`, and `[-1, -2]`, with sums -1, -2, and -3 respectively.
- Among these sums, the maximum is -1.

**Constraints:**

- `1 <= nums.length <= 1500`
- `-105 <= nums[i] <= 105`
- `0 <= k <= nums.length`

## Hints

- Fix a subarray. An optimal swap exchanges one of its smallest elements with one of the largest elements outside it, provided this increases the sum.
- If the elements inside are ordered increasingly and those outside decreasingly, the gain from using `t` swaps is the sum of the `t` largest outside elements minus the sum of the `t` smallest inside elements.
- Enumerate the left endpoint and extend the right endpoint while maintaining the inside and outside elements in order-statistics data structures that support counts, sums, and the sum of the smallest or largest `t` elements.
- The marginal gains are non-increasing as `t` grows, so find the largest profitable `t <= k` and add its gain to the original subarray sum.

## Similar Questions

- [最多交换 K 次的最大固定长度子数组的最大和](https://leetcode.cn/problems/maximum-subarray-sum-of-fixed-length-after-at-most-k-swaps/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maxSum(self, nums: list[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maxSum(vector<int>& nums, int k) {
        
    }
};
```
