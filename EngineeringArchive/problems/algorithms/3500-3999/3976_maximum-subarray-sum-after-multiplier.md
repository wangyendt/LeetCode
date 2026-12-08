---
id: "3976"
slug: "maximum-subarray-sum-after-multiplier"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming"]
ac_rate: 35.18875723339763
likes: 7
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-subarray-sum-after-multiplier/"
leetcode_com_url: "https://leetcode.com/problems/maximum-subarray-sum-after-multiplier/"
---

# 3976. 乘以系数后最大子数组和 / Maximum Subarray Sum After Multiplier

## 中文题目

给你一个整数数组 `nums` 和一个正整数 `k`。

你必须选择 `nums` 的一个 **子数组** 并执行以下操作之一：

1. 将所选子数组中的每个数字乘以 `k`。
2. 将所选子数组中的每个数字除以 `k`。

   - 当正数除以 `k` 时，除法结果 **向下取整**。
   - 当负数除以 `k` 时，除法结果 **向上取整**。

返回结果数组中 **非空** 子数组的 **最大** 可能和。

注意，用于执行操作的 **子数组** 与用于求和的 **子数组** 可以是 **不同** 的。

**子数组** 是数组中一段连续的 **非空** 元素序列。

**示例 1：**

**输入：** nums = \[1,-2,3,4,-5\], k = 2

**输出：** 14

**解释：**

- 将子数组 `[3, 4]` 中的每个数字乘以 2。
- 结果为 `nums = [1, -2, 6, 8, -5]`。
- 和最大的子数组是 `[6, 8]`，因此输出为 `6 + 8 = 14`。

**示例 2：**

**输入：** nums = \[-5,-4,-3\], k = 2

**输出：** -1

**解释：**

- 将子数组 `[-3]` 中的每个数字除以 2。
- 结果为 `nums = [-5, -4, -1]`。
- 和最大的子数组是 `[-1]`，因此输出为 -1。

**提示：**

- `1 <= nums.length <= 105`
- `-105 <= nums[i] <= 105`
- `1 <= k <= 105`

## English Statement

You are given an integer array `nums` and a positive integer `k`.

You must choose **exactly** one subarray of `nums` and perform **exactly** one of the following operations:

1. Multiply each number in the chosen subarray by `k`.
2. Divide each number in the chosen subarray by `k`.

   - When dividing a positive number by `k`, use the **floor** value of the division result.
   - When dividing a negative number by `k`, use the **ceiling** value of the division result.

Return the **maximum** possible sum of a **non-empty** subarray in the resulting array.

Note that the subarray chosen for the operation and the subarray chosen for the sum may be **different**.

**Example 1:**

**Input:** nums = \[1,-2,3,4,-5\], k = 2

**Output:** 14

**Explanation:**

- Multiply each number in the subarray `[3, 4]` by 2.
- This results in `nums = [1, -2, 6, 8, -5]`.
- The subarray with the largest sum is `[6, 8]`, so the output is `6 + 8 = 14`.

**Example 2:**

**Input:** nums = \[-5,-4,-3\], k = 2

**Output:** -1

**Explanation:**

- Divide each number in the subarray `[-3]` by 2.
- This results in `nums = [-5, -4, -1]`.
- The subarray with the largest sum is `[-1]`, so the output is -1.

**Constraints:**

- `1 <= nums.length <= 105`
- `-105 <= nums[i] <= 105`
- `1 <= k <= 105`

## Hints

- Use a Kadane-style dynamic programming where the maximum-sum subarray is built from left to right.
- Keep states for four cases: no operation used yet, currently multiplying, currently dividing, and operation already finished.
- The divide value should be computed as truncation toward zero: floor for positive numbers and ceiling for negative numbers.
- The answer is the maximum value over all states and all ending positions.

## Similar Questions

_No similar questions listed._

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
