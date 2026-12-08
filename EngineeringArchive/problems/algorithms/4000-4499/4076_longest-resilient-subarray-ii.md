---
id: "4076"
slug: "longest-resilient-subarray-ii"
difficulty: "Medium"
category: "Algorithms"
tags: []
ac_rate: 72.63598326359832
likes: 0
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/longest-resilient-subarray-ii/"
leetcode_com_url: "https://leetcode.com/problems/longest-resilient-subarray-ii/"
---

# 4076. 最长有韧性的子数组 II / Longest Resilient Subarray II

## 中文题目

给你一个整数数组 `nums` 和一个整数 `k`。

如果对一个子数组中的 **每一个** 元素，**删除** 该元素后，**剩余** 元素的 **和能被** `k` **整除** ，那么称它是 **有韧性的** 。

对于长度为 1 的子数组，剩余元素的和为 0，可以被 `k` 整除。

返回 **最长有韧性子数组** 的长度。

**子数组** 是数组中连续的 **非空** 元素序列。

**示例 1：**

**输入：** nums = \[2,4,6,3\], k = 2

**输出：** 3

**解释：**

子数组 `[2, 4, 6]` 的和为 12，删除 2、4 和 6 后的剩余和分别为 10、8 和 6，它们都能被 2 整除。因此，答案是 3。

**示例 2：**

**输入：** nums = \[1,4,7,1\], k = 3

**输出：** 4

**解释：**

子数组 `[1, 4, 7, 1]` 的和为 13，删除 1、4、7 和 1 后的剩余和分别为 12、9、6 和 12，它们都能被 3 整除。因此，答案是 4。

**示例 3：**

**输入：** nums = \[5,5,4,8\], k = 4

**输出：** 2

**解释：**

`[5, 5]` 不是有韧性的，因为删除任意一个 5 都会剩下 5，而 5 不能被 4 整除。

子数组 `[4, 8]` 的和为 12，删除 4 和 8 后的剩余和分别为 8 和 4，它们都能被 4 整除。因此，答案是 2。

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 105`
- `1 <= k <= 105`

## English Statement

You are given an integer array `nums` and an integer `k`.

A subarray is **resilient** if, for **every** position in it, deleting the element at that position leaves the **remaining** elements with a **sum divisible** by `k`.

For a subarray of length 1, the remaining sum is 0, which is divisible by `k`.

Return the length of the **longest resilient subarray**.

**Example 1:**

**Input:** nums = \[2,4,6,3\], k = 2

**Output:** 3

**Explanation:**

The subarray `[2, 4, 6]` sums to 12. Deleting 2, 4, or 6 leaves a sum of 10, 8, or 6, respectively, each of which is divisible by 2. Therefore, the answer is 3.

**Example 2:**

**Input:** nums = \[1,4,7,1\], k = 3

**Output:** 4

**Explanation:**

The subarray `[1, 4, 7, 1]` sums to 13. Deleting the first 1, the 4, the 7, or the last 1 leaves a sum of 12, 9, 6, or 12, respectively, each of which is divisible by 3. Therefore, the answer is 4.

**Example 3:**

**Input:** nums = \[5,5,4,8\], k = 4

**Output:** 2

**Explanation:**

The subarray `[5, 5]` is not resilient, since deleting either 5 leaves a sum of 5, which is not divisible by 4.

The subarray `[4, 8]` sums to 12. Deleting 4 or 8 leaves a sum of 8 or 4, respectively, each of which is divisible by 4. Therefore, the answer is 2.

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 105`
- `1 <= k <= 105`

## Hints

- If deleting any element leaves a sum divisible by `k`, all elements of the subarray must have the same remainder modulo `k`. Split the array into maximal contiguous runs of equal remainders.
- For a run with remainder `r`, a subarray of length `L` is resilient exactly when `(L - 1) * r` is divisible by `k`.
- Let `d = k / gcd(r, k)`. For a run of length `m`, its longest resilient subarray has length `1 + floor((m - 1) / d) * d`.

## Similar Questions

- [最长有韧性的子数组 I](https://leetcode.cn/problems/longest-resilient-subarray-i/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def resilientSubarray(self, nums: list[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int resilientSubarray(vector<int>& nums, int k) {
        
    }
};
```
