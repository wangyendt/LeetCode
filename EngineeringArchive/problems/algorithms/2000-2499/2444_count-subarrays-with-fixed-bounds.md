---
id: "2444"
slug: "count-subarrays-with-fixed-bounds"
difficulty: "Hard"
category: "Algorithms"
tags: ["queue","array","sliding-window","monotonic-queue"]
ac_rate: 59.363863150392014
likes: 168
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/count-subarrays-with-fixed-bounds/"
leetcode_com_url: "https://leetcode.com/problems/count-subarrays-with-fixed-bounds/"
---

# 2444. 统计定界子数组的数目 / Count Subarrays With Fixed Bounds

## 中文题目

给你一个整数数组 `nums` 和两个整数 `minK` 以及 `maxK` 。

`nums` 的定界子数组是满足下述条件的一个子数组：

- 子数组中的 **最小值** 等于 `minK` 。
- 子数组中的 **最大值** 等于 `maxK` 。

返回定界子数组的数目。

子数组是数组中的一个连续部分。

**示例 1：**

```
输入：nums = [1,3,5,2,7,5], minK = 1, maxK = 5
输出：2
解释：定界子数组是 [1,3,5] 和 [1,3,5,2] 。
```

**示例 2：**

```
输入：nums = [1,1,1,1], minK = 1, maxK = 1
输出：10
解释：nums 的每个子数组都是一个定界子数组。共有 10 个子数组。
```

**提示：**

- `2 <= nums.length <= 105`
- `1 <= nums[i], minK, maxK <= 106`

## English Statement

You are given an integer array `nums` and two integers `minK` and `maxK`.

A **fixed-bound subarray** of `nums` is a subarray that satisfies the following conditions:

- The **minimum** value in the subarray is equal to `minK`.
- The **maximum** value in the subarray is equal to `maxK`.

Return *the **number** of fixed-bound subarrays*.

A **subarray** is a **contiguous** part of an array.

**Example 1:**

```
Input: nums = [1,3,5,2,7,5], minK = 1, maxK = 5
Output: 2
Explanation: The fixed-bound subarrays are [1,3,5] and [1,3,5,2].
```

**Example 2:**

```
Input: nums = [1,1,1,1], minK = 1, maxK = 1
Output: 10
Explanation: Every subarray of nums is a fixed-bound subarray. There are 10 possible subarrays.
```

**Constraints:**

- `2 <= nums.length <= 105`
- `1 <= nums[i], minK, maxK <= 106`

## Hints

- Can you solve the problem if all the numbers in the array were between minK and maxK inclusive?
- Think of the inclusion-exclusion principle.
- Divide the array into multiple subarrays such that each number in each subarray is between minK and maxK inclusive, solve the previous problem for each subarray, and sum all the answers.

## Similar Questions

- [统计「优美子数组」](https://leetcode.cn/problems/count-number-of-nice-subarrays/) (Medium)
- [绝对差不超过限制的最长连续子数组](https://leetcode.cn/problems/longest-continuous-subarray-with-absolute-diff-less-than-or-equal-to-limit/) (Medium)
- [边界元素是最大值的子数组数目](https://leetcode.cn/problems/find-the-number-of-subarrays-where-boundary-elements-are-maximum/) (Hard)
- [统计宽界子数组的数目](https://leetcode.cn/problems/count-subarrays-with-loose-bounds/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def countSubarrays(self, nums: List[int], minK: int, maxK: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long countSubarrays(vector<int>& nums, int minK, int maxK) {
        
    }
};
```
