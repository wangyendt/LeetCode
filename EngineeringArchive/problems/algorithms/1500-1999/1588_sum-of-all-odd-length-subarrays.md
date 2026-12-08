---
id: "1588"
slug: "sum-of-all-odd-length-subarrays"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","math","prefix-sum"]
ac_rate: 81.85869510790647
likes: 302
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/sum-of-all-odd-length-subarrays/"
leetcode_com_url: "https://leetcode.com/problems/sum-of-all-odd-length-subarrays/"
---

# 1588. 所有奇数长度子数组的和 / Sum of All Odd Length Subarrays

## 中文题目

给你一个正整数数组 `arr` ，请你计算所有可能的奇数长度子数组的和。

**子数组** 定义为原数组中的一个连续子序列。

请你返回 `arr` 中 **所有奇数长度子数组的和** 。

**示例 1：**

```
输入：arr = [1,4,2,5,3]
输出：58
解释：所有奇数长度子数组和它们的和为：
[1] = 1
[4] = 4
[2] = 2
[5] = 5
[3] = 3
[1,4,2] = 7
[4,2,5] = 11
[2,5,3] = 10
[1,4,2,5,3] = 15
我们将所有值求和得到 1 + 4 + 2 + 5 + 3 + 7 + 11 + 10 + 15 = 58
```

**示例 2：**

```
输入：arr = [1,2]
输出：3
解释：总共只有 2 个长度为奇数的子数组，[1] 和 [2]。它们的和为 3 。
```

**示例 3：**

```
输入：arr = [10,11,12]
输出：66
```

**提示：**

- `1 <= arr.length <= 100`
- `1 <= arr[i] <= 1000`

**进阶：**

你可以设计一个 O(n) 时间复杂度的算法解决此问题吗？

## English Statement

Given an array of positive integers `arr`, return *the sum of all possible **odd-length subarrays** of* `arr`.

A **subarray** is a contiguous subsequence of the array.

**Example 1:**

```
Input: arr = [1,4,2,5,3]
Output: 58
Explanation: The odd-length subarrays of arr and their sums are:
[1] = 1
[4] = 4
[2] = 2
[5] = 5
[3] = 3
[1,4,2] = 7
[4,2,5] = 11
[2,5,3] = 10
[1,4,2,5,3] = 15
If we add all these together we get 1 + 4 + 2 + 5 + 3 + 7 + 11 + 10 + 15 = 58
```

**Example 2:**

```
Input: arr = [1,2]
Output: 3
Explanation: There are only 2 subarrays of odd length, [1] and [2]. Their sum is 3.
```

**Example 3:**

```
Input: arr = [10,11,12]
Output: 66
```

**Constraints:**

- `1 <= arr.length <= 100`
- `1 <= arr[i] <= 1000`

**Follow up:**

Could you solve this problem in O(n) time complexity?

## Hints

- You can brute force – try every (i,j) pair, and if the length is odd, go through and add the sum to the answer.

## Similar Questions

- [特殊元素平方和](https://leetcode.cn/problems/sum-of-squares-of-special-elements/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def sumOddLengthSubarrays(self, arr: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int sumOddLengthSubarrays(vector<int>& arr) {
        
    }
};
```
