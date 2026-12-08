---
id: "3388"
slug: "count-beautiful-splits-in-an-array"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming"]
ac_rate: 30.065743132190654
likes: 13
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-beautiful-splits-in-an-array/"
leetcode_com_url: "https://leetcode.com/problems/count-beautiful-splits-in-an-array/"
---

# 3388. 统计数组中的美丽分割 / Count Beautiful Splits in an Array

## 中文题目

给你一个整数数组 `nums` 。

如果数组 `nums` 的一个分割满足以下条件，我们称它是一个 **美丽** 分割：

1. 数组 `nums` 分为三段 非空子数组：`nums1` ，`nums2` 和 `nums3` ，三个数组 `nums1` ，`nums2` 和 `nums3` 按顺序连接可以得到 `nums` 。
2. 子数组 `nums1` 是子数组 `nums2` 的 前缀 **或者** `nums2` 是 `nums3` 的 前缀。

请你返回满足以上条件的分割 **数目** 。

**子数组** 指的是一个数组里一段连续 **非空** 的元素。

**前缀** 指的是一个数组从头开始到中间某个元素结束的子数组。

**示例 1：**

**输入：**nums = \[1,1,2,1\]

**输出：**2

**解释：**

美丽分割如下：

1. `nums1 = [1]` ，`nums2 = [1,2]` ，`nums3 = [1]` 。
2. `nums1 = [1]` ，`nums2 = [1]` ，`nums3 = [2,1]` 。

**示例 2：**

**输入：**nums = \[1,2,3,4\]

**输出：**0

**解释：**

没有美丽分割。

**提示：**

- `1 <= nums.length <= 5000`
- `0 <= nums[i] <= 50`

## English Statement

You are given an array `nums`.

A split of an array `nums` is **beautiful** if:

1. The array `nums` is split into three subarrays: `nums1`, `nums2`, and `nums3`, such that `nums` can be formed by concatenating `nums1`, `nums2`, and `nums3` in that order.
2. The subarray `nums1` is a prefix of `nums2` **OR** `nums2` is a prefix of `nums3`.

Return the **number of ways** you can make this split.

**Example 1:**

**Input:** nums = \[1,1,2,1\]

**Output:** 2

**Explanation:**

The beautiful splits are:

1. A split with `nums1 = [1]`, `nums2 = [1,2]`, `nums3 = [1]`.
2. A split with `nums1 = [1]`, `nums2 = [1]`, `nums3 = [2,1]`.

**Example 2:**

**Input:** nums = \[1,2,3,4\]

**Output:** 0

**Explanation:**

There are 0 beautiful splits.

**Constraints:**

- `1 <= nums.length <= 5000`
- `0 <= nums[i] <= 50`

## Hints

- Use 2D dynamic programming to find the maximum matching prefix.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def beautifulSplits(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int beautifulSplits(vector<int>& nums) {
        
    }
};
```
