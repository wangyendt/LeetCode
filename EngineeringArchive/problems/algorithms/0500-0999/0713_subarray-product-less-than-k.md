---
id: "713"
slug: "subarray-product-less-than-k"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","binary-search","prefix-sum","sliding-window"]
ac_rate: 54.431050074545595
likes: 939
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/subarray-product-less-than-k/"
leetcode_com_url: "https://leetcode.com/problems/subarray-product-less-than-k/"
---

# 713. 乘积小于 K 的子数组 / Subarray Product Less Than K

## 中文题目

给定一个整数数组 `nums` 和一个整数 `k`。

请你返回 **子数组** 内所有元素的 **乘积严格小于** `k` 的连续子数组的数目。

**示例 1：**

```
输入：nums = [10,5,2,6], k = 100
输出：8
解释：8 个乘积小于 100 的子数组分别为：[10]、[5]、[2]、[6]、[10,5]、[5,2]、[2,6]、[5,2,6]。
需要注意的是 [10,5,2] 并不是乘积小于 100 的子数组。
```

**示例 2：**

```
输入：nums = [1,2,3], k = 0
输出：0
```

**提示:**

- `1 <= nums.length <= 3 * 104`
- `1 <= nums[i] <= 1000`
- `0 <= k <= 106`

## English Statement

You are given an array of integers `nums` and an integer `k`.

Return the number of contiguous subarrays where the **product** of all the elements in the **subarray** is **strictly less** than `k`.

**Example 1:**

```
Input: nums = [10,5,2,6], k = 100
Output: 8
Explanation: The 8 subarrays that have product less than 100 are:
[10], [5], [2], [6], [10, 5], [5, 2], [2, 6], [5, 2, 6]
Note that [10, 5, 2] is not included as the product of 100 is not strictly less than k.
```

**Example 2:**

```
Input: nums = [1,2,3], k = 0
Output: 0
```

**Constraints:**

- `1 <= nums.length <= 3 * 104`
- `1 <= nums[i] <= 1000`
- `0 <= k <= 106`

## Hints

- For each j, let opt(j) be the smallest i so that nums\[i\] \* nums\[i+1\] \* ... \* nums\[j\] is less than k. opt is an increasing function.

## Similar Questions

- [乘积最大子数组](https://leetcode.cn/problems/maximum-product-subarray/) (Medium)
- [和等于 k 的最长子数组长度](https://leetcode.cn/problems/maximum-size-subarray-sum-equals-k/) (Medium)
- [和为 K 的子数组](https://leetcode.cn/problems/subarray-sum-equals-k/) (Medium)
- [小于 K 的两数之和](https://leetcode.cn/problems/two-sum-less-than-k/) (Easy)
- [股票平滑下跌阶段的数目](https://leetcode.cn/problems/number-of-smooth-descent-periods-of-a-stock/) (Medium)
- [统计得分小于 K 的子数组数目](https://leetcode.cn/problems/count-subarrays-with-score-less-than-k/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def numSubarrayProductLessThanK(self, nums: list[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numSubarrayProductLessThanK(vector<int>& nums, int k) {
        
    }
};
```
