---
id: "2588"
slug: "count-the-number-of-beautiful-subarrays"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","array","hash-table","prefix-sum"]
ac_rate: 57.85583756345178
likes: 120
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-the-number-of-beautiful-subarrays/"
leetcode_com_url: "https://leetcode.com/problems/count-the-number-of-beautiful-subarrays/"
---

# 2588. 统计美丽子数组数目 / Count the Number of Beautiful Subarrays

## 中文题目

给你一个下标从 **0** 开始的整数数组`nums` 。每次操作中，你可以：

- 选择两个满足 `0 <= i, j < nums.length` 的不同下标 `i` 和 `j` 。
- 选择一个非负整数 `k` ，满足 `nums[i]` 和 `nums[j]` 在二进制下的第 `k` 位（下标编号从 **0** 开始）是 `1` 。
- 将 `nums[i]` 和 `nums[j]` 都减去 `2k` 。

如果一个子数组内执行上述操作若干次（包括 0 次）后，该子数组可以变成一个全为 `0` 的数组，那么我们称它是一个 **美丽** 的子数组。

请你返回数组 `nums` 中 **美丽子数组** 的数目。

子数组是一个数组中一段连续 **非空** 的元素序列。

**注意：**所有元素最初都是 0 的子数组被认为是美丽的，因为不需要进行任何操作。

**示例 1：**

```
输入：nums = [4,3,1,2,4]
输出：2
解释：nums 中有 2 个美丽子数组：[4,3,1,2,4] 和 [4,3,1,2,4] 。
- 按照下述步骤，我们可以将子数组 [3,1,2] 中所有元素变成 0 ：
  - 选择 [3, 1, 2] 和 k = 1 。将 2 个数字都减去 21 ，子数组变成 [1, 1, 0] 。
  - 选择 [1, 1, 0] 和 k = 0 。将 2 个数字都减去 20 ，子数组变成 [0, 0, 0] 。
- 按照下述步骤，我们可以将子数组 [4,3,1,2,4] 中所有元素变成 0 ：
  - 选择 [4, 3, 1, 2, 4] 和 k = 2 。将 2 个数字都减去 22 ，子数组变成 [0, 3, 1, 2, 0] 。
  - 选择 [0, 3, 1, 2, 0] 和 k = 0 。将 2 个数字都减去 20 ，子数组变成 [0, 2, 0, 2, 0] 。
  - 选择 [0, 2, 0, 2, 0] 和 k = 1 。将 2 个数字都减去 21 ，子数组变成 [0, 0, 0, 0, 0] 。
```

**示例 2：**

```
输入：nums = [1,10,4]
输出：0
解释：nums 中没有任何美丽子数组。
```

**提示：**

- `1 <= nums.length <= 105`
- `0 <= nums[i] <= 106`

## English Statement

You are given a **0-indexed** integer array `nums`. In one operation, you can:

- Choose two different indices `i` and `j` such that `0 <= i, j < nums.length`.
- Choose a non-negative integer `k` such that the `kth` bit (**0-indexed**) in the binary representation of `nums[i]` and `nums[j]` is `1`.
- Subtract `2k` from `nums[i]` and `nums[j]`.

A subarray is **beautiful** if it is possible to make all of its elements equal to `0` after applying the above operation any number of times (including zero).

Return *the number of **beautiful subarrays** in the array* `nums`.

A subarray is a contiguous **non-empty** sequence of elements within an array.

**Note**: Subarrays where all elements are initially 0 are considered beautiful, as no operation is needed.

**Example 1:**

```
Input: nums = [4,3,1,2,4]
Output: 2
Explanation: There are 2 beautiful subarrays in nums: [4,3,1,2,4] and [4,3,1,2,4].
- We can make all elements in the subarray [3,1,2] equal to 0 in the following way:
  - Choose [3, 1, 2] and k = 1. Subtract 21 from both numbers. The subarray becomes [1, 1, 0].
  - Choose [1, 1, 0] and k = 0. Subtract 20 from both numbers. The subarray becomes [0, 0, 0].
- We can make all elements in the subarray [4,3,1,2,4] equal to 0 in the following way:
  - Choose [4, 3, 1, 2, 4] and k = 2. Subtract 22 from both numbers. The subarray becomes [0, 3, 1, 2, 0].
  - Choose [0, 3, 1, 2, 0] and k = 0. Subtract 20 from both numbers. The subarray becomes [0, 2, 0, 2, 0].
  - Choose [0, 2, 0, 2, 0] and k = 1. Subtract 21 from both numbers. The subarray becomes [0, 0, 0, 0, 0].
```

**Example 2:**

```
Input: nums = [1,10,4]
Output: 0
Explanation: There are no beautiful subarrays in nums.
```

**Constraints:**

- `1 <= nums.length <= 105`
- `0 <= nums[i] <= 106`

## Hints

- A subarray is beautiful if its xor is equal to zero.
- Compute the prefix xor for every index, then the xor of subarray \[left, right\] is equal to zero if prefix\_xor\[left\] ^ perfix\_xor\[right\] == 0
- Iterate from left to right and maintain a hash table to count the number of indices equal to the current prefix xor.

## Similar Questions

- [每个查询的最大异或值](https://leetcode.cn/problems/maximum-xor-for-each-query/) (Medium)
- [统计理想数组的数目](https://leetcode.cn/problems/count-the-number-of-ideal-arrays/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def beautifulSubarrays(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long beautifulSubarrays(vector<int>& nums) {
        
    }
};
```
