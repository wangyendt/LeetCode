---
id: "2765"
slug: "longest-alternating-subarray"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","enumeration"]
ac_rate: 49.84499191979156
likes: 69
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/longest-alternating-subarray/"
leetcode_com_url: "https://leetcode.com/problems/longest-alternating-subarray/"
---

# 2765. 最长交替子数组 / Longest Alternating Subarray

## 中文题目

给你一个下标从 **0** 开始的整数数组 `nums` 。如果 `nums` 中长度为 `m` 的子数组 `s` 满足以下条件，我们称它是一个 **交替子数组** ：

- `m` 大于 `1` 。
- `s1 = s0 + 1` 。
- 下标从 **0** 开始的子数组 `s` 与数组 `[s0, s1, s0, s1,...,s(m-1) % 2]` 一样。也就是说，`s1 - s0 = 1` ，`s2 - s1 = -1` ，`s3 - s2 = 1` ，`s4 - s3 = -1` ，以此类推，直到 `s[m - 1] - s[m - 2] = (-1)m` 。

请你返回 `nums` 中所有 **交替** 子数组中，最长的长度，如果不存在交替子数组，请你返回 `-1` 。

子数组是一个数组中一段连续 **非空** 的元素序列。

**示例 1：**

**输入：**nums = \[2,3,4,3,4\]

**输出：**4

**解释：**交替子数组有 `[2,3]`，`[3,4]`，`[3,4,3]` 和 `[3,4,3,4]`。最长的子数组为 `[3,4,3,4]`，长度为 4。

**示例 2：**

**输入：**nums = \[4,5,6\]

**输出：**2

**解释：**`[4,5]` 和 `[5,6]` 是仅有的两个交替子数组。它们长度都为 2 。

**提示：**

- `2 <= nums.length <= 100`
- `1 <= nums[i] <= 104`

## English Statement

You are given a **0-indexed** integer array `nums`. A subarray `s` of length `m` is called **alternating** if:

- `m` is greater than `1`.
- `s1 = s0 + 1`.
- The **0-indexed** subarray `s` looks like `[s0, s1, s0, s1,...,s(m-1) % 2]`. In other words, `s1 - s0 = 1`, `s2 - s1 = -1`, `s3 - s2 = 1`, `s4 - s3 = -1`, and so on up to `s[m - 1] - s[m - 2] = (-1)m`.

Return *the maximum length of all **alternating** subarrays present in* `nums` *or* `-1` *if no such subarray exists**.*

A subarray is a contiguous **non-empty** sequence of elements within an array.

**Example 1:**

**Input:** nums = \[2,3,4,3,4\]

**Output:** 4

**Explanation:**

The alternating subarrays are `[2, 3]`, `[3,4]`, `[3,4,3]`, and `[3,4,3,4]`. The longest of these is `[3,4,3,4]`, which is of length 4.

**Example 2:**

**Input:** nums = \[4,5,6\]

**Output:** 2

**Explanation:**

`[4,5]` and `[5,6]` are the only two alternating subarrays. They are both of length 2.

**Constraints:**

- `2 <= nums.length <= 100`
- `1 <= nums[i] <= 104`

## Hints

- As the constraints are low, you can check each subarray for the given condition.

## Similar Questions

- [最长湍流子数组](https://leetcode.cn/problems/longest-turbulent-subarray/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def alternatingSubarray(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int alternatingSubarray(vector<int>& nums) {
        
    }
};
```
