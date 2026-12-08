---
id: "3670"
slug: "maximum-product-of-two-integers-with-no-common-bits"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","array","dynamic-programming"]
ac_rate: 29.037647582980618
likes: 11
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-product-of-two-integers-with-no-common-bits/"
leetcode_com_url: "https://leetcode.com/problems/maximum-product-of-two-integers-with-no-common-bits/"
---

# 3670. 没有公共位的整数最大乘积 / Maximum Product of Two Integers With No Common Bits

## 中文题目

给你一个整数数组 `nums`。

请你找到两个 **不同** 的下标 `i` 和 `j`，使得 `nums[i] * nums[j]` 的 **乘积最大化** ，并且 `nums[i]` 和 `nums[j]` 的二进制表示中没有任何公共的置位 (set bit)。

返回这样一对数的 **最大** 可能乘积。如果不存在这样的数对，则返回 0。

**示例 1：**

**输入：**nums = \[1,2,3,4,5,6,7\]

**输出：**12

**解释：**

最佳数对为 3 (011) 和 4 (100)。它们没有公共的置位，并且 `3 * 4 = 12`。

**示例 2：**

**输入：**nums = \[5,6,4\]

**输出:** 0

**解释：**

每一对数字都有至少一个公共置位。因此，答案是 0。

**示例 3：**

**输入：**nums = \[64,8,32\]

**输出：**2048

**解释：**

没有任意一对数字共享公共置位，因此答案是两个最大元素的乘积：64 和 32 (`64 * 32 = 2048`)。

**提示：**

- `2 <= nums.length <= 105`
- `1 <= nums[i] <= 106`

## English Statement

You are given an integer array `nums`.

Your task is to find two **distinct** indices `i` and `j` such that the product `nums[i] * nums[j]` is **maximized,** and the binary representations of `nums[i]` and `nums[j]` do not share any common set bits.

Return the **maximum** possible product of such a pair. If no such pair exists, return 0.

**Example 1:**

**Input:** nums = \[1,2,3,4,5,6,7\]

**Output:** 12

**Explanation:**

The best pair is 3 (011) and 4 (100). They share no set bits and `3 * 4 = 12`.

**Example 2:**

**Input:** nums = \[5,6,4\]

**Output:** 0

**Explanation:**

Every pair of numbers has at least one common set bit. Hence, the answer is 0.

**Example 3:**

**Input:** nums = \[64,8,32\]

**Output:** 2048

**Explanation:**

No pair of numbers share a common bit, so the answer is the product of the two maximum elements, 64 and 32 (`64 * 32 = 2048`).

**Constraints:**

- `2 <= nums.length <= 105`
- `1 <= nums[i] <= 106`

## Hints

- Think of each number as a mask: treat `nums[i]` as a bitmask.
- Create an array `dp` of size `1 << B`, where `B` is your bit‑width.
- Initialize `dp[mask]` to the maximum `nums[i]` exactly equal to that `mask`, or 0 if none.
- For each `m`, propagate to all its super‑masks `M`: `dp[m] = max(dp[m], dp[M])`
- For a number `x` with mask `mx`, compute its "complement mask" as `cm = ~mx & ((1 << B)-1)`.
- The best disjoint partner is then `dp[cm]`.
- Loop over all `x` in `nums`, look up `dp[cm]`, and track the maximum `x * partner`.

## Similar Questions

- [划分为k个相等的子集](https://leetcode.cn/problems/partition-to-k-equal-sum-subsets/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maxProduct(vector<int>& nums) {
        
    }
};
```
