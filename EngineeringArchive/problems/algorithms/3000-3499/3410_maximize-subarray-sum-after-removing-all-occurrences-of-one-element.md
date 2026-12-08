---
id: "3410"
slug: "maximize-subarray-sum-after-removing-all-occurrences-of-one-element"
difficulty: "Hard"
category: "Algorithms"
tags: ["segment-tree","array","hash-table","divide-and-conquer","dynamic-programming","prefix-sum"]
ac_rate: 41.47248388696083
likes: 9
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximize-subarray-sum-after-removing-all-occurrences-of-one-element/"
leetcode_com_url: "https://leetcode.com/problems/maximize-subarray-sum-after-removing-all-occurrences-of-one-element/"
---

# 3410. 删除所有值为某个元素后的最大子数组和 / Maximize Subarray Sum After Removing All Occurrences of One Element

## 中文题目

给你一个整数数组 `nums` 。

你可以对数组执行以下操作 **至多** 一次：

- 选择 `nums` 中存在的 **任意** 整数 `X` ，确保删除所有值为 `X` 的元素后剩下数组 **非空** 。
- 将数组中 **所有** 值为 `X` 的元素都删除。

请你返回 **所有** 可能得到的数组中 **最大** 子数组 和为多少。

**示例 1：**

**输入：**nums = \[-3,2,-2,-1,3,-2,3\]

**输出：**7

**解释：**

我们执行至多一次操作后可以得到以下数组：

- 原数组是 `nums = [-3, 2, -2, -1, 3, -2, 3]` 。最大子数组和为 `3 + (-2) + 3 = 4` 。
- 删除所有 `X = -3` 后得到 `nums = [2, -2, -1, 3, -2, 3]` 。最大子数组和为 `3 + (-2) + 3 = 4` 。
- 删除所有 `X = -2` 后得到 `nums = [-3, 2, -1, 3, 3]` 。最大子数组和为 `2 + (-1) + 3 + 3 = 7` 。
- 删除所有 `X = -1` 后得到 `nums = [-3, 2, -2, 3, -2, 3]` 。最大子数组和为 `3 + (-2) + 3 = 4` 。
- 删除所有 `X = 3` 后得到 `nums = [-3, 2, -2, -1, -2]` 。最大子数组和为 2 。

输出为 `max(4, 4, 7, 4, 2) = 7` 。

**示例 2：**

**输入：**nums = \[1,2,3,4\]

**输出：**10

**解释：**

最优操作是不删除任何元素。

**提示：**

- `1 <= nums.length <= 105`
- `-106 <= nums[i] <= 106`

## English Statement

You are given an integer array `nums`.

You can do the following operation on the array **at most** once:

- Choose **any** integer `x` such that `nums` remains **non-empty** on removing all occurrences of `x`.
- Remove **all** occurrences of `x` from the array.

Return the **maximum** subarray sum across **all** possible resulting arrays.

**Example 1:**

**Input:** nums = \[-3,2,-2,-1,3,-2,3\]

**Output:** 7

**Explanation:**

We can have the following arrays after at most one operation:

- The original array is `nums = [-3, 2, -2, -1, 3, -2, 3]`. The maximum subarray sum is `3 + (-2) + 3 = 4`.
- Deleting all occurences of `x = -3` results in `nums = [2, -2, -1, 3, -2, 3]`. The maximum subarray sum is `3 + (-2) + 3 = 4`.
- Deleting all occurences of `x = -2` results in `nums = [-3, 2, -1, 3, 3]`. The maximum subarray sum is `2 + (-1) + 3 + 3 = 7`.
- Deleting all occurences of `x = -1` results in `nums = [-3, 2, -2, 3, -2, 3]`. The maximum subarray sum is `3 + (-2) + 3 = 4`.
- Deleting all occurences of `x = 3` results in `nums = [-3, 2, -2, -1, -2]`. The maximum subarray sum is 2.

The output is `max(4, 4, 7, 4, 2) = 7`.

**Example 2:**

**Input:** nums = \[1,2,3,4\]

**Output:** 10

**Explanation:**

It is optimal to not perform any operations.

**Constraints:**

- `1 <= nums.length <= 105`
- `-106 <= nums[i] <= 106`

## Hints

- Use a segment tree data structure to solve the problem.
- Each node of the segment tree should store the subarray sum, the maximum subarray sum, the maximum prefix sum, and the maximum suffix sum within the subarray defined by that node.

## Similar Questions

- [最大子数组和](https://leetcode.cn/problems/maximum-subarray/) (Medium)
- [删除一次得到子数组最大和](https://leetcode.cn/problems/maximum-subarray-sum-with-one-deletion/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maxSubarraySum(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maxSubarraySum(vector<int>& nums) {
        
    }
};
```
