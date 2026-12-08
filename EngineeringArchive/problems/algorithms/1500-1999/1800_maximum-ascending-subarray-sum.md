---
id: "1800"
slug: "maximum-ascending-subarray-sum"
difficulty: "Easy"
category: "Algorithms"
tags: ["array"]
ac_rate: 68.50512478618664
likes: 112
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-ascending-subarray-sum/"
leetcode_com_url: "https://leetcode.com/problems/maximum-ascending-subarray-sum/"
---

# 1800. 最大升序子数组和 / Maximum Ascending Subarray Sum

## 中文题目

给你一个正整数组成的数组 `nums` ，返回 `nums` 中一个 严格递增子数组 的最大可能元素和。

子数组是数组中的一个连续数字序列。

**示例 1：**

```
输入：nums = [10,20,30,5,10,50]
输出：65
解释：[5,10,50] 是元素和最大的升序子数组，最大元素和为 65 。
```

**示例 2：**

```
输入：nums = [10,20,30,40,50]
输出：150
解释：[10,20,30,40,50] 是元素和最大的升序子数组，最大元素和为 150 。 
```

**示例 3：**

```
输入：nums = [12,17,15,13,10,11,12]
输出：33
解释：[10,11,12] 是元素和最大的升序子数组，最大元素和为 33 。 
```

**提示：**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`

## English Statement

Given an array of positive integers `nums`, return the **maximum** possible sum of an strictly increasing subarray in `nums`.

A subarray is defined as a contiguous sequence of numbers in an array.

**Example 1:**

```
Input: nums = [10,20,30,5,10,50]
Output: 65
Explanation: [5,10,50] is the ascending subarray with the maximum sum of 65.
```

**Example 2:**

```
Input: nums = [10,20,30,40,50]
Output: 150
Explanation: [10,20,30,40,50] is the ascending subarray with the maximum sum of 150.
```

**Example 3:**

```
Input: nums = [12,17,15,13,10,11,12]
Output: 33
Explanation: [10,11,12] is the ascending subarray with the maximum sum of 33.
```

**Constraints:**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`

## Hints

- It is fast enough to check all possible subarrays
- The end of each ascending subarray will be the start of the next

## Similar Questions

- [适合野炊的日子](https://leetcode.cn/problems/find-good-days-to-rob-the-bank/) (Medium)
- [你能拿走的最大图书数量](https://leetcode.cn/problems/maximum-number-of-books-you-can-take/) (Hard)
- [严格递增的子数组个数](https://leetcode.cn/problems/count-strictly-increasing-subarrays/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maxAscendingSum(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxAscendingSum(vector<int>& nums) {
        
    }
};
```
