---
id: "2871"
slug: "split-array-into-maximum-number-of-subarrays"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","bit-manipulation","array"]
ac_rate: 55.57680605059549
likes: 23
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/split-array-into-maximum-number-of-subarrays/"
leetcode_com_url: "https://leetcode.com/problems/split-array-into-maximum-number-of-subarrays/"
---

# 2871. 将数组分割成最多数目的子数组 / Split Array Into Maximum Number of Subarrays

## 中文题目

给你一个只包含 **非负** 整数的数组 `nums` 。

我们定义满足 `l <= r` 的子数组 `nums[l..r]` 的分数为 `nums[l] AND nums[l + 1] AND ... AND nums[r]` ，其中 **AND** 是按位与运算。

请你将数组分割成一个或者更多子数组，满足：

- **每个** 元素都 **只** 属于一个子数组。
- 子数组分数之和尽可能 **小** 。

请你在满足以上要求的条件下，返回 **最多** 可以得到多少个子数组。

一个 **子数组** 是一个数组中一段连续的元素。

**示例 1：**

```
输入：nums = [1,0,2,0,1,2]
输出：3
解释：我们可以将数组分割成以下子数组：
- [1,0] 。子数组分数为 1 AND 0 = 0 。
- [2,0] 。子数组分数为 2 AND 0 = 0 。
- [1,2] 。子数组分数为 1 AND 2 = 0 。
分数之和为 0 + 0 + 0 = 0 ，是我们可以得到的最小分数之和。
在分数之和为 0 的前提下，最多可以将数组分割成 3 个子数组。所以返回 3 。
```

**示例 2：**

```
输入：nums = [5,7,1,3]
输出：1
解释：我们可以将数组分割成一个子数组：[5,7,1,3] ，分数为 1 ，这是可以得到的最小总分数。
在总分数为 1 的前提下，最多可以将数组分割成 1 个子数组。所以返回 1 。
```

**提示：**

- `1 <= nums.length <= 105`
- `0 <= nums[i] <= 106`

## English Statement

You are given an array `nums` consisting of **non-negative** integers.

We define the score of subarray `nums[l..r]` such that `l <= r` as `nums[l] AND nums[l + 1] AND ... AND nums[r]` where **AND** is the bitwise `AND` operation.

Consider splitting the array into one or more subarrays such that the following conditions are satisfied:

- **E****ach** element of the array belongs to **exactly** one subarray.
- The sum of scores of the subarrays is the **minimum** possible.

Return *the **maximum** number of subarrays in a split that satisfies the conditions above.*

A **subarray** is a contiguous part of an array.

**Example 1:**

```
Input: nums = [1,0,2,0,1,2]
Output: 3
Explanation: We can split the array into the following subarrays:
- [1,0]. The score of this subarray is 1 AND 0 = 0.
- [2,0]. The score of this subarray is 2 AND 0 = 0.
- [1,2]. The score of this subarray is 1 AND 2 = 0.
The sum of scores is 0 + 0 + 0 = 0, which is the minimum possible score that we can obtain.
It can be shown that we cannot split the array into more than 3 subarrays with a total score of 0. So we return 3.
```

**Example 2:**

```
Input: nums = [5,7,1,3]
Output: 1
Explanation: We can split the array into one subarray: [5,7,1,3] with a score of 1, which is the minimum possible score that we can obtain.
It can be shown that we cannot split the array into more than 1 subarray with a total score of 1. So we return 1.
```

**Constraints:**

- `1 <= nums.length <= 105`
- `0 <= nums[i] <= 106`

## Hints

- The minimum score will always be the bitwise `AND` of all elements of the array.
- If the minimum score is not equal to `0`, the only possible split will be to keep all elements in one subarray.
- Otherwise, all of the subarrays should have a score of `0`, we can greedily split the array while trying to make each subarray as small as possible.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxSubarrays(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxSubarrays(vector<int>& nums) {
        
    }
};
```
