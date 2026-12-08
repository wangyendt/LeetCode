---
id: "2447"
slug: "number-of-subarrays-with-gcd-equal-to-k"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","math","number-theory"]
ac_rate: 46.895705521472394
likes: 52
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/number-of-subarrays-with-gcd-equal-to-k/"
leetcode_com_url: "https://leetcode.com/problems/number-of-subarrays-with-gcd-equal-to-k/"
---

# 2447. 最大公因数等于 K 的子数组数目 / Number of Subarrays With GCD Equal to K

## 中文题目

给你一个整数数组 `nums` 和一个整数 `k` ，请你统计并返回 `nums` 的子数组中元素的最大公因数等于 `k` 的子数组数目。

**子数组** 是数组中一个连续的非空序列。

**数组的最大公因数** 是能整除数组中所有元素的最大整数。

**示例 1：**

```
输入：nums = [9,3,1,2,6,3], k = 3
输出：4
解释：nums 的子数组中，以 3 作为最大公因数的子数组如下：
- [9,3,1,2,6,3]
- [9,3,1,2,6,3]
- [9,3,1,2,6,3]
- [9,3,1,2,6,3]
```

**示例 2：**

```
输入：nums = [4], k = 7
输出：0
解释：不存在以 7 作为最大公因数的子数组。
```

**提示：**

- `1 <= nums.length <= 1000`
- `1 <= nums[i], k <= 109`

## English Statement

Given an integer array `nums` and an integer `k`, return *the number of **subarrays** of* `nums` *where the greatest common divisor of the subarray's elements is* `k`.

A **subarray** is a contiguous non-empty sequence of elements within an array.

The **greatest common divisor of an array** is the largest integer that evenly divides all the array elements.

**Example 1:**

```
Input: nums = [9,3,1,2,6,3], k = 3
Output: 4
Explanation: The subarrays of nums where 3 is the greatest common divisor of all the subarray's elements are:
- [9,3,1,2,6,3]
- [9,3,1,2,6,3]
- [9,3,1,2,6,3]
- [9,3,1,2,6,3]
```

**Example 2:**

```
Input: nums = [4], k = 7
Output: 0
Explanation: There are no subarrays of nums where 7 is the greatest common divisor of all the subarray's elements.
```

**Constraints:**

- `1 <= nums.length <= 1000`
- `1 <= nums[i], k <= 109`

## Hints

- The constraints on nums.length are small. It is possible to check every subarray.
- To calculate GCD, you can use a built-in function or the Euclidean Algorithm.

## Similar Questions

- [找出数组的最大公约数](https://leetcode.cn/problems/find-greatest-common-divisor-of-array/) (Easy)
- [最小公倍数等于 K 的子数组数目](https://leetcode.cn/problems/number-of-subarrays-with-lcm-equal-to-k/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def subarrayGCD(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int subarrayGCD(vector<int>& nums, int k) {
        
    }
};
```
