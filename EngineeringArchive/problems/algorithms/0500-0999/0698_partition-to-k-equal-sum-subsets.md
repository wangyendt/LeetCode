---
id: "698"
slug: "partition-to-k-equal-sum-subsets"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","memoization","array","dynamic-programming","backtracking","bitmask"]
ac_rate: 42.644808108382826
likes: 1171
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/partition-to-k-equal-sum-subsets/"
leetcode_com_url: "https://leetcode.com/problems/partition-to-k-equal-sum-subsets/"
---

# 698. 划分为k个相等的子集 / Partition to K Equal Sum Subsets

## 中文题目

给定一个整数数组 `nums` 和一个正整数 `k`，找出是否有可能把这个数组分成 `k` 个非空子集，其总和都相等。

**示例 1：**

```
输入： nums = [4, 3, 2, 3, 5, 2, 1], k = 4
输出： True
说明： 有可能将其分成 4 个子集（5），（1,4），（2,3），（2,3）等于总和。
```

**示例 2:**

```
输入: nums = [1,2,3,4], k = 3
输出: false
```

**提示：**

- `1 <= k <= len(nums) <= 16`
- `0 < nums[i] < 10000`
- 每个元素的频率在 `[1,4]` 范围内

## English Statement

Given an integer array `nums` and an integer `k`, return `true` if it is possible to divide this array into `k` non-empty subsets whose sums are all equal.

**Example 1:**

```
Input: nums = [4,3,2,3,5,2,1], k = 4
Output: true
Explanation: It is possible to divide it into 4 subsets (5), (1, 4), (2,3), (2,3) with equal sums.
```

**Example 2:**

```
Input: nums = [1,2,3,4], k = 3
Output: false
```

**Constraints:**

- `1 <= k <= nums.length <= 16`
- `1 <= nums[i] <= 104`
- The frequency of each element is in the range `[1, 4]`.

## Hints

- We can figure out what target each subset must sum to. Then, let's recursively search, where at each call to our function, we choose which of k subsets the next value will join.

## Similar Questions

- [分割等和子集](https://leetcode.cn/problems/partition-equal-subset-sum/) (Medium)
- [公平分发饼干](https://leetcode.cn/problems/fair-distribution-of-cookies/) (Medium)
- [分割数组的最多方案数](https://leetcode.cn/problems/maximum-number-of-ways-to-partition-an-array/) (Hard)
- [被列覆盖的最多行数](https://leetcode.cn/problems/maximum-rows-covered-by-columns/) (Medium)
- [没有公共位的整数最大乘积](https://leetcode.cn/problems/maximum-product-of-two-integers-with-no-common-bits/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def canPartitionKSubsets(self, nums: list[int], k: int) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool canPartitionKSubsets(vector<int>& nums, int k) {
        
    }
};
```
