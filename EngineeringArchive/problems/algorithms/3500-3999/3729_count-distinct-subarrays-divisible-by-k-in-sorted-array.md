---
id: "3729"
slug: "count-distinct-subarrays-divisible-by-k-in-sorted-array"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","hash-table","prefix-sum"]
ac_rate: 48.11542991755006
likes: 10
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-distinct-subarrays-divisible-by-k-in-sorted-array/"
leetcode_com_url: "https://leetcode.com/problems/count-distinct-subarrays-divisible-by-k-in-sorted-array/"
---

# 3729. 统计有序数组中可被 K 整除的子数组数量 / Count Distinct Subarrays Divisible by K in Sorted Array

## 中文题目

给你一个按 **非降序** 排列的整数数组 `nums` 和一个正整数 `k`。

如果 `nums` 的某个 **子数组** 的元素和可以被 `k` **整除**，则称其为 **良好** 子数组。

返回一个整数，表示 `nums` 中 **不同** 的 **良好** 子数组的数量。

**子数组** 是数组中连续且 **非空** 的一段元素序列。

当两个子数组的数值序列不同，它们就被视为 **不同** 的子数组。例如，在 `[1, 1, 1]` 中，有 3 个 **不同** 的子数组，分别是 `[1]`、`[1, 1]` 和 `[1, 1, 1]`。

**示例 1：**

**输入：** nums = \[1,2,3\], k = 3

**输出：** 3

**解释：**

良好子数组为 `[1, 2]`、`[3]` 和 `[1, 2, 3]`。例如，`[1, 2, 3]` 是良好的，因为其元素和为 `1 + 2 + 3 = 6`，且 `6 % k = 6 % 3 = 0`。

**示例 2：**

**输入：** nums = \[2,2,2,2,2,2\], k = 6

**输出：** 2

**解释：**

良好子数组为 `[2, 2, 2]` 和 `[2, 2, 2, 2, 2, 2]`。例如，`[2, 2, 2]` 是良好的，因为其元素和为 `2 + 2 + 2 = 6`，且 `6 % k = 6 % 6 = 0`。

注意，`[2, 2, 2]` 只计数一次。

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`
- `nums` 为非降序排列。
- `1 <= k <= 109`

## English Statement

You are given an integer array `nums` **sorted** in **non-descending** order and a positive integer `k`.

A **subarray** of `nums` is **good** if the sum of its elements is **divisible** by `k`.

Return an integer denoting the number of **distinct** **good** subarrays of `nums`.

Subarrays are **distinct** if their sequences of values are. For example, there are 3 **distinct** subarrays in `[1, 1, 1]`, namely `[1]`, `[1, 1]`, and `[1, 1, 1]`.

**Example 1:**

**Input:** nums = \[1,2,3\], k = 3

**Output:** 3

**Explanation:**

The good subarrays are `[1, 2]`, `[3]`, and `[1, 2, 3]`. For example, `[1, 2, 3]` is good because the sum of its elements is `1 + 2 + 3 = 6`, and `6 % k = 6 % 3 = 0`.

**Example 2:**

**Input:** nums = \[2,2,2,2,2,2\], k = 6

**Output:** 2

**Explanation:**

The good subarrays are `[2, 2, 2]` and `[2, 2, 2, 2, 2, 2]`. For example, `[2, 2, 2]` is good because the sum of its elements is `2 + 2 + 2 = 6`, and `6 % k = 6 % 6 = 0`.

Note that `[2, 2, 2]` is counted only once.

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`
- `nums` is sorted in non-descending order.
- `1 <= k <= 109`

## Hints

- Use prefix sums.
- Any subarray with >= 2 distinct values has a unique strict-increase boundary `(i, j)`, so the value sequence is identified by that boundary and how many elements you take from each edge.
- Count single-value sequences per run by testing `(L*val) % k == 0`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def numGoodSubarrays(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long numGoodSubarrays(vector<int>& nums, int k) {
        
    }
};
```
