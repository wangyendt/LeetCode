---
id: "2831"
slug: "find-the-longest-equal-subarray"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","binary-search","sliding-window"]
ac_rate: 49.43252387682556
likes: 164
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-longest-equal-subarray/"
leetcode_com_url: "https://leetcode.com/problems/find-the-longest-equal-subarray/"
---

# 2831. 找出最长等值子数组 / Find the Longest Equal Subarray

## 中文题目

给你一个下标从 **0** 开始的整数数组 `nums` 和一个整数 `k` 。

如果子数组中所有元素都相等，则认为子数组是一个 **等值子数组** 。注意，空数组是 **等值子数组** 。

从 `nums` 中删除最多 `k` 个元素后，返回可能的最长等值子数组的长度。

**子数组** 是数组中一个连续且可能为空的元素序列。

**示例 1：**

```
输入：nums = [1,3,2,3,1,3], k = 3
输出：3
解释：最优的方案是删除下标 2 和下标 4 的元素。
删除后，nums 等于 [1, 3, 3, 3] 。
最长等值子数组从 i = 1 开始到 j = 3 结束，长度等于 3 。
可以证明无法创建更长的等值子数组。
```

**示例 2：**

```
输入：nums = [1,1,2,2,1,1], k = 2
输出：4
解释：最优的方案是删除下标 2 和下标 3 的元素。 
删除后，nums 等于 [1, 1, 1, 1] 。 
数组自身就是等值子数组，长度等于 4 。 
可以证明无法创建更长的等值子数组。
```

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= nums.length`
- `0 <= k <= nums.length`

## English Statement

You are given a **0-indexed** integer array `nums` and an integer `k`.

A subarray is called **equal** if all of its elements are equal. Note that the empty subarray is an **equal** subarray.

Return *the length of the **longest** possible equal subarray after deleting **at most*** `k` *elements from* `nums`.

A **subarray** is a contiguous, possibly empty sequence of elements within an array.

**Example 1:**

```
Input: nums = [1,3,2,3,1,3], k = 3
Output: 3
Explanation: It's optimal to delete the elements at index 2 and index 4.
After deleting them, nums becomes equal to [1, 3, 3, 3].
The longest equal subarray starts at i = 1 and ends at j = 3 with length equal to 3.
It can be proven that no longer equal subarrays can be created.
```

**Example 2:**

```
Input: nums = [1,1,2,2,1,1], k = 2
Output: 4
Explanation: It's optimal to delete the elements at index 2 and index 3.
After deleting them, nums becomes equal to [1, 1, 1, 1].
The array itself is an equal subarray, so the answer is 4.
It can be proven that no longer equal subarrays can be created.
```

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= nums.length`
- `0 <= k <= nums.length`

## Hints

- For each number `x` in `nums`, create a sorted list `indicesx` of all indices `i` such that `nums[i] == x`.
- On every `indicesx`, execute a sliding window technique.
- For each `indicesx`, find `i, j` such that `(indicesx[j] - indicesx[i]) - (j - i) <= k` and `j - i + 1` is maximized.
- The answer would be the maximum of `j - i + 1` for all `indicesx`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def longestEqualSubarray(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int longestEqualSubarray(vector<int>& nums, int k) {
        
    }
};
```
