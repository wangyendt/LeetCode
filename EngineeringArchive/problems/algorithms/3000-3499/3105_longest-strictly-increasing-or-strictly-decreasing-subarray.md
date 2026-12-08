---
id: "3105"
slug: "longest-strictly-increasing-or-strictly-decreasing-subarray"
difficulty: "Easy"
category: "Algorithms"
tags: ["array"]
ac_rate: 65.53198768388641
likes: 29
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/longest-strictly-increasing-or-strictly-decreasing-subarray/"
leetcode_com_url: "https://leetcode.com/problems/longest-strictly-increasing-or-strictly-decreasing-subarray/"
---

# 3105. 最长的严格递增或递减子数组 / Longest Strictly Increasing or Strictly Decreasing Subarray

## 中文题目

给你一个整数数组 `nums` 。

返回数组 `nums` 中 **严格递增** 或 **严格递减** 的最长非空子数组的长度。

**示例 1：**

**输入：**nums = \[1,4,3,3,2\]

**输出：**2

**解释：**

`nums` 中严格递增的子数组有`[1]`、`[2]`、`[3]`、`[3]`、`[4]` 以及 `[1,4]` 。

`nums` 中严格递减的子数组有`[1]`、`[2]`、`[3]`、`[3]`、`[4]`、`[3,2]` 以及 `[4,3]` 。

因此，返回 `2` 。

**示例 2：**

**输入：**nums = \[3,3,3,3\]

**输出：**1

**解释：**

`nums` 中严格递增的子数组有 `[3]`、`[3]`、`[3]` 以及 `[3]` 。

`nums` 中严格递减的子数组有 `[3]`、`[3]`、`[3]` 以及 `[3]` 。

因此，返回 `1` 。

**示例 3：**

**输入：**nums = \[3,2,1\]

**输出：**3

**解释：**

`nums` 中严格递增的子数组有 `[3]`、`[2]` 以及 `[1]` 。

`nums` 中严格递减的子数组有 `[3]`、`[2]`、`[1]`、`[3,2]`、`[2,1]` 以及 `[3,2,1]` 。

因此，返回 `3` 。

**提示：**

- `1 <= nums.length <= 50`
- `1 <= nums[i] <= 50`

## English Statement

You are given an array of integers `nums`. Return *the length of the **longest** subarray of* `nums` *which is either **strictly increasing** or **strictly decreasing***.

**Example 1:**

**Input:** nums = \[1,4,3,3,2\]

**Output:** 2

**Explanation:**

The strictly increasing subarrays of `nums` are `[1]`, `[2]`, `[3]`, `[3]`, `[4]`, and `[1,4]`.

The strictly decreasing subarrays of `nums` are `[1]`, `[2]`, `[3]`, `[3]`, `[4]`, `[3,2]`, and `[4,3]`.

Hence, we return `2`.

**Example 2:**

**Input:** nums = \[3,3,3,3\]

**Output:** 1

**Explanation:**

The strictly increasing subarrays of `nums` are `[3]`, `[3]`, `[3]`, and `[3]`.

The strictly decreasing subarrays of `nums` are `[3]`, `[3]`, `[3]`, and `[3]`.

Hence, we return `1`.

**Example 3:**

**Input:** nums = \[3,2,1\]

**Output:** 3

**Explanation:**

The strictly increasing subarrays of `nums` are `[3]`, `[2]`, and `[1]`.

The strictly decreasing subarrays of `nums` are `[3]`, `[2]`, `[1]`, `[3,2]`, `[2,1]`, and `[3,2,1]`.

Hence, we return `3`.

**Constraints:**

- `1 <= nums.length <= 50`
- `1 <= nums[i] <= 50`

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def longestMonotonicSubarray(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int longestMonotonicSubarray(vector<int>& nums) {
        
    }
};
```
