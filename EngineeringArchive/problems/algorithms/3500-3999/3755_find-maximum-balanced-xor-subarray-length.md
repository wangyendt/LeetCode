---
id: "3755"
slug: "find-maximum-balanced-xor-subarray-length"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","array","hash-table","prefix-sum"]
ac_rate: 52.58015687353791
likes: 16
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-maximum-balanced-xor-subarray-length/"
leetcode_com_url: "https://leetcode.com/problems/find-maximum-balanced-xor-subarray-length/"
---

# 3755. 最大平衡异或子数组的长度 / Find Maximum Balanced XOR Subarray Length

## 中文题目

给你一个整数数组 `nums`，返回同时满足以下两个条件的 **最长子数组**的**长度** ：

1. 子数组的按位异或（XOR）为 0。
2. 子数组包含的 **偶数** 和 **奇数** 数量相等。

如果不存在这样的子数组，则返回 0。

**子数组** 是数组中的一个连续、**非空** 元素序列。

**示例 1：**

**输入：** nums = \[3,1,3,2,0\]

**输出：** 4

**解释：**

子数组 `[1, 3, 2, 0]` 的按位异或为 `1 XOR 3 XOR 2 XOR 0 = 0`，且包含 2 个偶数和 2 个奇数。

**示例 2：**

**输入：** nums = \[3,2,8,5,4,14,9,15\]

**输出：** 8

**解释：**

整个数组的按位异或为 `0`，且包含 4 个偶数和 4 个奇数。

**示例 3：**

**输入：** nums = \[0\]

**输出：** 0

**解释：**

没有非空子数组同时满足两个条件。

**提示：**

- `1 <= nums.length <= 105`
- `0 <= nums[i] <= 109`

## English Statement

Given an integer array `nums`, return the **length** of the **longest subarray** that has a bitwise XOR of zero and contains an **equal** number of **even** and **odd** numbers. If no such subarray exists, return 0.

**Example 1:**

**Input:** nums = \[3,1,3,2,0\]

**Output:** 4

**Explanation:**

The subarray `[1, 3, 2, 0]` has bitwise XOR `1 XOR 3 XOR 2 XOR 0 = 0` and contains 2 even and 2 odd numbers.

**Example 2:**

**Input:** nums = \[3,2,8,5,4,14,9,15\]

**Output:** 8

**Explanation:**

The whole array has bitwise XOR `0` and contains 4 even and 4 odd numbers.

**Example 3:**

**Input:** nums = \[0\]

**Output:** 0

**Explanation:**

No non-empty subarray satisfies both conditions.

**Constraints:**

- `1 <= nums.length <= 105`
- `0 <= nums[i] <= 109`

## Hints

- In one pass maintain prefix `pxor` and prefix `diff` = (#evens − #odds) and record in a hash‑map the earliest index where each state (`pxor,diff`) occurs.
- At each index, if the current state (`pxor,diff`) is already in the map, update the max length as the current index minus the recorded index.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxBalancedSubarray(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxBalancedSubarray(vector<int>& nums) {
        
    }
};
```
