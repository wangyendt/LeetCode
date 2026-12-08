---
id: "2809"
slug: "minimum-time-to-make-array-sum-at-most-x"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","dynamic-programming","sorting"]
ac_rate: 60.69666920925502
likes: 122
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-time-to-make-array-sum-at-most-x/"
leetcode_com_url: "https://leetcode.com/problems/minimum-time-to-make-array-sum-at-most-x/"
---

# 2809. 使数组和小于等于 x 的最少时间 / Minimum Time to Make Array Sum At Most x

## 中文题目

给你两个长度相等下标从 **0** 开始的整数数组 `nums1` 和 `nums2` 。每一秒，对于所有下标 `0 <= i < nums1.length` ，`nums1[i]` 的值都增加 `nums2[i]` 。操作 **完成后** ，你可以进行如下操作：

- 选择任一满足 `0 <= i < nums1.length` 的下标 `i` ，并使 `nums1[i] = 0` 。

同时给你一个整数 `x` 。

请你返回使 `nums1` 中所有元素之和 **小于等于** `x` 所需要的 **最少** 时间，如果无法实现，那么返回 `-1` 。

**示例 1：**

```
输入：nums1 = [1,2,3], nums2 = [1,2,3], x = 4
输出：3
解释：
第 1 秒，我们对 i = 0 进行操作，得到 nums1 = [0,2+2,3+3] = [0,4,6] 。
第 2 秒，我们对 i = 1 进行操作，得到 nums1 = [0+1,0,6+3] = [1,0,9] 。
第 3 秒，我们对 i = 2 进行操作，得到 nums1 = [1+1,0+2,0] = [2,2,0] 。
现在 nums1 的和为 4 。不存在更少次数的操作，所以我们返回 3 。
```

**示例 2：**

```
输入：nums1 = [1,2,3], nums2 = [3,3,3], x = 4
输出：-1
解释：不管如何操作，nums1 的和总是会超过 x 。
```

**提示：**

- `1 <= nums1.length <= 103`
- `1 <= nums1[i] <= 103`
- `0 <= nums2[i] <= 103`
- `nums1.length == nums2.length`
- `0 <= x <= 106`

## English Statement

You are given two **0-indexed** integer arrays `nums1` and `nums2` of equal length. Every second, for all indices `0 <= i < nums1.length`, value of `nums1[i]` is incremented by `nums2[i]`. **After** this is done, you can do the following operation:

- Choose an index `0 <= i < nums1.length` and make `nums1[i] = 0`.

You are also given an integer `x`.

Return *the **minimum** time in which you can make the sum of all elements of* `nums1` *to be **less than or equal** to* `x`, *or* `-1` *if this is not possible.*

**Example 1:**

```
Input: nums1 = [1,2,3], nums2 = [1,2,3], x = 4
Output: 3
Explanation: 
For the 1st second, we apply the operation on i = 0. Therefore nums1 = [0,2+2,3+3] = [0,4,6]. 
For the 2nd second, we apply the operation on i = 1. Therefore nums1 = [0+1,0,6+3] = [1,0,9]. 
For the 3rd second, we apply the operation on i = 2. Therefore nums1 = [1+1,0+2,0] = [2,2,0]. 
Now sum of nums1 = 4. It can be shown that these operations are optimal, so we return 3.

```

**Example 2:**

```
Input: nums1 = [1,2,3], nums2 = [3,3,3], x = 4
Output: -1
Explanation: It can be shown that the sum of nums1 will always be greater than x, no matter which operations are performed.
```

**Constraints:**

- `1 <= nums1.length <= 103`
- `1 <= nums1[i] <= 103`
- `0 <= nums2[i] <= 103`
- `nums1.length == nums2.length`
- `0 <= x <= 106`

## Hints

- It can be proven that in the optimal solution, for each index `i`, we only need to set `nums1[i]` to `0` at most once. (If we have to set it twice, we can simply remove the earlier set and all the operations “shift left” by `1`.)
- It can also be proven that if we select several indexes `i1, i2, ..., ik` and set `nums1[i1], nums1[i2], ..., nums1[ik]` to `0`, it’s always optimal to set them in the order of `nums2[i1] <= nums2[i2] <= ... <= nums2[ik]` (the larger the increase is, the later we should set it to `0`).
- Let’s sort all the values by `nums2` (in non-decreasing order). Let `dp[i][j]` represent the maximum total value that can be reduced if we do `j` operations on the first `i` elements. Then we have `dp[i][0] = 0` (for all `i = 0, 1, ..., n`) and `dp[i][j] = max(dp[i - 1][j], dp[i - 1][j - 1] + nums2[i - 1] * j + nums1[i - 1])` (for `1 <= i <= n` and `1 <= j <= i`).
- The answer is the minimum value of `t`, such that `0 <= t <= n` and `sum(nums1) + sum(nums2) * t - dp[n][t] <= x`, or `-1` if it doesn’t exist.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minimumTime(self, nums1: List[int], nums2: List[int], x: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumTime(vector<int>& nums1, vector<int>& nums2, int x) {
        
    }
};
```
