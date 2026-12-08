---
id: "862"
slug: "shortest-subarray-with-sum-at-least-k"
difficulty: "Hard"
category: "Algorithms"
tags: ["queue","array","binary-search","prefix-sum","sliding-window","monotonic-queue","heap-priority-queue"]
ac_rate: 29.398164184274332
likes: 823
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/shortest-subarray-with-sum-at-least-k/"
leetcode_com_url: "https://leetcode.com/problems/shortest-subarray-with-sum-at-least-k/"
---

# 862. 和至少为 K 的最短子数组 / Shortest Subarray with Sum at Least K

## 中文题目

给你一个整数数组 `nums` 和一个整数 `k` ，找出 `nums` 中和至少为 `k` 的 **最短非空子数组** ，并返回该子数组的长度。如果不存在这样的 **子数组** ，返回 `-1` 。

**子数组** 是数组中 **连续** 的一部分。

**示例 1：**

```
输入：nums = [1], k = 1
输出：1
```

**示例 2：**

```
输入：nums = [1,2], k = 4
输出：-1
```

**示例 3：**

```
输入：nums = [2,-1,2], k = 3
输出：3
```

**提示：**

- `1 <= nums.length <= 105`
- `-105 <= nums[i] <= 105`
- `1 <= k <= 109`

## English Statement

Given an integer array `nums` and an integer `k`, return *the length of the shortest non-empty **subarray** of* `nums` *with a sum of at least* `k`. If there is no such **subarray**, return `-1`.

A **subarray** is a **contiguous** part of an array.

**Example 1:**

```
Input: nums = [1], k = 1
Output: 1
```

**Example 2:**

```
Input: nums = [1,2], k = 4
Output: -1
```

**Example 3:**

```
Input: nums = [2,-1,2], k = 3
Output: 3
```

**Constraints:**

- `1 <= nums.length <= 105`
- `-105 <= nums[i] <= 105`
- `1 <= k <= 109`

## Hints

_No hints available._

## Similar Questions

- [或值至少为 K 的最短子数组 II](https://leetcode.cn/problems/shortest-subarray-with-or-at-least-k-ii/) (Medium)
- [或值至少为 K 的最短子数组 I](https://leetcode.cn/problems/shortest-subarray-with-or-at-least-k-i/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def shortestSubarray(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int shortestSubarray(vector<int>& nums, int k) {
        
    }
};
```
