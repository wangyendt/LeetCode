---
id: "1546"
slug: "maximum-number-of-non-overlapping-subarrays-with-sum-equals-target"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","hash-table","prefix-sum"]
ac_rate: 51.44136147879443
likes: 119
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-number-of-non-overlapping-subarrays-with-sum-equals-target/"
leetcode_com_url: "https://leetcode.com/problems/maximum-number-of-non-overlapping-subarrays-with-sum-equals-target/"
---

# 1546. 和为目标值且不重叠的非空子数组的最大数目 / Maximum Number of Non-Overlapping Subarrays With Sum Equals Target

## 中文题目

给你一个数组 `nums` 和一个整数 `target` 。

请你返回 **非空不重叠** 子数组的最大数目，且每个子数组中数字和都为 `target` 。

**示例 1：**

```
输入：nums = [1,1,1,1,1], target = 2
输出：2
解释：总共有 2 个不重叠子数组（加粗数字表示） [1,1,1,1,1] ，它们的和为目标值 2 。
```

**示例 2：**

```
输入：nums = [-1,3,5,1,4,2,-9], target = 6
输出：2
解释：总共有 3 个子数组和为 6 。
([5,1], [4,2], [3,5,1,4,2,-9]) 但只有前 2 个是不重叠的。
```

**示例 3：**

```
输入：nums = [-2,6,6,3,5,4,1,2,8], target = 10
输出：3
```

**示例 4：**

```
输入：nums = [0,0,0], target = 0
输出：3
```

**提示：**

- `1 <= nums.length <= 10^5`
- `-10^4 <= nums[i] <= 10^4`
- `0 <= target <= 10^6`

## English Statement

Given an array `nums` and an integer `target`, return *the maximum number of **non-empty** **non-overlapping** subarrays such that the sum of values in each subarray is equal to* `target`.

**Example 1:**

```
Input: nums = [1,1,1,1,1], target = 2
Output: 2
Explanation: There are 2 non-overlapping subarrays [1,1,1,1,1] with sum equals to target(2).
```

**Example 2:**

```
Input: nums = [-1,3,5,1,4,2,-9], target = 6
Output: 2
Explanation: There are 3 subarrays with sum equal to 6.
([5,1], [4,2], [3,5,1,4,2,-9]) but only the first 2 are non-overlapping.
```

**Constraints:**

- `1 <= nums.length <= 105`
- `-104 <= nums[i] <= 104`
- `0 <= target <= 106`

## Hints

- Keep track of prefix sums to quickly look up what subarray that sums "target" can be formed at each step of scanning the input array.
- It can be proved that greedily forming valid subarrays as soon as one is found is optimal.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxNonOverlapping(self, nums: list[int], target: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxNonOverlapping(vector<int>& nums, int target) {
        
    }
};
```
