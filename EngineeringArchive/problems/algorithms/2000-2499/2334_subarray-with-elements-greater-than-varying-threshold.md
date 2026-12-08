---
id: "2334"
slug: "subarray-with-elements-greater-than-varying-threshold"
difficulty: "Hard"
category: "Algorithms"
tags: ["stack","union-find","array","monotonic-stack"]
ac_rate: 49.74850968703428
likes: 48
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/subarray-with-elements-greater-than-varying-threshold/"
leetcode_com_url: "https://leetcode.com/problems/subarray-with-elements-greater-than-varying-threshold/"
---

# 2334. 元素值大于变化阈值的子数组 / Subarray With Elements Greater Than Varying Threshold

## 中文题目

给你一个整数数组 `nums` 和一个整数 `threshold` 。

找到长度为 `k` 的 `nums` 子数组，满足数组中 **每个** 元素都 **大于** `threshold / k` 。

请你返回满足要求的 **任意** 子数组的 **大小** 。如果没有这样的子数组，返回 `-1` 。

**子数组** 是数组中一段连续非空的元素序列。

**示例 1：**

```
输入：nums = [1,3,4,3,1], threshold = 6
输出：3
解释：子数组 [3,4,3] 大小为 3 ，每个元素都大于 6 / 3 = 2 。
注意这是唯一合法的子数组。
```

**示例 2：**

```
输入：nums = [6,5,6,5,8], threshold = 7
输出：1
解释：子数组 [8] 大小为 1 ，且 8 > 7 / 1 = 7 。所以返回 1 。
注意子数组 [6,5] 大小为 2 ，每个元素都大于 7 / 2 = 3.5 。
类似的，子数组 [6,5,6] ，[6,5,6,5] ，[6,5,6,5,8] 都是符合条件的子数组。
所以返回 2, 3, 4 和 5 都可以。
```

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i], threshold <= 109`

## English Statement

You are given an integer array `nums` and an integer `threshold`.

Find any subarray of `nums` of length `k` such that **every** element in the subarray is **greater** than `threshold / k`.

Return *the **size** of **any** such subarray*. If there is no such subarray, return `-1`.

A **subarray** is a contiguous non-empty sequence of elements within an array.

**Example 1:**

```
Input: nums = [1,3,4,3,1], threshold = 6
Output: 3
Explanation: The subarray [3,4,3] has a size of 3, and every element is greater than 6 / 3 = 2.
Note that this is the only valid subarray.
```

**Example 2:**

```
Input: nums = [6,5,6,5,8], threshold = 7
Output: 1
Explanation: The subarray [8] has a size of 1, and 8 > 7 / 1 = 7. So 1 is returned.
Note that the subarray [6,5] has a size of 2, and every element is greater than 7 / 2 = 3.5. 
Similarly, the subarrays [6,5,6], [6,5,6,5], [6,5,6,5,8] also satisfy the given conditions.
Therefore, 2, 3, 4, or 5 may also be returned.
```

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i], threshold <= 109`

## Hints

- For all elements to be greater than the threshold/length, the minimum element in the subarray must be greater than the threshold/length.
- For a given index, could you find the largest subarray such that the given index is the minimum element?
- Could you use a monotonic stack to get the next and previous smallest element for every index?

## Similar Questions

- [子数组最小乘积的最大值](https://leetcode.cn/problems/maximum-subarray-min-product/) (Medium)
- [含特定字母的最小子序列](https://leetcode.cn/problems/smallest-k-length-subsequence-with-occurrences-of-a-letter/) (Hard)
- [含最多 K 个可整除元素的子数组](https://leetcode.cn/problems/k-divisible-elements-subarrays/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def validSubarraySize(self, nums: List[int], threshold: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int validSubarraySize(vector<int>& nums, int threshold) {
        
    }
};
```
