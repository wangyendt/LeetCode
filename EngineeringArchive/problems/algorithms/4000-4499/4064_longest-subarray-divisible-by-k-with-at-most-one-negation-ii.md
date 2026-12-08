---
id: "4064"
slug: "longest-subarray-divisible-by-k-with-at-most-one-negation-ii"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","hash-table","binary-search","prefix-sum"]
ac_rate: 42.48798076923077
likes: 0
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/longest-subarray-divisible-by-k-with-at-most-one-negation-ii/"
leetcode_com_url: "https://leetcode.com/problems/longest-subarray-divisible-by-k-with-at-most-one-negation-ii/"
---

# 4064. 至多一次取反能被 K 整除的最长子数组 II / Longest Subarray Divisible by K with At Most One Negation II

## 中文题目

给你一个整数数组 `nums` 和一个整数 `k`。

如果一个子数组的和能够被 `k` 整除，或者在 **将该子数组中的一个元素取反** 后能使和被 `k` 整除，则称该子数组是 **有效的** 。

将一个元素取反意味着将其值 `x` 替换为 `-x`。

返回 **最长有效子数组的长度** 。如果不存在有效的子数组，则返回 0。

**子数组** 是数组中一个连续且非空的元素序列。

**示例 1：**

**输入：** nums = \[4,1,2\], k = 3

**输出：** 3

**解释：**

- 整个数组的和为 7，且 `7 % 3 = 1`，因此它不能被 `k = 3` 整除。
- 将 `nums[2] = 2` 取反，其和变为 `4 + 1 − 2 = 3`，能够被 `k` 整除。
- 因此，整个数组是一个有效子数组，其长度为 3。

**示例 2：**

**输入：** nums = \[5,3,4\], k = 7

**输出：** 2

**解释：**

- 整个数组的和为 12，且将其中任何一个元素取反都无法使其和被 7 整除。
- 然而，子数组 `[3, 4]` 的和为 7，无需任何取反操作即可被 `k = 7` 整除。
- 因此，最长有效子数组的长度为 2。

**示例 3：**

**输入：** nums = \[2,2,5\], k = 6

**输出：** 2

**解释：**

- 整个数组的和为 9，且将其中任何一个元素取反都无法使其和被 6 整除。
- 子数组 `[2, 2]` 的和为 4。将其中任意一个元素取反会使其变为 `[-2, 2]` 或 `[2, -2]`，这两者的和皆为 0。
- 因此，最长有效子数组的长度为 2。

**提示：**

- `1 <= nums.length <= 105`
- `-105 <= nums[i] <= 105`
- `1 <= k <= 3000`

## English Statement

You are given an integer array `nums` and an integer `k`.

A subarray is **valid** if its sum is divisible by `k`, or can become divisible by `k` by **negating one element within that subarray**.

Negating an element means replacing its value `x` with `-x`.

Return the **length of the longest valid subarray**. If no valid subarray exists, return 0.

**Example 1:**

**Input:** nums = \[4,1,2\], k = 3

**Output:** 3

**Explanation:**

- The sum of the entire array is 7, and `7 % 3 = 1`, so it is not divisible by `k = 3`.
- Negating `nums[2] = 2` changes the sum to `4 + 1 − 2 = 3`, which is divisible by `k`.
- Therefore, the entire array is a valid subarray, giving a length of 3.

**Example 2:**

**Input:** nums = \[5,3,4\], k = 7

**Output:** 2

**Explanation:**

- The sum of the entire array is 12, and negating any one of its elements does not make its sum divisible by 7.
- However, the subarray `[3, 4]` has a sum of 7, which is divisible by `k = 7` without any negation.
- Therefore, the longest valid subarray has a length of 2.

**Example 3:**

**Input:** nums = \[2,2,5\], k = 6

**Output:** 2

**Explanation:**

- The sum of the entire array is 9, and negating any one of its elements does not make its sum divisible by 6.
- The subarray `[2, 2]` has a sum of 4. Negating either element changes it to `[-2, 2]` or `[2, -2]`, both of which have a sum of 0.
- Therefore, the longest valid subarray has a length of 2.

**Constraints:**

- `1 <= nums.length <= 105​​​​​​​`
- `-105 <= nums[i] <= 105`
- `1 <= k <= 3000`​​​​​​​

## Hints

- **1a (Incremental Prefix Remainders)**: Let `P[i]` be the sum of the first `i` elements modulo `k`. Negating `nums[t]` requires `P[r + 1] == (P[l] + 2 * nums[t]) mod k`, where `l <= t <= r`.
- **1b (Incremental Prefix Remainders)**: Keep the earliest index of every prefix remainder. For each doubled remainder `d`, a prefix remainder `q` only needs to contribute once: at the first occurrence of `d` after `q` first appears.
- **1c (Incremental Prefix Remainders)**: List prefix remainders in the order they first appear. For each `d`, remember how many entries have already been processed. Update only the new entries, giving `O(n + k2)` total time.
- **2a (Offline Prefix Remainders)**: Fix the remainders at the two boundaries. If any subarray with those boundary remainders is valid, extending it to the earliest left boundary and latest right boundary with the same remainders preserves validity.
- **2b (Offline Prefix Remainders)**: For boundary remainders `q` and `c`, check whether their resulting interval contains an element whose doubled remainder is `(c - q + k) mod k`. Equal boundary remainders already give a divisible sum.
- **2c (Offline Prefix Remainders)**: Scan backward while maintaining the next occurrence of each doubled remainder. At the earliest occurrence of each prefix remainder, check all possible right-boundary remainders. This takes `O(n + k2)` time.

## Similar Questions

- [至多一次取反能被 K 整除的最长子数组 I](https://leetcode.cn/problems/longest-subarray-divisible-by-k-with-at-most-one-negation-i/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def longestSubarray(self, nums: list[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int longestSubarray(vector<int>& nums, int k) {
        
    }
};
```
