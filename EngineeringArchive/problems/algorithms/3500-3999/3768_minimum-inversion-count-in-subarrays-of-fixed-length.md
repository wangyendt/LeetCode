---
id: "3768"
slug: "minimum-inversion-count-in-subarrays-of-fixed-length"
difficulty: "Hard"
category: "Algorithms"
tags: ["segment-tree","array","sliding-window"]
ac_rate: 55.31471446436015
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-inversion-count-in-subarrays-of-fixed-length/"
leetcode_com_url: "https://leetcode.com/problems/minimum-inversion-count-in-subarrays-of-fixed-length/"
---

# 3768. 固定长度子数组中的最小逆序对数目 / Minimum Inversion Count in Subarrays of Fixed Length

## 中文题目

给你一个长度为 `n` 的整数数组 `nums` 和一个整数 `k`。

**逆序对** 是指 `nums` 中满足 `i < j` 且 `nums[i] > nums[j]` 的一对下标 `(i, j)`。

**子数组** 的 **逆序对数量** 是指该子数组内逆序对的个数。

返回 `nums` 中所有长度为 `k` 的 **子数组** 中的 **最小** 逆序对数量。

**子数组** 是数组中一个连续的非空元素序列。

**示例 1：**

**输入：**nums = \[3,1,2,5,4\], k = 3

**输出：**0

**解释：**

我们考虑所有长度为 `k = 3` 的子数组（下面的下标是相对于每个子数组而言的）：

- `[3, 1, 2]` 有 2 个逆序对：`(0, 1)` 和 `(0, 2)`。
- `[1, 2, 5]` 有 0 个逆序对。
- `[2, 5, 4]` 有 1 个逆序对：`(1, 2)`。

所有长度为 `3` 的子数组中，最小的逆序对数量是 0，由子数组 `[1, 2, 5]` 获得。

**示例 2：**

**输入：**nums = \[5,3,2,1\], k = 4

**输出：**6

**解释：**

只有一个长度为 `k = 4` 的子数组：`[5, 3, 2, 1]`。  
 在该子数组中，逆序对为：`(0, 1)`, `(0, 2)`, `(0, 3)`, `(1, 2)`, `(1, 3)`, 和 `(2, 3)`。  
 逆序对总数为 6，因此最小逆序对数量是 6。

**示例 3：**

**输入：**nums = \[2,1\], k = 1

**输出：**0

**解释：**

所有长度为 `k = 1` 的子数组只包含一个元素，因此不可能存在逆序对。  
 因此最小逆序对数量为 0。

**提示：**

- `1 <= n == nums.length <= 105`
- `1 <= nums[i] <= 109`
- `1 <= k <= n`

## English Statement

You are given an integer array `nums` of length `n` and an integer `k`.

An **inversion** is a pair of indices `(i, j)` from `nums` such that `i < j` and `nums[i] > nums[j]`.

The **inversion count** of a **subarray** is the number of inversions within it.

Return the **minimum** inversion count among all **subarrays** of `nums` with length `k`.

**Example 1:**

**Input:** nums = \[3,1,2,5,4\], k = 3

**Output:** 0

**Explanation:**

We consider all subarrays of length `k = 3` (indices below are relative to each subarray):

- `[3, 1, 2]` has 2 inversions: `(0, 1)` and `(0, 2)`.
- `[1, 2, 5]` has 0 inversions.
- `[2, 5, 4]` has 1 inversion: `(1, 2)`.

The minimum inversion count among all subarrays of length `3` is 0, achieved by subarray `[1, 2, 5]`.

**Example 2:**

**Input:** nums = \[5,3,2,1\], k = 4

**Output:** 6

**Explanation:**

There is only one subarray of length `k = 4`: `[5, 3, 2, 1]`.  
 Within this subarray, the inversions are: `(0, 1)`, `(0, 2)`, `(0, 3)`, `(1, 2)`, `(1, 3)`, and `(2, 3)`.  
 Total inversions is 6, so the minimum inversion count is 6.

**Example 3:**

**Input:** nums = \[2,1\], k = 1

**Output:** 0

**Explanation:**

All subarrays of length `k = 1` contain only one element, so no inversions are possible.  
 The minimum inversion count is therefore 0.

**Constraints:**

- `1 <= n == nums.length <= 105`
- `1 <= nums[i] <= 109`
- `1 <= k <= n`

## Hints

- Compress all numbers to integers in the range `1` to `n`.
- Use a Fenwick tree (BIT) to maintain counts of the numbers.
- When adding an element at the back, query how many elements are larger than it; when deleting an element from the front, query how many elements are smaller and update the tree accordingly.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minInversionCount(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long minInversionCount(vector<int>& nums, int k) {
        
    }
};
```
