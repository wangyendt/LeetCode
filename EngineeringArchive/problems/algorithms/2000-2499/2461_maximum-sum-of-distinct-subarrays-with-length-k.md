---
id: "2461"
slug: "maximum-sum-of-distinct-subarrays-with-length-k"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","sliding-window"]
ac_rate: 49.06415042405684
likes: 121
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-sum-of-distinct-subarrays-with-length-k/"
leetcode_com_url: "https://leetcode.com/problems/maximum-sum-of-distinct-subarrays-with-length-k/"
---

# 2461. 长度为 K 子数组中的最大和 / Maximum Sum of Distinct Subarrays With Length K

## 中文题目

给你一个整数数组 `nums` 和一个整数 `k` 。请你从 `nums` 中满足下述条件的全部子数组中找出最大子数组和：

- 子数组的长度是 `k`，且
- 子数组中的所有元素 **各不相同 。**

返回满足题面要求的最大子数组和。如果不存在子数组满足这些条件，返回 `0` 。

**子数组** 是数组中一段连续非空的元素序列。

**示例 1：**

```
输入：nums = [1,5,4,2,9,9,9], k = 3
输出：15
解释：nums 中长度为 3 的子数组是：
- [1,5,4] 满足全部条件，和为 10 。
- [5,4,2] 满足全部条件，和为 11 。
- [4,2,9] 满足全部条件，和为 15 。
- [2,9,9] 不满足全部条件，因为元素 9 出现重复。
- [9,9,9] 不满足全部条件，因为元素 9 出现重复。
因为 15 是满足全部条件的所有子数组中的最大子数组和，所以返回 15 。
```

**示例 2：**

```
输入：nums = [4,4,4], k = 3
输出：0
解释：nums 中长度为 3 的子数组是：
- [4,4,4] 不满足全部条件，因为元素 4 出现重复。
因为不存在满足全部条件的子数组，所以返回 0 。
```

**提示：**

- `1 <= k <= nums.length <= 105`
- `1 <= nums[i] <= 105`

## English Statement

You are given an integer array `nums` and an integer `k`. Find the maximum subarray sum of all the subarrays of `nums` that meet the following conditions:

- The length of the subarray is `k`, and
- All the elements of the subarray are **distinct**.

Return *the maximum subarray sum of all the subarrays that meet the conditions**.* If no subarray meets the conditions, return `0`.

*A **subarray** is a contiguous non-empty sequence of elements within an array.*

**Example 1:**

```
Input: nums = [1,5,4,2,9,9,9], k = 3
Output: 15
Explanation: The subarrays of nums with length 3 are:
- [1,5,4] which meets the requirements and has a sum of 10.
- [5,4,2] which meets the requirements and has a sum of 11.
- [4,2,9] which meets the requirements and has a sum of 15.
- [2,9,9] which does not meet the requirements because the element 9 is repeated.
- [9,9,9] which does not meet the requirements because the element 9 is repeated.
We return 15 because it is the maximum subarray sum of all the subarrays that meet the conditions
```

**Example 2:**

```
Input: nums = [4,4,4], k = 3
Output: 0
Explanation: The subarrays of nums with length 3 are:
- [4,4,4] which does not meet the requirements because the element 4 is repeated.
We return 0 because no subarrays meet the conditions.
```

**Constraints:**

- `1 <= k <= nums.length <= 105`
- `1 <= nums[i] <= 105`

## Hints

- Which elements change when moving from the subarray of size k that ends at index i to the subarray of size k that ends at index i + 1?
- Only two elements change, the element at i + 1 is added into the subarray, and the element at i - k + 1 gets removed from the subarray.
- Iterate through each subarray of size k and keep track of the sum of the subarray and the frequency of each element.

## Similar Questions

- [最大连续1的个数 III](https://leetcode.cn/problems/max-consecutive-ones-iii/) (Medium)
- [最长优雅子数组](https://leetcode.cn/problems/longest-nice-subarray/) (Medium)
- [子字符串的最优划分](https://leetcode.cn/problems/optimal-partition-of-string/) (Medium)
- [统计好子数组的数目](https://leetcode.cn/problems/count-the-number-of-good-subarrays/) (Medium)
- [最大好子数组和](https://leetcode.cn/problems/maximum-good-subarray-sum/) (Medium)
- [长度为 K 的子数组的能量值 I](https://leetcode.cn/problems/find-the-power-of-k-size-subarrays-i/) (Medium)
- [长度为 K 的子数组的能量值 II](https://leetcode.cn/problems/find-the-power-of-k-size-subarrays-ii/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maximumSubarraySum(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maximumSubarraySum(vector<int>& nums, int k) {
        
    }
};
```
