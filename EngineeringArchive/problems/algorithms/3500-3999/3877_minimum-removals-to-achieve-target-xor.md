---
id: "3877"
slug: "minimum-removals-to-achieve-target-xor"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","array","dynamic-programming"]
ac_rate: 44.96124031007752
likes: 15
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-removals-to-achieve-target-xor/"
leetcode_com_url: "https://leetcode.com/problems/minimum-removals-to-achieve-target-xor/"
---

# 3877. 达到目标异或值的最少删除次数 / Minimum Removals to Achieve Target XOR

## 中文题目

给你一个整数数组 `nums` 和一个整数 `target`。

你可以从 `nums` 中移除 **任意** 数量的元素（可能为零）。

返回使剩余元素的 **按位异或和** 等于 `target` 所需的 **最小** 移除次数。如果无法达到 `target`，则返回 -1。

空数组的按位异或和为 0。

**示例 1：**

**输入：** nums = \[1,2,3\], target = 2

**输出：** 1

**解释：**

- 移除 `nums[1] = 2` 后剩余 `[nums[0], nums[2]] = [1, 3]`。
- `[1, 3]` 的异或和为 2，等于 `target`。
- 无法在少于 1 次移除的情况下达到异或和 = 2，因此答案为 1。

**示例 2：**

**输入：** nums = \[2,4\], target = 1

**输出：** -1

**解释：**

无法通过移除元素来达到 `target`。因此，答案为 -1。

**示例 3：**

**输入：** nums = \[7\], target = 7

**输出：** 0

**解释：**

所有元素的异或和为 `nums[0] = 7`，等于 `target`。因此，无需移除任何元素。

**提示：**

- `1 <= nums.length <= 40`
- `0 <= nums[i] <= 104`
- `0 <= target <= 104`

## English Statement

You are given an integer array `nums` and an integer `target`.

You may remove **any** number of elements from `nums` (possibly zero).

Return the **minimum** number of removals required so that the **bitwise XOR** of the remaining elements equals `target`. If it is impossible to achieve `target`, return -1.

The bitwise XOR of an empty array is 0.

**Example 1:**

**Input:** nums = \[1,2,3\], target = 2

**Output:** 1

**Explanation:**

- Removing `nums[1] = 2` leaves `[nums[0], nums[2]] = [1, 3]`.
- The XOR of `[1, 3]` is 2, which equals `target`.
- It is not possible to achieve XOR = 2 in less than one removal, therefore the answer is 1.

**Example 2:**

**Input:** nums = \[2,4\], target = 1

**Output:** -1

**Explanation:**

It is impossible to remove elements to achieve `target`. Thus, the answer is -1.

**Example 3:**

**Input:** nums = \[7\], target = 7

**Output:** 0

**Explanation:**

The XOR of all elements is `nums[0] = 7`, which equals `target`. Thus, no removal is needed.

**Constraints:**

- `1 <= nums.length <= 40`
- `0 <= nums[i] <= 104`
- `0 <= target <= 104`

## Hints

- Use meet in the middle or dynamic programming

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minRemovals(self, nums: List[int], target: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minRemovals(vector<int>& nums, int target) {
        
    }
};
```
