---
id: "643"
slug: "maximum-average-subarray-i"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","sliding-window"]
ac_rate: 44.526637056326145
likes: 463
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-average-subarray-i/"
leetcode_com_url: "https://leetcode.com/problems/maximum-average-subarray-i/"
---

# 643. 子数组最大平均数 I / Maximum Average Subarray I

## 中文题目

给你一个由 `n` 个元素组成的整数数组 `nums` 和一个整数 `k` 。

请你找出平均数最大且 **长度为 `k`** 的连续子数组，并输出该最大平均数。

任何误差小于 `10-5` 的答案都将被视为正确答案。

**示例 1：**

```
输入：nums = [1,12,-5,-6,50,3], k = 4
输出：12.75
解释：最大平均数 (12-5-6+50)/4 = 51/4 = 12.75
```

**示例 2：**

```
输入：nums = [5], k = 1
输出：5.00000
```

**提示：**

- `n == nums.length`
- `1 <= k <= n <= 105`
- `-104 <= nums[i] <= 104`

## English Statement

You are given an integer array `nums` consisting of `n` elements, and an integer `k`.

Find a contiguous subarray whose **length is equal to** `k` that has the maximum average value and return *this value*. Any answer with a calculation error less than `10-5` will be accepted.

**Example 1:**

```
Input: nums = [1,12,-5,-6,50,3], k = 4
Output: 12.75000
Explanation: Maximum average is (12 - 5 - 6 + 50) / 4 = 51 / 4 = 12.75
```

**Example 2:**

```
Input: nums = [5], k = 1
Output: 5.00000
```

**Constraints:**

- `n == nums.length`
- `1 <= k <= n <= 105`
- `-104 <= nums[i] <= 104`

## Hints

_No hints available._

## Similar Questions

- [子数组最大平均数 II](https://leetcode.cn/problems/maximum-average-subarray-ii/) (Hard)
- [半径为 k 的子数组平均值](https://leetcode.cn/problems/k-radius-subarray-averages/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    double findMaxAverage(vector<int>& nums, int k) {
        
    }
};
```
