---
id: "3255"
slug: "find-the-power-of-k-size-subarrays-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","sliding-window"]
ac_rate: 55.62168483481602
likes: 33
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-power-of-k-size-subarrays-ii/"
leetcode_com_url: "https://leetcode.com/problems/find-the-power-of-k-size-subarrays-ii/"
---

# 3255. 长度为 K 的子数组的能量值 II / Find the Power of K-Size Subarrays II

## 中文题目

给你一个长度为 `n` 的整数数组 `nums` 和一个正整数 `k` 。

一个数组的 **能量值** 定义为：

- 如果 **所有** 元素都是依次 **连续**（即 `nums[i] + 1 = nums[i + 1]`，`i < n`）且 **上升** 的，那么能量值为 **最大** 的元素。
- 否则为 -1 。

你需要求出 `nums` 中所有长度为 `k` 的 子数组 的能量值。

请你返回一个长度为 `n - k + 1` 的整数数组 `results` ，其中 `results[i]` 是子数组 `nums[i..(i + k - 1)]` 的能量值。

**示例 1：**

**输入：**nums = \[1,2,3,4,3,2,5\], k = 3

**输出：**\[3,4,-1,-1,-1\]

**解释：**

`nums` 中总共有 5 个长度为 3 的子数组：

- `[1, 2, 3]` 中最大元素为 3 。
- `[2, 3, 4]` 中最大元素为 4 。
- `[3, 4, 3]` 中元素 **不是** 连续的。
- `[4, 3, 2]` 中元素 **不是** 上升的。
- `[3, 2, 5]` 中元素 **不是** 连续的。

**示例 2：**

**输入：**nums = \[2,2,2,2,2\], k = 4

**输出：**\[-1,-1\]

**示例 3：**

**输入：**nums = \[3,2,3,2,3,2\], k = 2

**输出：**\[-1,3,-1,3,-1\]

**提示：**

- `1 <= n == nums.length <= 105`
- `1 <= nums[i] <= 106`
- `1 <= k <= n`

## English Statement

You are given an array of integers `nums` of length `n` and a *positive* integer `k`.

The **power** of an array is defined as:

- Its **maximum** element if *all* of its elements are **consecutive** and **sorted** in **ascending** order.
- -1 otherwise.

You need to find the **power** of all subarrays of `nums` of size `k`.

Return an integer array `results` of size `n - k + 1`, where `results[i]` is the *power* of `nums[i..(i + k - 1)]`.

**Example 1:**

**Input:** nums = \[1,2,3,4,3,2,5\], k = 3

**Output:** \[3,4,-1,-1,-1\]

**Explanation:**

There are 5 subarrays of `nums` of size 3:

- `[1, 2, 3]` with the maximum element 3.
- `[2, 3, 4]` with the maximum element 4.
- `[3, 4, 3]` whose elements are **not** consecutive.
- `[4, 3, 2]` whose elements are **not** sorted.
- `[3, 2, 5]` whose elements are **not** consecutive.

**Example 2:**

**Input:** nums = \[2,2,2,2,2\], k = 4

**Output:** \[-1,-1\]

**Example 3:**

**Input:** nums = \[3,2,3,2,3,2\], k = 2

**Output:** \[-1,3,-1,3,-1\]

**Constraints:**

- `1 <= n == nums.length <= 105`
- `1 <= nums[i] <= 106`
- `1 <= k <= n`

## Hints

- Let `dp[i]` denote the length of the longest subarray ending at index `i` that has consecutive and sorted elements.
- Use a TreeMap with a sliding window to check if there are `k` elements in the subarray ending at index `i`.
- If TreeMap has less than `k` elements and `dp[i] < k`, the subarray has power equal to -1.
- Is it possible to achieve `O(nums.length)` using a Stack?

## Similar Questions

- [长度为 K 子数组中的最大和](https://leetcode.cn/problems/maximum-sum-of-distinct-subarrays-with-length-k/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def resultsArray(self, nums: List[int], k: int) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> resultsArray(vector<int>& nums, int k) {
        
    }
};
```
