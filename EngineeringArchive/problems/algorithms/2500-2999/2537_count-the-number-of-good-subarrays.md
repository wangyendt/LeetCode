---
id: "2537"
slug: "count-the-number-of-good-subarrays"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","sliding-window"]
ac_rate: 63.93702529311997
likes: 138
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/count-the-number-of-good-subarrays/"
leetcode_com_url: "https://leetcode.com/problems/count-the-number-of-good-subarrays/"
---

# 2537. 统计好子数组的数目 / Count the Number of Good Subarrays

## 中文题目

给你一个整数数组 `nums` 和一个整数 `k` ，请你返回 `nums` 中 **好** 子数组的数目。

一个子数组 `arr` 如果有 **至少** `k` 对下标 `(i, j)` 满足 `i < j` 且 `arr[i] == arr[j]` ，那么称它是一个 **好** 子数组。

**子数组** 是原数组中一段连续 **非空** 的元素序列。

**示例 1：**

```
输入：nums = [1,1,1,1,1], k = 10
输出：1
解释：唯一的好子数组是这个数组本身。
```

**示例 2：**

```
输入：nums = [3,1,4,3,2,2,4], k = 2
输出：4
解释：总共有 4 个不同的好子数组：
- [3,1,4,3,2,2] 有 2 对。
- [3,1,4,3,2,2,4] 有 3 对。
- [1,4,3,2,2,4] 有 2 对。
- [4,3,2,2,4] 有 2 对。
```

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i], k <= 109`

## English Statement

Given an integer array `nums` and an integer `k`, return *the number of **good** subarrays of* `nums`.

A subarray `arr` is **good** if there are **at least** `k` pairs of indices `(i, j)` such that `i < j` and `arr[i] == arr[j]`.

A **subarray** is a contiguous **non-empty** sequence of elements within an array.

**Example 1:**

```
Input: nums = [1,1,1,1,1], k = 10
Output: 1
Explanation: The only good subarray is the array nums itself.
```

**Example 2:**

```
Input: nums = [3,1,4,3,2,2,4], k = 2
Output: 4
Explanation: There are 4 different good subarrays:
- [3,1,4,3,2,2] that has 2 pairs.
- [3,1,4,3,2,2,4] that has 3 pairs.
- [1,4,3,2,2,4] that has 2 pairs.
- [4,3,2,2,4] that has 2 pairs.
```

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i], k <= 109`

## Hints

- For a fixed index l, try to find the minimum value of index r, such that the subarray is not good
- When a number is added to a subarray, it increases the number of pairs by its previous appearances.
- When a number is removed from the subarray, it decreases the number of pairs by its remaining appearances.
- Maintain 2-pointers l and r such that we can keep in account the number of equal pairs.

## Similar Questions

- [统计同质子字符串的数目](https://leetcode.cn/problems/count-number-of-homogenous-substrings/) (Medium)
- [长度为 K 子数组中的最大和](https://leetcode.cn/problems/maximum-sum-of-distinct-subarrays-with-length-k/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def countGood(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long countGood(vector<int>& nums, int k) {
        
    }
};
```
