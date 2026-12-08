---
id: "4032"
slug: "longest-subarray-with-at-most-k-distinct-prime-factors"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","math","number-theory","sliding-window"]
ac_rate: 57.220101781170484
likes: 8
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/longest-subarray-with-at-most-k-distinct-prime-factors/"
leetcode_com_url: "https://leetcode.com/problems/longest-subarray-with-at-most-k-distinct-prime-factors/"
---

# 4032. 至多 K 个不同质因数集合的最长子数组 / Longest Subarray With at Most K Distinct Prime Factors

## 中文题目

给你一个由正整数组成的整数数组 `nums` 和一个整数 `k`。

一个 **子数组** 的 **质因数集合** 是其所有元素的 **不同****质** 因数的 **并集**。

返回 **最长子数组的长度** ，其质因数集合中包含的不同质因子数量不超过 `k` 。如果不存在这样的子数组，则返回 0。

**子数组** 是数组中一段连续 **非空** 的元素序列。

**质数** 是指在大于 1 的自然数中，除了 1 和它本身以外不再有其他因数的自然数。

**示例 1：**

**输入：** nums = \[7,6,10,12,11\], k = 3

**输出：** 3

**解释：**

子数组 `[6, 10, 12]`：

- 6 的不同质因数是 `{2, 3}`。
- 10 的不同质因数是 `{2, 5}`。
- 12 的不同质因数是 `{2, 3}`。
- 这些集合的并集是 `{2, 3, 5}`，包含 3 个不同质因数。

没有更长的子数组满足条件。因此，答案是 3。

**示例 2：**

**输入：** nums = \[4,6,9,18\], k = 4

**输出：** 4

**解释：**

整个数组 `[4, 6, 9, 18]`：

- 4 的不同质因数是 `{2}`。
- 6 的不同质因数是 `{2, 3}`。
- 9 的不同质因数是 `{3}`。
- 18 的不同质因数是 `{2, 3}`。
- 这些集合的并集是 `{2, 3}`，包含 2 个不同质因数。

因为 `2 <= 4`，所以整个数组是有效的。因此，答案是 4。

**示例 3：**

**输入：** nums = \[6,10,15\], k = 2

**输出：** 1

**解释：**

所有长度至少为 2 的子数组的质因数集合均为 `{2, 3, 5}`，包含 3 个不同质因数。

因为 `3 > 2`，只有长度为 1 的子数组是有效的。因此，答案是 1。

**提示：**

- `1 <= nums.length <= 105`
- `2 <= nums[i] <= 105`
- `1 <= k <= 104`

## English Statement

You are given an integer array `nums` consisting of positive integers and an integer `k`.

The **prime factor set** of a **subarray** is the **union** of the distinct **prime** factors of all its elements.

Return the length of the **longest** subarray whose prime factor set contains **at most** `k` distinct prime factors. If no such subarray exists, return 0.

**Example 1:**

**Input:** nums = \[7,6,10,12,11\], k = 3

**Output:** 3

**Explanation:**

Consider the subarray `[6, 10, 12]`:

- The distinct prime factors of 6 are `{2, 3}`.
- The distinct prime factors of 10 are `{2, 5}`.
- The distinct prime factors of 12 are `{2, 3}`.
- The union of these sets is `{2, 3, 5}`, which contains 3 distinct prime factors.

No longer subarray satisfies the condition. Therefore, the answer is 3.

**Example 2:**

**Input:** nums = \[4,6,9,18\], k = 4

**Output:** 4

**Explanation:**

Consider the entire array `[4, 6, 9, 18]`:

- The distinct prime factors of 4 are `{2}`.
- The distinct prime factors of 6 are `{2, 3}`.
- The distinct prime factors of 9 are `{3}`.
- The distinct prime factors of 18 are `{2, 3}`.
- The union of these sets is `{2, 3}`, which contains 2 distinct prime factors.

Since `2 <= 4`, the entire array is valid. Therefore, the answer is 4.

**Example 3:**

**Input:** nums = \[6,10,15\], k = 2

**Output:** 1

**Explanation:**

Every subarray of length at least 2 has prime factor set `{2, 3, 5}`, which contains 3 distinct prime factors.

Since `3 > 2`, only subarrays of length 1 are valid. Therefore, the answer is 1.

**Constraints:**

- `1 <= nums.length <= 105`
- `2 <= nums[i] <= 105`
- `1 <= k <= 104`

## Hints

- Precompute the distinct prime factors of every value, for example using a smallest-prime-factor sieve.
- Use a sliding window and maintain how many elements in the current window contain each prime factor. Shrink the window whenever the number of prime factors with a positive frequency exceeds `k`.

## Similar Questions

_No similar questions listed._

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
