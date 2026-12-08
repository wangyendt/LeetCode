---
id: "1438"
slug: "longest-continuous-subarray-with-absolute-diff-less-than-or-equal-to-limit"
difficulty: "Medium"
category: "Algorithms"
tags: ["queue","array","ordered-set","sliding-window","monotonic-queue","heap-priority-queue"]
ac_rate: 54.46630143030481
likes: 474
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/longest-continuous-subarray-with-absolute-diff-less-than-or-equal-to-limit/"
leetcode_com_url: "https://leetcode.com/problems/longest-continuous-subarray-with-absolute-diff-less-than-or-equal-to-limit/"
---

# 1438. 绝对差不超过限制的最长连续子数组 / Longest Continuous Subarray With Absolute Diff Less Than or Equal to Limit

## 中文题目

给你一个整数数组 `nums` 和一个整数 `limit`。

请你返回 **最长非空子数组** 的长度，要求该 **子数组** 中 **任意两个元素** 之间的差的 **绝对值** 都 **小于或等于** `limit`。

**示例 1：**

**输入：** nums = \[8,2,4,7\], limit = 4

**输出：** 2

**解释：**

检查所有子数组，计算每个子数组中任意两个元素之间的最大绝对差：  
 `[8]` 的最大绝对差为 `|8-8| = 0 <= 4`。  
 `[8,2]` 的最大绝对差为 `|8-2| = 6 > 4`。  
 `[8,2,4]` 的最大绝对差为 `|8-2| = 6 > 4`。  
 `[8,2,4,7]` 的最大绝对差为 `|8-2| = 6 > 4`。  
 `[2]` 的最大绝对差为 `|2-2| = 0 <= 4`。  
 `[2,4]` 的最大绝对差为 `|4-2| = 2 <= 4`。  
 `[2,4,7]` 的最大绝对差为 `|7-2| = 5 > 4`。注意，元素对 `(2, 7)` 并不相邻，但仍然需要进行比较。  
 `[4]` 的最大绝对差为 `|4-4| = 0 <= 4`。  
 `[4,7]` 的最大绝对差为 `|7-4| = 3 <= 4`。  
 `[7]` 的最大绝对差为 `|7-7| = 0 <= 4`。  
 因此，最长子数组的长度为 2。

**示例 2：**

**输入：** nums = \[10,1,2,4,7,2\], limit = 5

**输出：** 4

**解释：**

子数组 `[2,4,7,2]` 满足条件，因为其中任意两个元素之间的绝对差都不超过 `5`，最大绝对差为 `|7-2| = 5`。

该子数组无法向左扩展，因为 `[1,2,4,7,2]` 包含元素对 `(1, 7)`，其绝对差为 `|7-1| = 6 > 5`。因此，最长子数组的长度为 4。

**示例 3：**

**输入：** nums = \[4,2,2,2,4,4,2,2\], limit = 0

**输出：** 3

**解释：**

由于 `limit = 0`，子数组中任意两个元素都必须相等，因此只有由相同元素连续组成的子数组才满足条件。

满足条件的最长子数组为 `[2,2,2]`，长度为 3。

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`
- `0 <= limit <= 109`

## English Statement

You are given an array of integers `nums` and an integer `limit`.

Return the size of the **longest non-empty subarray** such that the **absolute** difference between **every pair of elements** in this **subarray** is **less than or equal** to `limit`*.*

**Example 1:**

**Input:** nums = \[8,2,4,7\], limit = 4

**Output:** 2

**Explanation:**

Checking every subarray, where the absolute difference is taken over all pairs of its elements:  
 `[8]` with maximum absolute diff `|8-8| = 0 <= 4`.  
 `[8,2]` with maximum absolute diff `|8-2| = 6 > 4`.  
 `[8,2,4]` with maximum absolute diff `|8-2| = 6 > 4`.  
 `[8,2,4,7]` with maximum absolute diff `|8-2| = 6 > 4`.  
 `[2]` with maximum absolute diff `|2-2| = 0 <= 4`.  
 `[2,4]` with maximum absolute diff `|4-2| = 2 <= 4`.  
 `[2,4,7]` with maximum absolute diff `|7-2| = 5 > 4`. Note that the pair `(2, 7)` is not adjacent, but it is still compared.  
 `[4]` with maximum absolute diff `|4-4| = 0 <= 4`.  
 `[4,7]` with maximum absolute diff `|7-4| = 3 <= 4`.  
 `[7]` with maximum absolute diff `|7-7| = 0 <= 4`.  
 Therefore, the size of the longest subarray is 2.

**Example 2:**

**Input:** nums = \[10,1,2,4,7,2\], limit = 5

**Output:** 4

**Explanation:**

The subarray `[2,4,7,2]` is valid because every pair of its elements differs by at most `5`, the largest being `|7-2| = 5`.

It cannot be extended to the left, since `[1,2,4,7,2]` contains the pair `(1, 7)` with `|7-1| = 6 > 5`. Therefore, the size of the longest subarray is 4.

**Example 3:**

**Input:** nums = \[4,2,2,2,4,4,2,2\], limit = 0

**Output:** 3

**Explanation:**

Since `limit = 0`, every pair of elements in the subarray must be equal, so only runs of identical values qualify.

The longest such run is `[2,2,2]`, of size 3.

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`
- `0 <= limit <= 109`

## Hints

- Use a sliding window approach keeping the maximum and minimum value using a data structure like a multiset from STL in C++.
- More specifically, use the two pointer technique, moving the right pointer as far as possible to the right until the subarray is not valid (maxValue - minValue > limit), then moving the left pointer until the subarray is valid again (maxValue - minValue <= limit). Keep repeating this process.

## Similar Questions

- [Design a Rate Limiting System](https://leetcode.cn/problems/design-a-rate-limiting-system/) (Medium)
- [划分数组使最大差为 K](https://leetcode.cn/problems/partition-array-such-that-maximum-difference-is-k/) (Medium)
- [统计定界子数组的数目](https://leetcode.cn/problems/count-subarrays-with-fixed-bounds/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def longestSubarray(self, nums: list[int], limit: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int longestSubarray(vector<int>& nums, int limit) {
        
    }
};
```
