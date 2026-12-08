---
id: "4132"
slug: "valid-prefix-sum-rearrangement"
difficulty: "Medium"
category: "Algorithms"
tags: []
ac_rate: 24.562976243836843
likes: 0
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/valid-prefix-sum-rearrangement/"
leetcode_com_url: "https://leetcode.com/problems/valid-prefix-sum-rearrangement/"
---

# 4132. 重新排列有效前缀和 / Valid Prefix Sum Rearrangement

## 中文题目

给你一个整数数组 `nums` 和一个整数 `k`。

如果 `nums` 的某个 **重新排列** 中，没有任何一个 **前缀** 和 **等于** `k`，则称该重新排列是 **有效** 的。

返回 `nums` 的 **任意** 一个有效重新排列。如果不存在有效的重新排列，则返回一个 **空** 数组。

数组的 **前缀** 是指从数组开头开始并延伸到数组中任意位置的子数组。

**子数组** 是数组中连续的 **非空** 元素序列。

**示例 1:**

**输入:** nums = \[3,1,4,2\], k = 5

**输出:** \[1,2,3,4\]

**解释:**

- `nums` 的有效重新排列之一是 `[1, 2, 3, 4]`。
- 该排列的前缀和分别为 1、3、6 和 10，其中没有一个等于 `k = 5`。

**示例 2:**

**输入:** nums = \[1,2,3\], k = 6

**输出:** \[\]

**解释:**

- `nums` 的所有元素之和为 6，因此无论如何重新排列，整个数组的前缀和始终为 6。
- 因此，不存在有效的重新排列，答案为空数组。

**提示:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`
- `1 <= k <= 1014`

## English Statement

You are given an integer array `nums` and an integer `k`.

A **rearrangement** of `nums` is called **valid** if no **prefix** sum is **equal** to `k`.

Return **any** valid rearrangement of `nums`. If no valid rearrangement exists, return an **empty** array.

**Example 1:**

**Input:** nums = \[3,1,4,2\], k = 5

**Output:** \[1,2,3,4\]

**Explanation:**

- One of the valid rearrangements of `nums` is `[1, 2, 3, 4]`.
- The prefix sums for this arrangement are 1, 3, 6, and 10, none of which are equal to `k = 5`.

**Example 2:**

**Input:** nums = \[1,2,3\], k = 6

**Output:** \[\]

**Explanation:**

- The sum of all elements of `nums` is 6, so the prefix sum of the entire array is always 6 regardless of the rearrangement.
- Therefore, no valid rearrangement exists, so the answer is an empty array.

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`
- `1 <= k <= 1014`

## Hints

- All elements are positive, so prefix sums are strictly increasing. At most one prefix can have sum k.
- If the total sum equals k, no rearrangement works. If every element is equal, can rearranging change any prefix sum?
- Sort the array and locate a prefix ending at index i whose sum equals k.
- If nums\[i\] differs from the last element, swap them. Why does this eliminate the forbidden prefix without creating another?
- Otherwise, every element after i equals nums\[i\]. If the first element is smaller, swap the first and last elements. Use positivity to show that earlier prefix sums still remain below k.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def rearrangeArray(self, nums: list[int], k: int) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> rearrangeArray(vector<int>& nums, long long k) {
        
    }
};
```
