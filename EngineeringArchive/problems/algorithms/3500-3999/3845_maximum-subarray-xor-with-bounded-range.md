---
id: "3845"
slug: "maximum-subarray-xor-with-bounded-range"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","trie","queue","array","prefix-sum","sliding-window","monotonic-queue"]
ac_rate: 52.62063227953411
likes: 8
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-subarray-xor-with-bounded-range/"
leetcode_com_url: "https://leetcode.com/problems/maximum-subarray-xor-with-bounded-range/"
---

# 3845. 最大子数组异或值 / Maximum Subarray XOR with Bounded Range

## 中文题目

给你一个非负整数数组 `nums` 和一个整数 `k`。

你需要选择 `nums` 的一个 **子数组**，使得该子数组中元素的 **最大值** 与 **最小值** 之间的差值不超过 `k`。这个子数组的 **值** 定义为子数组中所有元素按位异或（XOR）的结果。

返回一个整数，表示所选子数组可能获得的 **最大值** 。

**子数组** 是数组中任意连续、**非空** 的元素序列。

**示例 1：**

**输入：** nums = \[5,4,5,6\], k = 2

**输出：** 7

**解释：**

- 选择子数组 `[5, 4, 5, 6]`。
- 该子数组中最大值与最小值的差为 `6 - 4 = 2 <= k`。
- 该子数组的值为 `4 XOR 5 XOR 6 = 7`。

**示例 2：**

**输入：** nums = \[5,4,5,6\], k = 1

**输出：** 6

**解释：**

- 选择子数组 `[5, 4, 5, 6]`。
- 该子数组中最大值与最小值的差为 `6 - 6 = 0 <= k`。
- 该子数组的值为 6。

**提示：**

- `1 <= nums.length <= 4 * 104`
- `0 <= nums[i] < 215`
- `0 <= k < 215`

## English Statement

You are given a non-negative integer array `nums` and an integer `k`.

You must select a **subarray** of `nums` such that the **difference** between its **maximum** and **minimum** elements is at most `k`. The **value** of this subarray is the bitwise XOR of all elements in the subarray.

Return an integer denoting the **maximum** possible **value** of the selected subarray.

**Example 1:**

**Input:** nums = \[5,4,5,6\], k = 2

**Output:** 7

**Explanation:**

- Select the subarray `[5, 4, 5, 6]`.
- The difference between its maximum and minimum elements is `6 - 4 = 2 <= k`.
- The value is `4 XOR 5 XOR 6 = 7`.

**Example 2:**

**Input:** nums = \[5,4,5,6\], k = 1

**Output:** 6

**Explanation:**

- Select the subarray `[5, 4, 5, 6]`.
- The difference between its maximum and minimum elements is `6 - 6 = 0 <= k`.
- The value is 6.

**Constraints:**

- `1 <= nums.length <= 4 * 104`
- `0 <= nums[i] < 215`
- `0 <= k < 215`

## Hints

- Maintain an active window such that the difference between its maximum and minimum is at most `k`
- For all valid subarray-start indices `i`, insert their prefix xors `pref[i]` into a trie (use `pref[0] = 0`, `pref[i + 1] = pref[i] ^ nums[i]`); keep counts per node to support deletions as `L` moves
- For each right index `r`, query the trie with `pref[r + 1]` to get the maximum `pref[r + 1] ^ pref[l]` for `l in [L, r]`

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxXor(self, nums: list[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxXor(vector<int>& nums, int k) {
        
    }
};
```
