---
id: "3107"
slug: "minimum-operations-to-make-median-of-array-equal-to-k"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","sorting"]
ac_rate: 51.23696903687568
likes: 14
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-operations-to-make-median-of-array-equal-to-k/"
leetcode_com_url: "https://leetcode.com/problems/minimum-operations-to-make-median-of-array-equal-to-k/"
---

# 3107. 使数组中位数等于 K 的最少操作数 / Minimum Operations to Make Median of Array Equal to K

## 中文题目

给你一个整数数组 `nums` 和一个 **非负** 整数 `k` 。一次操作中，你可以选择任一元素 加 `1` 或者减 `1` 。

请你返回将 `nums` **中位数** 变为 `k` 所需要的 **最少** 操作次数。

一个数组的中位数指的是数组按非递减顺序排序后最中间的元素。如果数组长度为偶数，我们选择中间两个数的较大值为中位数。

**示例 1：**

**输入：**nums = \[2,5,6,8,5\], k = 4

**输出：**2

**解释：**我们将 `nums[1]` 和 `nums[4]` 减 `1` 得到 `[2, 4, 6, 8, 4]` 。现在数组的中位数等于 `k` 。

**示例 2：**

**输入：**nums = \[2,5,6,8,5\], k = 7

**输出：**3

**解释：**我们将 `nums[1]` 增加 1 两次，并且将 `nums[2]` 增加 1 一次，得到 `[2, 7, 7, 8, 5]` 。

**示例 3：**

**输入：**nums = \[1,2,3,4,5,6\], k = 4

**输出：**0

**解释：**数组中位数已经等于 `k` 了。

**提示：**

- `1 <= nums.length <= 2 * 105`
- `1 <= nums[i] <= 109`
- `1 <= k <= 109`

## English Statement

You are given an integer array `nums` and a **non-negative** integer `k`. In one operation, you can increase or decrease any element by 1.

Return the **minimum** number of operations needed to make the **median** of `nums` *equal* to `k`.

The median of an array is defined as the middle element of the array when it is sorted in non-decreasing order. If there are two choices for a median, the larger of the two values is taken.

**Example 1:**

**Input:** nums = \[2,5,6,8,5\], k = 4

**Output:** 2

**Explanation:**

We can subtract one from `nums[1]` and `nums[4]` to obtain `[2, 4, 6, 8, 4]`. The median of the resulting array is equal to `k`.

**Example 2:**

**Input:** nums = \[2,5,6,8,5\], k = 7

**Output:** 3

**Explanation:**

We can add one to `nums[1]` twice and add one to `nums[2]` once to obtain `[2, 7, 7, 8, 5]`.

**Example 3:**

**Input:** nums = \[1,2,3,4,5,6\], k = 4

**Output:** 0

**Explanation:**

The median of the array is already equal to `k`.

**Constraints:**

- `1 <= nums.length <= 2 * 105`
- `1 <= nums[i] <= 109`
- `1 <= k <= 109`

## Hints

- Sort `nums` in non-descending order.
- For all the smaller values on the left side of the median, change them to `k` if they are larger than `k`.
- For all the larger values on the right side of the median, change them to `k` if they are smaller than `k`.

## Similar Questions

- [数据流的中位数](https://leetcode.cn/problems/find-median-from-data-stream/) (Hard)
- [滑动窗口中位数](https://leetcode.cn/problems/sliding-window-median/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def minOperationsToMakeMedianK(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long minOperationsToMakeMedianK(vector<int>& nums, int k) {
        
    }
};
```
