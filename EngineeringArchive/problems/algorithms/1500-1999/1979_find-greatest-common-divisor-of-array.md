---
id: "1979"
slug: "find-greatest-common-divisor-of-array"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","math","greatest-common-divisor","number-theory","euclidean-algorithm"]
ac_rate: 79.47052947052947
likes: 74
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/find-greatest-common-divisor-of-array/"
leetcode_com_url: "https://leetcode.com/problems/find-greatest-common-divisor-of-array/"
---

# 1979. 找出数组的最大公约数 / Find Greatest Common Divisor of Array

## 中文题目

给你一个整数数组 `nums` ，返回数组中最大数和最小数的 **最大公约数** 。

两个数的 **最大公约数** 是能够被两个数整除的最大正整数。

**示例 1：**

```
输入：nums = [2,5,6,9,10]
输出：2
解释：
nums 中最小的数是 2
nums 中最大的数是 10
2 和 10 的最大公约数是 2
```

**示例 2：**

```
输入：nums = [7,5,6,8,3]
输出：1
解释：
nums 中最小的数是 3
nums 中最大的数是 8
3 和 8 的最大公约数是 1
```

**示例 3：**

```
输入：nums = [3,3]
输出：3
解释：
nums 中最小的数是 3
nums 中最大的数是 3
3 和 3 的最大公约数是 3
```

**提示：**

- `2 <= nums.length <= 1000`
- `1 <= nums[i] <= 1000`

## English Statement

Given an integer array `nums`, return *the **greatest common divisor** of the smallest number and largest number in* `nums`.

The **greatest common divisor** of two numbers is the largest positive integer that evenly divides both numbers.

**Example 1:**

```
Input: nums = [2,5,6,9,10]
Output: 2
Explanation:
The smallest number in nums is 2.
The largest number in nums is 10.
The greatest common divisor of 2 and 10 is 2.
```

**Example 2:**

```
Input: nums = [7,5,6,8,3]
Output: 1
Explanation:
The smallest number in nums is 3.
The largest number in nums is 8.
The greatest common divisor of 3 and 8 is 1.
```

**Example 3:**

```
Input: nums = [3,3]
Output: 3
Explanation:
The smallest number in nums is 3.
The largest number in nums is 3.
The greatest common divisor of 3 and 3 is 3.
```

**Constraints:**

- `2 <= nums.length <= 1000`
- `1 <= nums[i] <= 1000`

## Hints

- Find the minimum and maximum in one iteration. Let them be mn and mx.
- Try all the numbers in the range \[1, mn\] and check the largest number which divides both of them.

## Similar Questions

- [字符串的最大公因子](https://leetcode.cn/problems/greatest-common-divisor-of-strings/) (Easy)
- [序列中不同最大公约数的数目](https://leetcode.cn/problems/number-of-different-subsequences-gcds/) (Hard)
- [三除数](https://leetcode.cn/problems/three-divisors/) (Easy)
- [最小偶倍数](https://leetcode.cn/problems/smallest-even-multiple/) (Easy)
- [最大公因数等于 K 的子数组数目](https://leetcode.cn/problems/number-of-subarrays-with-gcd-equal-to-k/) (Medium)
- [最大公约数相等的子序列数量](https://leetcode.cn/problems/find-the-number-of-subsequences-with-equal-gcd/) (Hard)
- [最长乘积等价子数组](https://leetcode.cn/problems/maximum-subarray-with-equal-products/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def findGCD(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int findGCD(vector<int>& nums) {
        
    }
};
```
