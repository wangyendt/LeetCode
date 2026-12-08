---
id: "2386"
slug: "find-the-k-sum-of-an-array"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","sorting","heap-priority-queue"]
ac_rate: 55.283903802015764
likes: 153
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-k-sum-of-an-array/"
leetcode_com_url: "https://leetcode.com/problems/find-the-k-sum-of-an-array/"
---

# 2386. 找出数组的第 K 大和 / Find the K-Sum of an Array

## 中文题目

给你一个整数数组 `nums` 和一个 **正** 整数 `k` 。你可以选择数组的任一 **子序列** 并且对其全部元素求和。

数组的 **第 k 大和** 定义为：可以获得的第 `k` 个 **最大** 子序列和（子序列和允许出现重复）

返回数组的 **第 k 大和** 。

子序列是一个可以由其他数组删除某些或不删除元素派生而来的数组，且派生过程不改变剩余元素的顺序。

**注意：**空子序列的和视作 `0` 。

**示例 1：**

```
输入：nums = [2,4,-2], k = 5
输出：2
解释：所有可能获得的子序列和列出如下，按递减顺序排列：
6、4、4、2、2、0、0、-2
数组的第 5 大和是 2 。
```

**示例 2：**

```
输入：nums = [1,-2,3,4,-10,12], k = 16
输出：10
解释：数组的第 16 大和是 10 。
```

**提示：**

- `n == nums.length`
- `1 <= n <= 105`
- `-109 <= nums[i] <= 109`
- `1 <= k <= min(2000, 2n)`

## English Statement

You are given an integer array `nums` and a **positive** integer `k`. You can choose any **subsequence** of the array and sum all of its elements together.

We define the **K-Sum** of the array as the `kth` **largest** subsequence sum that can be obtained (**not** necessarily distinct).

Return *the K-Sum of the array*.

A **subsequence** is an array that can be derived from another array by deleting some or no elements without changing the order of the remaining elements.

**Note** that the empty subsequence is considered to have a sum of `0`.

**Example 1:**

```
Input: nums = [2,4,-2], k = 5
Output: 2
Explanation: All the possible subsequence sums that we can obtain are the following sorted in decreasing order:
6, 4, 4, 2, 2, 0, 0, -2.
The 5-Sum of the array is 2.
```

**Example 2:**

```
Input: nums = [1,-2,3,4,-10,12], k = 16
Output: 10
Explanation: The 16-Sum of the array is 10.
```

**Constraints:**

- `n == nums.length`
- `1 <= n <= 105`
- `-109 <= nums[i] <= 109`
- `1 <= k <= min(2000, 2n)`

## Hints

- Start from the largest sum possible, and keep finding the next largest sum until you reach the kth sum.
- Starting from a sum, what are the two next largest sums that you can obtain from it?

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def kSum(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long kSum(vector<int>& nums, int k) {
        
    }
};
```
