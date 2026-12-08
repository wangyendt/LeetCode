---
id: "3381"
slug: "maximum-subarray-sum-with-length-divisible-by-k"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","prefix-sum"]
ac_rate: 46.69806300553427
likes: 61
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-subarray-sum-with-length-divisible-by-k/"
leetcode_com_url: "https://leetcode.com/problems/maximum-subarray-sum-with-length-divisible-by-k/"
---

# 3381. 长度可被 K 整除的子数组的最大元素和 / Maximum Subarray Sum With Length Divisible by K

## 中文题目

给你一个整数数组 `nums` 和一个整数 `k` 。

返回 `nums` 中一个 非空子数组 的 **最大** 和，要求该子数组的长度可以 **被** `k` **整除**。

**示例 1：**

**输入：** nums = \[1,2\], k = 1

**输出：** 3

**解释：**

子数组 `[1, 2]` 的和为 3，其长度为 2，可以被 1 整除。

**示例 2：**

**输入：** nums = \[-1,-2,-3,-4,-5\], k = 4

**输出：** -10

**解释：**

满足题意且和最大的子数组是 `[-1, -2, -3, -4]`，其长度为 4，可以被 4 整除。

**示例 3：**

**输入：** nums = \[-5,1,2,-3,4\], k = 2

**输出：** 4

**解释：**

满足题意且和最大的子数组是 `[1, 2, -3, 4]`，其长度为 4，可以被 2 整除。

**提示：**

- `1 <= k <= nums.length <= 2 * 105`
- `-109 <= nums[i] <= 109`

## English Statement

You are given an array of integers `nums` and an integer `k`.

Return the **maximum** sum of a subarray of `nums`, such that the size of the subarray is **divisible** by `k`.

**Example 1:**

**Input:** nums = \[1,2\], k = 1

**Output:** 3

**Explanation:**

The subarray `[1, 2]` with sum 3 has length equal to 2 which is divisible by 1.

**Example 2:**

**Input:** nums = \[-1,-2,-3,-4,-5\], k = 4

**Output:** -10

**Explanation:**

The maximum sum subarray is `[-1, -2, -3, -4]` which has length equal to 4 which is divisible by 4.

**Example 3:**

**Input:** nums = \[-5,1,2,-3,4\], k = 2

**Output:** 4

**Explanation:**

The maximum sum subarray is `[1, 2, -3, 4]` which has length equal to 4 which is divisible by 2.

**Constraints:**

- `1 <= k <= nums.length <= 2 * 105`
- `-109 <= nums[i] <= 109`

## Hints

- Maintain minimum prefix sum ending at every possible `index%k`.

## Similar Questions

- [和可被 K 整除的子数组](https://leetcode.cn/problems/subarray-sums-divisible-by-k/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maxSubarraySum(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maxSubarraySum(vector<int>& nums, int k) {
        
    }
};
```
