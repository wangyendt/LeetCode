---
id: "491"
slug: "non-decreasing-subsequences"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","array","hash-table","backtracking"]
ac_rate: 52.70745525474898
likes: 915
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/non-decreasing-subsequences/"
leetcode_com_url: "https://leetcode.com/problems/non-decreasing-subsequences/"
---

# 491. 非递减子序列 / Non-decreasing Subsequences

## 中文题目

给你一个整数数组 `nums` ，找出并返回所有该数组中不同的递增子序列，递增子序列中 **至少有两个元素** 。你可以按 **任意顺序** 返回答案。

数组中可能含有重复元素，如出现两个整数相等，也可以视作递增序列的一种特殊情况。

**示例 1：**

```
输入：nums = [4,6,7,7]
输出：[[4,6],[4,6,7],[4,6,7,7],[4,7],[4,7,7],[6,7],[6,7,7],[7,7]]
```

**示例 2：**

```
输入：nums = [4,4,3,2,1]
输出：[[4,4]]
```

**提示：**

- `1 <= nums.length <= 15`
- `-100 <= nums[i] <= 100`

## English Statement

Given an integer array `nums`, return *all the different possible non-decreasing subsequences of the given array with at least two elements*. You may return the answer in **any order**.

**Example 1:**

```
Input: nums = [4,6,7,7]
Output: [[4,6],[4,6,7],[4,6,7,7],[4,7],[4,7,7],[6,7],[6,7,7],[7,7]]
```

**Example 2:**

```
Input: nums = [4,4,3,2,1]
Output: [[4,4]]
```

**Constraints:**

- `1 <= nums.length <= 15`
- `-100 <= nums[i] <= 100`

## Hints

_No hints available._

## Similar Questions

- [最长数对链](https://leetcode.cn/problems/maximum-length-of-pair-chain/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def findSubsequences(self, nums: list[int]) -> list[list[int]]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<int>> findSubsequences(vector<int>& nums) {
        
    }
};
```
