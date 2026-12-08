---
id: "2799"
slug: "count-complete-subarrays-in-an-array"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","sliding-window"]
ac_rate: 74.6341638801999
likes: 108
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-complete-subarrays-in-an-array/"
leetcode_com_url: "https://leetcode.com/problems/count-complete-subarrays-in-an-array/"
---

# 2799. 统计完全子数组的数目 / Count Complete Subarrays in an Array

## 中文题目

给你一个由 **正** 整数组成的数组 `nums` 。

如果数组中的某个子数组满足下述条件，则称之为 **完全子数组** ：

- 子数组中 **不同** 元素的数目等于整个数组不同元素的数目。

返回数组中 **完全子数组** 的数目。

**子数组** 是数组中的一个连续非空序列。

**示例 1：**

```
输入：nums = [1,3,1,2,2]
输出：4
解释：完全子数组有：[1,3,1,2]、[1,3,1,2,2]、[3,1,2] 和 [3,1,2,2] 。
```

**示例 2：**

```
输入：nums = [5,5,5,5]
输出：10
解释：数组仅由整数 5 组成，所以任意子数组都满足完全子数组的条件。子数组的总数为 10 。
```

**提示：**

- `1 <= nums.length <= 1000`
- `1 <= nums[i] <= 2000`

## English Statement

You are given an array `nums` consisting of **positive** integers.

We call a subarray of an array **complete** if the following condition is satisfied:

- The number of **distinct** elements in the subarray is equal to the number of distinct elements in the whole array.

Return *the number of **complete** subarrays*.

A **subarray** is a contiguous non-empty part of an array.

**Example 1:**

```
Input: nums = [1,3,1,2,2]
Output: 4
Explanation: The complete subarrays are the following: [1,3,1,2], [1,3,1,2,2], [3,1,2] and [3,1,2,2].
```

**Example 2:**

```
Input: nums = [5,5,5,5]
Output: 10
Explanation: The array consists only of the integer 5, so any subarray is complete. The number of subarrays that we can choose is 10.
```

**Constraints:**

- `1 <= nums.length <= 1000`
- `1 <= nums[i] <= 2000`

## Hints

- Let’s say k is the number of distinct elements in the array. Our goal is to find the number of subarrays with k distinct elements.
- Since the constraints are small, you can check every subarray.

## Similar Questions

- [无重复字符的最长子串](https://leetcode.cn/problems/longest-substring-without-repeating-characters/) (Medium)
- [K 个不同整数的子数组](https://leetcode.cn/problems/subarrays-with-k-different-integers/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def countCompleteSubarrays(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countCompleteSubarrays(vector<int>& nums) {
        
    }
};
```
