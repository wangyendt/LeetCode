---
id: "4089"
slug: "count-subarrays-with-loose-bounds"
difficulty: "Medium"
category: "Algorithms"
tags: []
ac_rate: 66.12164813603663
likes: 0
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-subarrays-with-loose-bounds/"
leetcode_com_url: "https://leetcode.com/problems/count-subarrays-with-loose-bounds/"
---

# 4089. 统计宽界子数组的数目 / Count Subarrays With Loose Bounds

## 中文题目

给你一个整数数组 `nums` 和两个整数 `minK` 与 `maxK`。

一个**宽界子数组** 是指满足以下条件的 **子数组** ：子数组中的每个元素都 **大于或等于** `minK` 且 **小于或等于** `maxK`。

返回 `nums` 中宽界子数组的 **数量** 。

**子数组** 是数组中连续的 **非空** 元素序列。

**示例 1：**

**输入：** nums = \[1,4,7,3\], minK = 1, maxK = 5

**输出：** 4

**解释：**

宽界子数组为 `[1]`、`[4]`、`[3]` 和 `[1, 4]`。这些子数组中的最小值至少为 `minK = 1`，最大值至多为 `maxK = 5`。

**示例 2：**

**输入：** nums = \[1,1\], minK = 1, maxK = 1

**输出：** 3

**解释：**

宽界子数组为 `[1]`、`[1]` 和 `[1, 1]`。这些子数组中的最小值至少为 `minK = 1`，最大值至多为 `maxK = 1`。

**提示：**

- `2 <= nums.length <= 105`
- `1 <= nums[i], minK, maxK <= 106`

## English Statement

You are given an integer array `nums` and two integers `minK` and `maxK`.

A **loose-bound subarray** is a **subarray** in which every element is **greater than or equal to** `minK` and **less than or equal to** `maxK`.

Return the **number** of loose-bound subarrays in `nums`.

**Example 1:**

**Input:** nums = \[1,4,7,3\], minK = 1, maxK = 5

**Output:** 4

**Explanation:**

The loose-bound subarrays are `[1]`, `[4]`, `[3]`, and `[1, 4]`. The minimum value in these subarrays is at least `minK = 1` and the maximum value is at most `maxK = 5`.

**Example 2:**

**Input:** nums = \[1,1\], minK = 1, maxK = 1

**Output:** 3

**Explanation:**

The loose-bound subarrays are `[1]`, `[1]`, and `[1, 1]`. The minimum value in these subarrays is at least `minK = 1` and the maximum value is at most `maxK = 1`.

**Constraints:**

- `2 <= nums.length <= 105`
- `1 <= nums[i], minK, maxK <= 106`

## Hints

- **1a (Counting by Right Endpoint)**: Maintain the length of the current suffix whose elements all lie within the bounds. Increment it when the current element is valid; otherwise, reset it to zero. Add this length to the answer at every index.
- **2a (Maximal Runs)**: Split the array into maximal contiguous runs of elements within the bounds. A run of length `L` contributes `L * (L + 1) / 2` valid subarrays. Use a 64-bit total.

## Similar Questions

- [统计定界子数组的数目](https://leetcode.cn/problems/count-subarrays-with-fixed-bounds/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def countSubarrays(self, nums: list[int], minK: int, maxK: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long countSubarrays(vector<int>& nums, int minK, int maxK) {
        
    }
};
```
