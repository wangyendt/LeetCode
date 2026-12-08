---
id: "3795"
slug: "minimum-subarray-length-with-distinct-sum-at-least-k"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","sliding-window"]
ac_rate: 36.55335002037371
likes: 27
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-subarray-length-with-distinct-sum-at-least-k/"
leetcode_com_url: "https://leetcode.com/problems/minimum-subarray-length-with-distinct-sum-at-least-k/"
---

# 3795. 不同元素和至少为 K 的最短子数组长度 / Minimum Subarray Length With Distinct Sum At Least K

## 中文题目

给你一个整数数组 `nums` 和一个整数 `k`。

返回一个 **子数组** 的 **最小** 长度，使得该子数组中出现的 **不同** 值之和（每个值只计算一次）**至少** 为 `k`。如果不存在这样的子数组，则返回 -1。

**子数组** 是数组中一个连续的 **非空** 元素序列。

**示例 1：**

**输入：** nums = \[2,2,3,1\], k = 4

**输出：** 2

**解释：**

子数组 `[2, 3]` 具有不同的元素 `{2, 3}`，它们的和为 `2 + 3 = 5`，这至少为 `k = 4`。因此，答案是 2。

**示例 2：**

**输入：** nums = \[3,2,3,4\], k = 5

**输出：** 2

**解释：**

子数组 `[3, 2]` 具有不同的元素 `{3, 2}`，它们的和为 `3 + 2 = 5`，这至少为 `k = 5`。因此，答案是 2。

**示例 3：**

**输入：** nums = \[5,5,4\], k = 5

**输出：** 1

**解释：**

子数组 `[5]` 具有不同的元素 `{5}`，它们的和为 `5`，这 至少 为 `k = 5`。因此，答案是 1。

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 105`
- `1 <= k <= 109`

## English Statement

You are given an integer array `nums` and an integer `k`.

Return the **minimum** length of a **subarray** whose sum of the **distinct** values present in that subarray (each value counted once) is **at least** `k`. If no such subarray exists, return -1.

**Example 1:**

**Input:** nums = \[2,2,3,1\], k = 4

**Output:** 2

**Explanation:**

The subarray `[2, 3]` has distinct elements `{2, 3}` whose sum is `2 + 3 = 5`, which is ​​​​​​​at least `k = 4`. Thus, the answer is 2.

**Example 2:**

**Input:** nums = \[3,2,3,4\], k = 5

**Output:** 2

**Explanation:**

The subarray `[3, 2]` has distinct elements `{3, 2}` whose sum is `3 + 2 = 5`, which is ​​​​​​​at least `k = 5`. Thus, the answer is 2.

**Example 3:**

**Input:** nums = \[5,5,4\], k = 5

**Output:** 1

**Explanation:**

The subarray `[5]` has distinct elements `{5}` whose sum is `5`, which is at least `k = 5`. Thus, the answer is 1.

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 105`
- `1 <= k <= 109`

## Hints

- Use a two-pointer sliding window that expands the right end until the window's sum of values that occur exactly once reaches at least `k`.
- When that happens, greedily advance the left pointer to shrink the window as much as possible while keeping the unique-sum `>= k`, updating the minimum length.
- Maintain a frequency counter to update the unique-sum when an element's count flips between unique and non-unique

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minLength(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minLength(vector<int>& nums, int k) {
        
    }
};
```
