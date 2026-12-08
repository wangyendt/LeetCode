---
id: "2035"
slug: "partition-array-into-two-arrays-to-minimize-sum-difference"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","array","two-pointers","binary-search","dynamic-programming","bitmask","ordered-set","sorting","meet-in-the-middle"]
ac_rate: 39.945871242658065
likes: 92
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/partition-array-into-two-arrays-to-minimize-sum-difference/"
leetcode_com_url: "https://leetcode.com/problems/partition-array-into-two-arrays-to-minimize-sum-difference/"
---

# 2035. 将数组分成两个数组并最小化数组和的差 / Partition Array Into Two Arrays to Minimize Sum Difference

## 中文题目

给你一个长度为 `2 * n` 的整数数组。你需要将 `nums` 分成 **两个** 长度为 `n` 的数组，分别求出两个数组的和，并 **最小化** 两个数组和之 **差的绝对值** 。`nums` 中每个元素都需要放入两个数组之一。

请你返回 **最小** 的数组和之差。

**示例 1：**

![example-1](https://assets.leetcode.com/uploads/2021/10/02/ex1.png)

```
输入：nums = [3,9,7,3]
输出：2
解释：最优分组方案是分成 [3,9] 和 [7,3] 。
数组和之差的绝对值为 abs((3 + 9) - (7 + 3)) = 2 。
```

**示例 2：**

```
输入：nums = [-36,36]
输出：72
解释：最优分组方案是分成 [-36] 和 [36] 。
数组和之差的绝对值为 abs((-36) - (36)) = 72 。
```

**示例 3：**

![example-3](https://assets.leetcode.com/uploads/2021/10/02/ex3.png)

```
输入：nums = [2,-1,0,4,-2,-9]
输出：0
解释：最优分组方案是分成 [2,4,-9] 和 [-1,0,-2] 。
数组和之差的绝对值为 abs((2 + 4 + -9) - (-1 + 0 + -2)) = 0 。
```

**提示：**

- `1 <= n <= 15`
- `nums.length == 2 * n`
- `-107 <= nums[i] <= 107`

## English Statement

You are given an integer array `nums` of `2 * n` integers. You need to partition `nums` into **two** arrays of length `n` to **minimize the absolute difference** of the **sums** of the arrays. To partition `nums`, put each element of `nums` into **one** of the two arrays.

Return *the **minimum** possible absolute difference*.

**Example 1:**

![example-1](https://assets.leetcode.com/uploads/2021/10/02/ex1.png)

```
Input: nums = [3,9,7,3]
Output: 2
Explanation: One optimal partition is: [3,9] and [7,3].
The absolute difference between the sums of the arrays is abs((3 + 9) - (7 + 3)) = 2.
```

**Example 2:**

```
Input: nums = [-36,36]
Output: 72
Explanation: One optimal partition is: [-36] and [36].
The absolute difference between the sums of the arrays is abs((-36) - (36)) = 72.
```

**Example 3:**

![example-3](https://assets.leetcode.com/uploads/2021/10/02/ex3.png)

```
Input: nums = [2,-1,0,4,-2,-9]
Output: 0
Explanation: One optimal partition is: [2,4,-9] and [-1,0,-2].
The absolute difference between the sums of the arrays is abs((2 + 4 + -9) - (-1 + 0 + -2)) = 0.
```

**Constraints:**

- `1 <= n <= 15`
- `nums.length == 2 * n`
- `-107 <= nums[i] <= 107`

## Hints

- The target sum for the two partitions is sum(nums) / 2.
- Could you reduce the time complexity if you arbitrarily divide nums into two halves (two arrays)? Meet-in-the-Middle?
- For both halves, pre-calculate a 2D array where the kth index will store all possible sum values if only k elements from this half are added.
- For each sum of k elements in the first half, find the best sum of n-k elements in the second half such that the two sums add up to a value closest to the target sum from hint 1. These two subsets will form one array of the partition.

## Similar Questions

- [分割等和子集](https://leetcode.cn/problems/partition-equal-subset-sum/) (Medium)
- [数组的均值分割](https://leetcode.cn/problems/split-array-with-same-average/) (Hard)
- [最高的广告牌](https://leetcode.cn/problems/tallest-billboard/) (Hard)
- [最后一块石头的重量 II](https://leetcode.cn/problems/last-stone-weight-ii/) (Medium)
- [公平分发饼干](https://leetcode.cn/problems/fair-distribution-of-cookies/) (Medium)
- [最接近目标值的子序列和](https://leetcode.cn/problems/closest-subsequence-sum/) (Hard)
- [分割数组的方案数](https://leetcode.cn/problems/number-of-ways-to-split-array/) (Medium)
- [最小差值平方和](https://leetcode.cn/problems/minimum-sum-of-squared-difference/) (Medium)
- [最小和分割](https://leetcode.cn/problems/split-with-minimum-sum/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def minimumDifference(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumDifference(vector<int>& nums) {
        
    }
};
```
