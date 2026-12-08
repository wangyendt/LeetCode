---
id: "2815"
slug: "max-pair-sum-in-an-array"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table"]
ac_rate: 76.30111246980226
likes: 41
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/max-pair-sum-in-an-array/"
leetcode_com_url: "https://leetcode.com/problems/max-pair-sum-in-an-array/"
---

# 2815. 数组中的最大数对和 / Max Pair Sum in an Array

## 中文题目

给你一个下标从 **0** 开始的整数数组 `nums` 。请你从 `nums` 中找出和 **最大** 的一对数，且这两个数数位上最大的数字相等。

返回最大和，如果不存在满足题意的数字对，返回 `-1` *。*

**示例 1：**

```
输入：nums = [51,71,17,24,42]
输出：88
解释：
i = 1 和 j = 2 ，nums[i] 和 nums[j] 数位上最大的数字相等，且这一对的总和 71 + 17 = 88 。 
i = 3 和 j = 4 ，nums[i] 和 nums[j] 数位上最大的数字相等，且这一对的总和 24 + 42 = 66 。
可以证明不存在其他数对满足数位上最大的数字相等，所以答案是 88 。
```

**示例 2：**

```
输入：nums = [1,2,3,4]
输出：-1
解释：不存在数对满足数位上最大的数字相等。
```

**提示：**

- `2 <= nums.length <= 100`
- `1 <= nums[i] <= 104`

## English Statement

You are given an integer array `nums`. You have to find the **maximum** sum of a pair of numbers from `nums` such that the **largest digit** in both numbers is equal.

For example, 2373 is made up of three distinct digits: 2, 3, and 7, where 7 is the largest among them.

Return the **maximum** sum or -1 if no such pair exists.

**Example 1:**

**Input:** nums = \[112,131,411\]

**Output:** -1

**Explanation:**

Each numbers largest digit in order is \[2,3,4\].

**Example 2:**

**Input:** nums = \[2536,1613,3366,162\]

**Output:** 5902

**Explanation:**

All the numbers have 6 as their largest digit, so the answer is 2536 + 3366 = 5902.

**Example 3:**

**Input:** nums = \[51,71,17,24,42\]

**Output:** 88

**Explanation:**

Each number's largest digit in order is \[5,7,7,4,4\].

So we have only two possible pairs, 71 + 17 = 88 and 24 + 42 = 66.

**Constraints:**

- `2 <= nums.length <= 100`
- `1 <= nums[i] <= 104`

## Hints

- Find the largest and second largest element with maximum digits equal to x where 1<=x<=9.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxSum(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxSum(vector<int>& nums) {
        
    }
};
```
