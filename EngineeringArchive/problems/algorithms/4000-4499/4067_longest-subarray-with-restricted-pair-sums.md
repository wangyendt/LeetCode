---
id: "4067"
slug: "longest-subarray-with-restricted-pair-sums"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","sliding-window"]
ac_rate: 48.440285204991085
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/longest-subarray-with-restricted-pair-sums/"
leetcode_com_url: "https://leetcode.com/problems/longest-subarray-with-restricted-pair-sums/"
---

# 4067. 数对和受限的最长子数组 / Longest Subarray With Restricted Pair Sums

## 中文题目

给你一个整数数组 `nums`。

如果不存在三个 **互不相同** 的下标 `i`、`j` 和 `k`，满足 `l <= i, j, k <= r` 且：

- `nums[i] + nums[j] == nums[k]`

则 子数组 `nums[l..r]` 是 **有效** 子数组。

返回 `nums` 中有效子数组的 **最大** 长度。

**子数组** 是数组中一个连续 **非空** 元素序列。

**示例 1：**

**输入：** nums = \[2,3,5,3,2,1\]

**输出：** 3

**解释：**

考虑子数组 `[3, 5, 3]`。由不同下标处的元素组成的数对，其元素和如下：

- `3 + 5 = 8`
- `3 + 3 = 6`，这里使用的是两个不同位置上的 3
- `5 + 3 = 8`

这些和都不等于剩余下标处的元素，因此该子数组是有效的。

每个长度为 4 的子数组都包含位于不同下标处的 2、3 和 5，并且 `2 + 3 = 5`。因此，不存在更长的有效子数组，答案为 3。

**示例 2：**

**输入：** nums = \[3,4,5,6\]

**输出：** 4

**解释：**

由不同下标处的任意两个元素相加，得到的和分别为 7、8、9、9、10 和 11。这些值都不等于剩余下标处的元素，因此整个数组都是有效的。

**提示：**

- `1 <= nums.length <= 1000`
- `1 <= nums[i] <= 500`

## English Statement

You are given an integer array `nums`.

A **subarray** `nums[l..r]` is valid if there are no three **distinct** indices `i`, `j`, and `k` such that `l <= i, j, k <= r` and:

- `nums[i] + nums[j] == nums[k]`

Return the **maximum** length of a valid subarray of `nums`.

**Example 1:**

**Input:** nums = \[2,3,5,3,2,1\]

**Output:** 3

**Explanation:**

Consider the subarray `[3, 5, 3]`. The pairs of elements at distinct indices have the following sums:

- `3 + 5 = 8`
- `3 + 3 = 6`, using the two different occurrences of 3
- `5 + 3 = 8`

None of these sums is an element at the remaining index, so the subarray is valid.

Every subarray of length 4 contains 2, 3, and 5 at distinct indices, where `2 + 3 = 5`. Therefore, no longer valid subarray exists, and the answer is 3.

**Example 2:**

**Input:** nums = \[3,4,5,6\]

**Output:** 4

**Explanation:**

The sums obtained from every pair of elements at distinct indices are 7, 8, 9, 9, 10, and 11. None of these values appears at the remaining index, so the entire array is valid.

**Constraints:**

- `1 <= nums.length <= 1000`
- `1 <= nums[i] <= 500`

## Hints

- **1a (Sliding Window)**: Removing elements from a valid subarray cannot make it invalid. Use a sliding window and shrink it whenever a forbidden triple appears.
- **1b (Sliding Window)**: Maintain value frequencies and counts of sums formed by pairs of distinct indices. When adding a value `x`, a new forbidden triple either has two existing values summing to `x`, or has existing values `y` and `x + y`.
- **1c (Sliding Window)**: Maintain the number of forbidden triples as elements enter and leave the window. Because values are at most 500, each update can examine all possible values.
- **2a (Pair Preprocessing)**: When the new rightmost value is `x`, it forms a forbidden triple with an earlier pair exactly when that pair's sum or absolute difference equals `x`.
- **2b (Pair Preprocessing)**: For each sum and absolute difference, store the largest smaller index among earlier pairs producing it. A matching pair forces the left boundary to move beyond that smaller index.
- **2c (Pair Preprocessing)**: Query these tables before inserting pairs involving the current index. Updating the tables by pairing the current element with every earlier element takes `O(n2)` total time.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxSubarray(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxSubarray(vector<int>& nums) {
        
    }
};
```
