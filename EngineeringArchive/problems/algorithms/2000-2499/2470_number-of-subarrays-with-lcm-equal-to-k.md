---
id: "2470"
slug: "number-of-subarrays-with-lcm-equal-to-k"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","math","number-theory"]
ac_rate: 43.00239234449761
likes: 46
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/number-of-subarrays-with-lcm-equal-to-k/"
leetcode_com_url: "https://leetcode.com/problems/number-of-subarrays-with-lcm-equal-to-k/"
---

# 2470. 最小公倍数等于 K 的子数组数目 / Number of Subarrays With LCM Equal to K

## 中文题目

给你一个整数数组 `nums` 和一个整数 `k` ，请你统计并返回 `nums` 的 **子数组** 中满足 *元素最小公倍数为 `k`* 的子数组数目。

**子数组** 是数组中一个连续非空的元素序列。

**数组的最小公倍数** 是可被所有数组元素整除的最小正整数。

**示例 1 ：**

```
输入：nums = [3,6,2,7,1], k = 6
输出：4
解释：以 6 为最小公倍数的子数组是：
- [3,6,2,7,1]
- [3,6,2,7,1]
- [3,6,2,7,1]
- [3,6,2,7,1]
```

**示例 2 ：**

```
输入：nums = [3], k = 2
输出：0
解释：不存在以 2 为最小公倍数的子数组。
```

**提示：**

- `1 <= nums.length <= 1000`
- `1 <= nums[i], k <= 1000`

## English Statement

Given an integer array `nums` and an integer `k`, return *the number of **subarrays** of* `nums` *where the least common multiple of the subarray's elements is* `k`.

A **subarray** is a contiguous non-empty sequence of elements within an array.

The **least common multiple of an array** is the smallest positive integer that is divisible by all the array elements.

**Example 1:**

```
Input: nums = [3,6,2,7,1], k = 6
Output: 4
Explanation: The subarrays of nums where 6 is the least common multiple of all the subarray's elements are:
- [3,6,2,7,1]
- [3,6,2,7,1]
- [3,6,2,7,1]
- [3,6,2,7,1]
```

**Example 2:**

```
Input: nums = [3], k = 2
Output: 0
Explanation: There are no subarrays of nums where 2 is the least common multiple of all the subarray's elements.
```

**Constraints:**

- `1 <= nums.length <= 1000`
- `1 <= nums[i], k <= 1000`

## Hints

- The constraints on nums.length are small. It is possible to check every subarray.
- To calculate LCM, you can use a built-in function or the formula lcm(a, b) = a \* b / gcd(a, b).
- As you calculate the LCM of more numbers, it can only become greater. Once it becomes greater than k, you know that any larger subarrays containing all the current elements will not work.

## Similar Questions

- [最大公因数等于 K 的子数组数目](https://leetcode.cn/problems/number-of-subarrays-with-gcd-equal-to-k/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def subarrayLCM(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int subarrayLCM(vector<int>& nums, int k) {
        
    }
};
```
