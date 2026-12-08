---
id: "689"
slug: "maximum-sum-of-3-non-overlapping-subarrays"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","dynamic-programming","prefix-sum","sliding-window"]
ac_rate: 58.5553083280356
likes: 451
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-sum-of-3-non-overlapping-subarrays/"
leetcode_com_url: "https://leetcode.com/problems/maximum-sum-of-3-non-overlapping-subarrays/"
---

# 689. 三个无重叠子数组的最大和 / Maximum Sum of 3 Non-Overlapping Subarrays

## 中文题目

给你一个整数数组 `nums` 和一个整数 `k` ，找出三个长度为 `k` 、互不重叠、且全部数字和最大的子数组，并返回这三个子数组。

以下标的数组形式返回结果，数组中的每一项分别指示每个子数组的起始位置（下标从 **0** 开始）。如果有多个结果，返回字典序最小的一个。

**示例 1：**

```
输入：nums = [1,2,1,2,6,7,5,1], k = 2
输出：[0,3,5]
解释：子数组 [1, 2], [2, 6], [7, 5] 对应的起始下标为 [0, 3, 5]。
也可以取 [2, 1], 但是结果 [1, 3, 5] 在字典序上更大。
```

**示例 2：**

```
输入：nums = [1,2,1,2,1,2,1,2,1], k = 2
输出：[0,2,4]
```

**提示：**

- `1 <= nums.length <= 2 * 104`
- `1 <= nums[i] < 216`
- `1 <= k <= floor(nums.length / 3)`

## English Statement

Given an integer array `nums` and an integer `k`, find three non-overlapping subarrays of length `k` with maximum sum and return them.

Return the result as a list of indices representing the starting position of each interval (**0-indexed**). If there are multiple answers, return the lexicographically smallest one.

**Example 1:**

```
Input: nums = [1,2,1,2,6,7,5,1], k = 2
Output: [0,3,5]
Explanation: Subarrays [1, 2], [2, 6], [7, 5] correspond to the starting indices [0, 3, 5].
We could have also taken [2, 1], but an answer of [1, 3, 5] would be lexicographically larger.
```

**Example 2:**

```
Input: nums = [1,2,1,2,1,2,1,2,1], k = 2
Output: [0,2,4]
```

**Constraints:**

- `1 <= nums.length <= 2 * 104`
- `1 <= nums[i] < 216`
- `1 <= k <= floor(nums.length / 3)`

## Hints

_No hints available._

## Similar Questions

- [买卖股票的最佳时机 III](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock-iii/) (Hard)
- [变长子数组求和](https://leetcode.cn/problems/sum-of-variable-length-subarrays/) (Easy)
- [选择不同 X 值三元组使 Y 值之和最大](https://leetcode.cn/problems/maximize-ysum-by-picking-a-triplet-of-distinct-xvalues/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maxSumOfThreeSubarrays(self, nums: list[int], k: int) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> maxSumOfThreeSubarrays(vector<int>& nums, int k) {
        
    }
};
```
