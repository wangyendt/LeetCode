---
id: "996"
slug: "number-of-squareful-arrays"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","array","hash-table","math","dynamic-programming","backtracking","bitmask"]
ac_rate: 55.15322833939068
likes: 140
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/number-of-squareful-arrays/"
leetcode_com_url: "https://leetcode.com/problems/number-of-squareful-arrays/"
---

# 996. 平方数组的数目 / Number of Squareful Arrays

## 中文题目

如果一个数组的任意两个相邻元素之和都是 **完全平方数** ，则该数组称为 **平方数组** 。

给定一个整数数组 `nums`，返回所有属于 **平方数组** 的 `nums` 的排列数量。

如果存在某个索引 `i` 使得 `perm1[i] != perm2[i]`，则认为两个排列 `perm1` 和 `perm2` 不同。

**示例 1：**

```
输入：nums = [1,17,8]
输出：2
解释：[1,8,17] 和 [17,8,1] 是有效的排列。
```

**示例 2：**

```
输入：nums = [2,2,2]
输出：1
```

**提示：**

- `1 <= nums.length <= 12`
- `0 <= nums[i] <= 109`

## English Statement

An array is **squareful** if the sum of every pair of adjacent elements is a **perfect square**.

Given an integer array nums, return *the number of permutations of* `nums` *that are **squareful***.

Two permutations `perm1` and `perm2` are different if there is some index `i` such that `perm1[i] != perm2[i]`.

**Example 1:**

```
Input: nums = [1,17,8]
Output: 2
Explanation: [1,8,17] and [17,8,1] are the valid permutations.
```

**Example 2:**

```
Input: nums = [2,2,2]
Output: 1
```

**Constraints:**

- `1 <= nums.length <= 12`
- `0 <= nums[i] <= 109`

## Hints

_No hints available._

## Similar Questions

- [全排列 II](https://leetcode.cn/problems/permutations-ii/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def numSquarefulPerms(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numSquarefulPerms(vector<int>& nums) {
        
    }
};
```
