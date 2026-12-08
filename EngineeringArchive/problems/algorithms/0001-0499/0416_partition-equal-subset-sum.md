---
id: "416"
slug: "partition-equal-subset-sum"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming","knapsack-problem","0-1-knapsack"]
ac_rate: 54.418584541672786
likes: 2626
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/partition-equal-subset-sum/"
leetcode_com_url: "https://leetcode.com/problems/partition-equal-subset-sum/"
---

# 416. 分割等和子集 / Partition Equal Subset Sum

## 中文题目

给你一个 **只包含正整数** 的 **非空** 数组 `nums` 。请你判断是否可以将这个数组分割成两个子集，使得两个子集的元素和相等。

**示例 1：**

```
输入：nums = [1,5,11,5]
输出：true
解释：数组可以分割成 [1, 5, 5] 和 [11] 。
```

**示例 2：**

```
输入：nums = [1,2,3,5]
输出：false
解释：数组不能分割成两个元素和相等的子集。
```

**提示：**

- `1 <= nums.length <= 200`
- `1 <= nums[i] <= 100`

## English Statement

Given an integer array `nums`, return `true` *if you can partition the array into two subsets such that the sum of the elements in both subsets is equal or* `false` *otherwise*.

**Example 1:**

```
Input: nums = [1,5,11,5]
Output: true
Explanation: The array can be partitioned as [1, 5, 5] and [11].
```

**Example 2:**

```
Input: nums = [1,2,3,5]
Output: false
Explanation: The array cannot be partitioned into equal sum subsets.
```

**Constraints:**

- `1 <= nums.length <= 200`
- `1 <= nums[i] <= 100`

## Hints

_No hints available._

## Similar Questions

- [划分为k个相等的子集](https://leetcode.cn/problems/partition-to-k-equal-sum-subsets/) (Medium)
- [最小化目标值与所选元素的差](https://leetcode.cn/problems/minimize-the-difference-between-target-and-chosen-elements/) (Medium)
- [分割数组的最多方案数](https://leetcode.cn/problems/maximum-number-of-ways-to-partition-an-array/) (Hard)
- [将数组分成两个数组并最小化数组和的差](https://leetcode.cn/problems/partition-array-into-two-arrays-to-minimize-sum-difference/) (Hard)
- [和相等的子数组](https://leetcode.cn/problems/find-subarrays-with-equal-sum/) (Easy)
- [好分区的数目](https://leetcode.cn/problems/number-of-great-partitions/) (Hard)
- [最小和分割](https://leetcode.cn/problems/split-with-minimum-sum/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool canPartition(vector<int>& nums) {
        
    }
};
```
