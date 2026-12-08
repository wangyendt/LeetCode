---
id: "974"
slug: "subarray-sums-divisible-by-k"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","prefix-sum"]
ac_rate: 51.03661767576763
likes: 600
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/subarray-sums-divisible-by-k/"
leetcode_com_url: "https://leetcode.com/problems/subarray-sums-divisible-by-k/"
---

# 974. 和可被 K 整除的子数组 / Subarray Sums Divisible by K

## 中文题目

给定一个整数数组 `nums` 和一个整数 `k` ，返回其中元素之和可被 `k` 整除的非空 **子数组** 的数目。

**子数组** 是数组中 **连续** 的部分。

**示例 1：**

```
输入：nums = [4,5,0,-2,-3,1], k = 5
输出：7
解释：
有 7 个子数组满足其元素之和可被 k = 5 整除：
[4, 5, 0, -2, -3, 1], [5], [5, 0], [5, 0, -2, -3], [0], [0, -2, -3], [-2, -3]
```

**示例 2:**

```
输入: nums = [5], k = 9
输出: 0
```

**提示:**

- `1 <= nums.length <= 3 * 104`
- `-104 <= nums[i] <= 104`
- `2 <= k <= 104`

## English Statement

Given an integer array `nums` and an integer `k`, return *the number of non-empty **subarrays** that have a sum divisible by* `k`.

A **subarray** is a **contiguous** part of an array.

**Example 1:**

```
Input: nums = [4,5,0,-2,-3,1], k = 5
Output: 7
Explanation: There are 7 subarrays with a sum divisible by k = 5:
[4, 5, 0, -2, -3, 1], [5], [5, 0], [5, 0, -2, -3], [0], [0, -2, -3], [-2, -3]
```

**Example 2:**

```
Input: nums = [5], k = 9
Output: 0
```

**Constraints:**

- `1 <= nums.length <= 3 * 104`
- `-104 <= nums[i] <= 104`
- `2 <= k <= 104`

## Hints

_No hints available._

## Similar Questions

- [和为 K 的子数组](https://leetcode.cn/problems/subarray-sum-equals-k/) (Medium)
- [使数组和能被 P 整除](https://leetcode.cn/problems/make-sum-divisible-by-p/) (Medium)
- [统计坏数对的数目](https://leetcode.cn/problems/count-number-of-bad-pairs/) (Medium)
- [找出字符串的可整除数组](https://leetcode.cn/problems/find-the-divisibility-array-of-a-string/) (Medium)
- [统计趣味子数组的数目](https://leetcode.cn/problems/count-of-interesting-subarrays/) (Medium)
- [长度可被 K 整除的子数组的最大元素和](https://leetcode.cn/problems/maximum-subarray-sum-with-length-divisible-by-k/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def subarraysDivByK(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int subarraysDivByK(vector<int>& nums, int k) {
        
    }
};
```
