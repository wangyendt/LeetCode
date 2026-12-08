---
id: "560"
slug: "subarray-sum-equals-k"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","prefix-sum"]
ac_rate: 47.228980894153196
likes: 3320
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/subarray-sum-equals-k/"
leetcode_com_url: "https://leetcode.com/problems/subarray-sum-equals-k/"
---

# 560. 和为 K 的子数组 / Subarray Sum Equals K

## 中文题目

给你一个整数数组 `nums` 和一个整数 `k` ，请你统计并返回 *该数组中和为 `k` 的子数组的个数* 。

子数组是数组中元素的连续非空序列。

**示例 1：**

```
输入：nums = [1,1,1], k = 2
输出：2
```

**示例 2：**

```
输入：nums = [1,2,3], k = 3
输出：2
```

**提示：**

- `1 <= nums.length <= 2 * 104`
- `-1000 <= nums[i] <= 1000`
- `-107 <= k <= 107`

## English Statement

Given an array of integers `nums` and an integer `k`, return *the total number of subarrays whose sum equals to* `k`.

A subarray is a contiguous **non-empty** sequence of elements within an array.

**Example 1:**

```
Input: nums = [1,1,1], k = 2
Output: 2
```

**Example 2:**

```
Input: nums = [1,2,3], k = 3
Output: 2
```

**Constraints:**

- `1 <= nums.length <= 2 * 104`
- `-1000 <= nums[i] <= 1000`
- `-107 <= k <= 107`

## Hints

- Will Brute force work here? Try to optimize it.
- Can we optimize it by using some extra space?
- What about storing sum frequencies in a hash table? Will it be useful?
- sum(i,j)=sum(0,j)-sum(0,i), where sum(i,j) represents the sum of all the elements from index i to j-1. Can we use this property to optimize it.

## Similar Questions

- [两数之和](https://leetcode.cn/problems/two-sum/) (Easy)
- [连续的子数组和](https://leetcode.cn/problems/continuous-subarray-sum/) (Medium)
- [乘积小于 K 的子数组](https://leetcode.cn/problems/subarray-product-less-than-k/) (Medium)
- [寻找数组的中心下标](https://leetcode.cn/problems/find-pivot-index/) (Easy)
- [和可被 K 整除的子数组](https://leetcode.cn/problems/subarray-sums-divisible-by-k/) (Medium)
- [将 x 减到 0 的最小操作数](https://leetcode.cn/problems/minimum-operations-to-reduce-x-to-zero/) (Medium)
- [半径为 k 的子数组平均值](https://leetcode.cn/problems/k-radius-subarray-averages/) (Medium)
- [数组的最大总分](https://leetcode.cn/problems/maximum-sum-score-of-array/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int subarraySum(vector<int>& nums, int k) {
        
    }
};
```
