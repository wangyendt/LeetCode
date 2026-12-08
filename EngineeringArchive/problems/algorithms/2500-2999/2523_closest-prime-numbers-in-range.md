---
id: "2523"
slug: "closest-prime-numbers-in-range"
difficulty: "Medium"
category: "Algorithms"
tags: ["math","number-theory","primality-test","sieve-theory","prime-number-sieve"]
ac_rate: 45.11609756097561
likes: 33
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/closest-prime-numbers-in-range/"
leetcode_com_url: "https://leetcode.com/problems/closest-prime-numbers-in-range/"
---

# 2523. 范围内最接近的两个质数 / Closest Prime Numbers in Range

## 中文题目

给你两个正整数 `left` 和 `right` ，请你找到两个整数 `num1` 和 `num2` ，它们满足：

- `left <= nums1 < nums2 <= right ` 。
- `nums1` 和 `nums2` 都是 **质数** 。
- `nums2 - nums1` 是满足上述条件的质数对中的 **最小值** 。

请你返回正整数数组 `ans = [nums1, nums2]` 。如果有多个整数对满足上述条件，请你返回 `nums1` 最小的质数对。如果不存在符合题意的质数对，请你返回 `[-1, -1]` 。

**示例 1：**

```
输入：left = 10, right = 19
输出：[11,13]
解释：10 到 19 之间的质数为 11 ，13 ，17 和 19 。
质数对的最小差值是 2 ，[11,13] 和 [17,19] 都可以得到最小差值。
由于 11 比 17 小，我们返回第一个质数对。
```

**示例 2：**

```
输入：left = 4, right = 6
输出：[-1,-1]
解释：给定范围内只有一个质数，所以题目条件无法被满足。
```

**提示：**

- `1 <= left <= right <= 106`

## English Statement

Given two positive integers `left` and `right`, find the two integers `num1` and `num2` such that:

- ` left <= num1 < num2 <= right  `.
- Both `num1` and `num2` are prime numbers.
- `num2 - num1` is the **minimum** amongst all other pairs satisfying the above conditions.

Return the positive integer array `ans = [num1, num2]`. If there are multiple pairs satisfying these conditions, return the one with the **smallest** `num1` value. If no such numbers exist, return `[-1, -1]`*.*

**Example 1:**

```
Input: left = 10, right = 19
Output: [11,13]
Explanation: The prime numbers between 10 and 19 are 11, 13, 17, and 19.
The closest gap between any pair is 2, which can be achieved by [11,13] or [17,19].
Since 11 is smaller than 17, we return the first pair.
```

**Example 2:**

```
Input: left = 4, right = 6
Output: [-1,-1]
Explanation: There exists only one prime number in the given range, so the conditions cannot be satisfied.
```

**Constraints:**

- `1 <= left <= right <= 106`

## Hints

- Use Sieve of Eratosthenes to mark numbers that are primes.
- Iterate from right to left and find pair with the minimum distance between marked numbers.

## Similar Questions

- [生成乘积数组的方案数](https://leetcode.cn/problems/count-ways-to-make-array-with-product/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def closestPrimes(self, left: int, right: int) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> closestPrimes(int left, int right) {
        
    }
};
```
