---
id: "581"
slug: "shortest-unsorted-continuous-subarray"
difficulty: "Medium"
category: "Algorithms"
tags: ["stack","greedy","array","two-pointers","sorting","monotonic-stack"]
ac_rate: 43.43017313961842
likes: 1262
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/shortest-unsorted-continuous-subarray/"
leetcode_com_url: "https://leetcode.com/problems/shortest-unsorted-continuous-subarray/"
---

# 581. 最短无序连续子数组 / Shortest Unsorted Continuous Subarray

## 中文题目

给你一个整数数组 `nums` ，你需要找出一个 **连续子数组** ，如果对这个子数组进行升序排序，那么整个数组都会变为升序排序。

请你找出符合题意的 **最短** 子数组，并输出它的长度。

**示例 1：**

```
输入：nums = [2,6,4,8,10,9,15]
输出：5
解释：你只需要对 [6, 4, 8, 10, 9] 进行升序排序，那么整个表都会变为升序排序。
```

**示例 2：**

```
输入：nums = [1,2,3,4]
输出：0
```

**示例 3：**

```
输入：nums = [1]
输出：0
```

**提示：**

- `1 <= nums.length <= 104`
- `-105 <= nums[i] <= 105`

**进阶：**你可以设计一个时间复杂度为 `O(n)` 的解决方案吗？

## English Statement

Given an integer array `nums`, you need to find one **continuous subarray** such that if you only sort this subarray in non-decreasing order, then the whole array will be sorted in non-decreasing order.

Return *the shortest such subarray and output its length*.

**Example 1:**

```
Input: nums = [2,6,4,8,10,9,15]
Output: 5
Explanation: You need to sort [6, 4, 8, 10, 9] in ascending order to make the whole array sorted in ascending order.
```

**Example 2:**

```
Input: nums = [1,2,3,4]
Output: 0
```

**Example 3:**

```
Input: nums = [1]
Output: 0
```

**Constraints:**

- `1 <= nums.length <= 104`
- `-105 <= nums[i] <= 105`

**Follow up:** Can you solve it in `O(n)` time complexity?

## Hints

_No hints available._

## Similar Questions

- [排序每个滑动窗口中最小的子数组](https://leetcode.cn/problems/smallest-subarray-to-sort-in-every-sliding-window/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def findUnsortedSubarray(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int findUnsortedSubarray(vector<int>& nums) {
        
    }
};
```
