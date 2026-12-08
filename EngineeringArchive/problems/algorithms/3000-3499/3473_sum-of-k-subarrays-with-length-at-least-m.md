---
id: "3473"
slug: "sum-of-k-subarrays-with-length-at-least-m"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming","prefix-sum"]
ac_rate: 38.37569745815251
likes: 14
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/sum-of-k-subarrays-with-length-at-least-m/"
leetcode_com_url: "https://leetcode.com/problems/sum-of-k-subarrays-with-length-at-least-m/"
---

# 3473. 长度至少为 M 的 K 个子数组之和 / Sum of K Subarrays With Length at Least M

## 中文题目

给你一个整数数组 `nums` 和两个整数 `k` 和 `m`。

返回数组 `nums` 中 `k` 个不重叠子数组的 **最大** 和，其中每个子数组的长度 **至少** 为 `m`。

**子数组** 是数组中的一个连续序列。

**示例 1：**

**输入:** nums = \[1,2,-1,3,3,4\], k = 2, m = 2

**输出:** 13

**解释:**

最优的选择是:

- 子数组 `nums[3..5]` 的和为 `3 + 3 + 4 = 10`（长度为 `3 >= m`）。
- 子数组 `nums[0..1]` 的和为 `1 + 2 = 3`（长度为 `2 >= m`）。

总和为 `10 + 3 = 13`。

**示例 2：**

**输入:** nums = \[-10,3,-1,-2\], k = 4, m = 1

**输出:** -10

**解释:**

最优的选择是将每个元素作为一个子数组。输出为 `(-10) + 3 + (-1) + (-2) = -10`。

**提示:**

- `1 <= nums.length <= 2000`
- `-104 <= nums[i] <= 104`
- `1 <= k <= floor(nums.length / m)`
- `1 <= m <= 3`

## English Statement

You are given an integer array `nums` and two integers, `k` and `m`.

Return the **maximum** sum of `k` non-overlapping subarrays of `nums`, where each subarray has a length of **at least** `m`.

**Example 1:**

**Input:** nums = \[1,2,-1,3,3,4\], k = 2, m = 2

**Output:** 13

**Explanation:**

The optimal choice is:

- Subarray `nums[3..5]` with sum `3 + 3 + 4 = 10` (length is `3 >= m`).
- Subarray `nums[0..1]` with sum `1 + 2 = 3` (length is `2 >= m`).

The total sum is `10 + 3 = 13`.

**Example 2:**

**Input:** nums = \[-10,3,-1,-2\], k = 4, m = 1

**Output:** -10

**Explanation:**

The optimal choice is choosing each element as a subarray. The output is `(-10) + 3 + (-1) + (-2) = -10`.

**Constraints:**

- `1 <= nums.length <= 2000`
- `-104 <= nums[i] <= 104`
- `1 <= k <= floor(nums.length / m)`
- `1 <= m <= 3`

## Hints

- Dynamic Programming
- Prefix Sum
- Let `dp[i][j]` be the maximum sum with `i` subarrays for the first `j` elements

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxSum(self, nums: List[int], k: int, m: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxSum(vector<int>& nums, int k, int m) {
        
    }
};
```
