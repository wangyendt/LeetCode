---
id: "3605"
slug: "minimum-stability-factor-of-array"
difficulty: "Hard"
category: "Algorithms"
tags: ["greedy","segment-tree","array","math","binary-search","number-theory"]
ac_rate: 45.009730330831246
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-stability-factor-of-array/"
leetcode_com_url: "https://leetcode.com/problems/minimum-stability-factor-of-array/"
---

# 3605. 数组的最小稳定性因子 / Minimum Stability Factor of Array

## 中文题目

给你一个整数数组 `nums` 和一个整数 `maxC`。

如果一个 **子数组** 的所有元素的最大公因数（简称 HCF） **大于或等于** 2，则称该子数组是**稳定的**。

一个数组的 **稳定性因子** 定义为其 **最长** 稳定子数组的长度。

你 **最多** 可以修改数组中的 `maxC` 个元素为任意整数。

在最多 `maxC` 次修改后，返回数组的 **最小** 可能稳定性因子。如果没有稳定的子数组，则返回 0。

**注意:**

- **子数组** 是数组中连续的元素序列。
- 数组的 **最大公因数（HCF）**是能同时整除数组中所有元素的最大整数。
- 如果长度为 1 的 **子数组** 中唯一元素大于等于 2，那么它是稳定的，因为 `HCF([x]) = x`。

**示例 1：**

**输入：**nums = \[3,5,10\], maxC = 1

**输出：**1

**解释：**

- 稳定的子数组 `[5, 10]` 的 `HCF = 5`，其稳定性因子为 2。
- 由于 `maxC = 1`，一个最优策略是将 `nums[1]` 改为 `7`，得到 `nums = [3, 7, 10]`。
- 现在，没有长度大于 1 的子数组的 `HCF >= 2`。因此，最小可能稳定性因子是 1。

**示例 2：**

**输入：**nums = \[2,6,8\], maxC = 2

**输出：**1

**解释：**

- 子数组 `[2, 6, 8]` 的 `HCF = 2`，其稳定性因子为 3。
- 由于 `maxC = 2`，一个最优策略是将 `nums[1]` 改为 3，并将 `nums[2]` 改为 5，得到 `nums = [2, 3, 5]`。
- 现在，没有长度大于 1 的子数组的 `HCF >= 2`。因此，最小可能稳定性因子是 1。

**示例 3：**

**输入：**nums = \[2,4,9,6\], maxC = 1

**输出：**2

**解释：**

- 稳定的子数组有：

  - `[2, 4]` 的 `HCF = 2`，稳定性因子为 2。
  - `[9, 6]` 的 `HCF = 3`，稳定性因子为 2。
- 由于 `maxC = 1`，由于存在两个独立的稳定子数组，稳定性因子 2 无法被进一步降低。因此，最小可能稳定性因子是 2。

**提示:**

- `1 <= n == nums.length <= 105`
- `1 <= nums[i] <= 109`
- `0 <= maxC <= n`

## English Statement

You are given an integer array `nums` and an integer `maxC`.

A **subarray** is called **stable** if the *highest common factor (HCF)* of all its elements is **greater than or equal to** 2.

The **stability factor** of an array is defined as the length of its **longest** stable subarray.

You may modify **at most** `maxC` elements of the array to any integer.

Return the **minimum** possible stability factor of the array after at most `maxC` modifications. If no stable subarray remains, return 0.

**Note:**

- The **highest common factor (HCF)** of an array is the largest integer that evenly divides all the array elements.
- A **subarray** of length 1 is stable if its only element is greater than or equal to 2, since `HCF([x]) = x`.

**Example 1:**

**Input:** nums = \[3,5,10\], maxC = 1

**Output:** 1

**Explanation:**

- The stable subarray `[5, 10]` has `HCF = 5`, which has a stability factor of 2.
- Since `maxC = 1`, one optimal strategy is to change `nums[1]` to `7`, resulting in `nums = [3, 7, 10]`.
- Now, no subarray of length greater than 1 has `HCF >= 2`. Thus, the minimum possible stability factor is 1.

**Example 2:**

**Input:** nums = \[2,6,8\], maxC = 2

**Output:** 1

**Explanation:**

- The subarray `[2, 6, 8]` has `HCF = 2`, which has a stability factor of 3.
- Since `maxC = 2`, one optimal strategy is to change `nums[1]` to 3 and `nums[2]` to 5, resulting in `nums = [2, 3, 5]`.
- Now, no subarray of length greater than 1 has `HCF >= 2`. Thus, the minimum possible stability factor is 1.

**Example 3:**

**Input:** nums = \[2,4,9,6\], maxC = 1

**Output:** 2

**Explanation:**

- The stable subarrays are:

  - `[2, 4]` with `HCF = 2` and stability factor of 2.
  - `[9, 6]` with `HCF = 3` and stability factor of 2.
- Since `maxC = 1`, the stability factor of 2 cannot be reduced due to two separate stable subarrays. Thus, the minimum possible stability factor is 2.

**Constraints:**

- `1 <= n == nums.length <= 105`
- `1 <= nums[i] <= 109`
- `0 <= maxC <= n`

## Hints

- Binary‐search the target length `k`
- For each `k`, use fast range‐GCD queries
- Greedily "hit" every window of size `k+1` with an edit if its `GCD > 1`

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minStable(self, nums: List[int], maxC: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minStable(vector<int>& nums, int maxC) {
        
    }
};
```
