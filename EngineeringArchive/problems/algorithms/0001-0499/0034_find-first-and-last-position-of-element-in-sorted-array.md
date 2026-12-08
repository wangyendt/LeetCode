---
id: "34"
slug: "find-first-and-last-position-of-element-in-sorted-array"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","binary-search"]
ac_rate: 47.17871198476493
likes: 3350
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/find-first-and-last-position-of-element-in-sorted-array/"
leetcode_com_url: "https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/"
---

# 34. 在排序数组中查找元素的第一个和最后一个位置 / Find First and Last Position of Element in Sorted Array

## 中文题目

给你一个按照非递减顺序排列的整数数组 `nums`，和一个目标值 `target`。请你找出给定目标值在数组中的开始位置和结束位置。

如果数组中不存在目标值 `target`，返回 `[-1, -1]`。

你必须设计并实现时间复杂度为 `O(log n)` 的算法解决此问题。

**示例 1：**

```
输入：nums = [5,7,7,8,8,10], target = 8
输出：[3,4]
```

**示例 2：**

```
输入：nums = [5,7,7,8,8,10], target = 6
输出：[-1,-1]
```

**示例 3：**

```
输入：nums = [], target = 0
输出：[-1,-1]
```

**提示：**

- `0 <= nums.length <= 105`
- `-109 <= nums[i] <= 109`
- `nums` 是一个非递减数组
- `-109 <= target <= 109`

## English Statement

Given an array of integers `nums` sorted in non-decreasing order, find the starting and ending position of a given `target` value.

If `target` is not found in the array, return `[-1, -1]`.

You must write an algorithm with `O(log n)` runtime complexity.

**Example 1:**

```
Input: nums = [5,7,7,8,8,10], target = 8
Output: [3,4]
```

**Example 2:**

```
Input: nums = [5,7,7,8,8,10], target = 6
Output: [-1,-1]
```

**Example 3:**

```
Input: nums = [], target = 0
Output: [-1,-1]
```

**Constraints:**

- `0 <= nums.length <= 105`
- `-109 <= nums[i] <= 109`
- `nums` is a non-decreasing array.
- `-109 <= target <= 109`

## Hints

_No hints available._

## Similar Questions

- [第一个错误的版本](https://leetcode.cn/problems/first-bad-version/) (Easy)
- [蜡烛之间的盘子](https://leetcode.cn/problems/plates-between-candles/) (Medium)
- [找出数组排序后的目标下标](https://leetcode.cn/problems/find-target-indices-after-sorting-array/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> searchRange(vector<int>& nums, int target) {
        
    }
};
```
