---
id: "3685"
slug: "subsequence-sum-after-capping-elements"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","two-pointers","dynamic-programming","sorting"]
ac_rate: 33.61960822155746
likes: 25
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/subsequence-sum-after-capping-elements/"
leetcode_com_url: "https://leetcode.com/problems/subsequence-sum-after-capping-elements/"
---

# 3685. 含上限元素的子序列和 / Subsequence Sum After Capping Elements

## 中文题目

给你一个大小为 `n` 的整数数组 `nums` 和一个正整数 `k`。

通过将每个元素 `nums[i]` 替换为 `min(nums[i], x)`，可以得到一个由值 `x` **限制**（capped）的数组。

对于从 1 到 `n` 的每个整数 `x`，确定是否可以从由 `x` 限制的数组中选择一个 **子序列**，使所选元素的和 **恰好** 为 `k`。

返回一个下标从 **0** 开始的布尔数组 `answer`，其大小为 `n`，其中 `answer[i]` 为 `true` 表示当 `x = i + 1` 时可以选出满足要求的子序列；否则为 `false`。

**子序列** 是一个从数组中通过删除一些或不删除任何元素（且不改变剩余元素顺序）派生出来的 **非空** 数组。

**示例 1：**

**输入：** nums = \[4,3,2,4\], k = 5

**输出：** \[false,false,true,true\]

**解释：**

- 对于 `x = 1`，限制后的数组为 `[1, 1, 1, 1]`。可能的和为 `1, 2, 3, 4`，因此无法选出和为 `5` 的子序列。
- 对于 `x = 2`，限制后的数组为 `[2, 2, 2, 2]`。可能的和为 `2, 4, 6, 8`，因此无法选出和为 `5` 的子序列。
- 对于 `x = 3`，限制后的数组为 `[3, 3, 2, 3]`。可以选择子序列 `[2, 3]`，其和为 `5`，能选出满足要求的子序列。
- 对于 `x = 4`，限制后的数组为 `[4, 3, 2, 4]`。可以选择子序列 `[3, 2]`，其和为 `5`，能选出满足要求的子序列。

**示例 2：**

**输入：** nums = \[1,2,3,4,5\], k = 3

**输出：** \[true,true,true,true,true\]

**解释：**

对于每个值 `x`，总是可以从限制后的数组中选择一个子序列，其和正好为 `3`。

**提示：**

- `1 <= n == nums.length <= 4000`
- `1 <= nums[i] <= n`
- `1 <= k <= 4000`

## English Statement

You are given an integer array `nums` of size `n` and a positive integer `k`.

An array **capped** by value `x` is obtained by replacing every element `nums[i]` with `min(nums[i], x)`.

For each integer `x` from 1 to `n`, determine whether it is possible to choose a **subsequence** from the array capped by `x` such that the sum of the chosen elements is **exactly** `k`.

Return a **0-indexed** boolean array `answer` of size `n`, where `answer[i]` is `true` if it is possible when using `x = i + 1`, and `false` otherwise.

**Example 1:**

**Input:** nums = \[4,3,2,4\], k = 5

**Output:** \[false,false,true,true\]

**Explanation:**

- For `x = 1`, the capped array is `[1, 1, 1, 1]`. Possible sums are `1, 2, 3, 4`, so it is impossible to form a sum of `5`.
- For `x = 2`, the capped array is `[2, 2, 2, 2]`. Possible sums are `2, 4, 6, 8`, so it is impossible to form a sum of `5`.
- For `x = 3`, the capped array is `[3, 3, 2, 3]`. A subsequence `[2, 3]` sums to `5`, so it is possible.
- For `x = 4`, the capped array is `[4, 3, 2, 4]`. A subsequence `[3, 2]` sums to `5`, so it is possible.

**Example 2:**

**Input:** nums = \[1,2,3,4,5\], k = 3

**Output:** \[true,true,true,true,true\]

**Explanation:**

For every value of `x`, it is always possible to select a subsequence from the capped array that sums exactly to `3`.

**Constraints:**

- `1 <= n == nums.length <= 4000`
- `1 <= nums[i] <= n`
- `1 <= k <= 4000`

## Hints

- Sort the array `nums` in descending order.
- Build a knapsack DP table `dp[idx][sum]` where `dp[idx][sum] == true` if and only if there exists a subsequence of `nums[idx]` through the end that sums exactly to `sum`.
- Observe that capping all values above `x` to `x` in a sorted array is equivalent to taking the first `t` elements (those originally > `x`) and treating each as `x`. Precompute which multiples of `x` up to `t * x` are selectable.
- For each cap value `x` from 1 to `n`, let `t` be the number of elements in nums originally greater than `x`. Then iterate over all sums `s` with `dp[t][s] == true` and all counts `m` from 0 to `t`; if there exists an `m` such that `s + m * x == k`, set `answer[x-1]` to true. Otherwise, it remains false.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def subsequenceSumAfterCapping(self, nums: List[int], k: int) -> List[bool]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<bool> subsequenceSumAfterCapping(vector<int>& nums, int k) {
        
    }
};
```
