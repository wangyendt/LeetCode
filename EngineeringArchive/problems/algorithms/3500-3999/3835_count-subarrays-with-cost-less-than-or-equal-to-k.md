---
id: "3835"
slug: "count-subarrays-with-cost-less-than-or-equal-to-k"
difficulty: "Medium"
category: "Algorithms"
tags: ["queue","array","monotonic-queue"]
ac_rate: 54.23799582463466
likes: 10
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-subarrays-with-cost-less-than-or-equal-to-k/"
leetcode_com_url: "https://leetcode.com/problems/count-subarrays-with-cost-less-than-or-equal-to-k/"
---

# 3835. 开销小于等于 K 的子数组数目 / Count Subarrays With Cost Less Than or Equal to K

## 中文题目

给你一个整数数组 `nums`，和一个整数 `k`。

对于任意子数组 `nums[l..r]`，其 **开销** 定义为：

`cost = (max(nums[l..r]) - min(nums[l..r])) * (r - l + 1)`。

返回一个整数，表示 `nums` 中开销 **小于或等于** `k` 的子数组数量。

**子数组** 是数组中连续的 **非空** 元素序列。

**示例 1:**

**输入：** nums = \[1,3,2\], k = 4

**输出：** 5

**解释：**

考虑 `nums` 的所有子数组：

- `nums[0..0]`: `cost = (1 - 1) * 1 = 0`
- `nums[0..1]`: `cost = (3 - 1) * 2 = 4`
- `nums[0..2]`: `cost = (3 - 1) * 3 = 6`
- `nums[1..1]`: `cost = (3 - 3) * 1 = 0`
- `nums[1..2]`: `cost = (3 - 2) * 2 = 2`
- `nums[2..2]`: `cost = (2 - 2) * 1 = 0`

共有 5 个子数组的开销小于或等于 4。

**示例 2:**

**输入：** nums = \[5,5,5,5\], k = 0

**输出：** 10

**解释：**

对于 `nums` 的任何子数组，最大值和最小值都相同，因此开销始终为 0。

因此，`nums` 的每个子数组的开销都小于或等于 0。

对于长度为 4 的数组，子数组的总数为 `(4 * 5) / 2 = 10`。

**示例 3:**

**输入：** nums = \[1,2,3\], k = 0

**输出：** 3

**解释：**

`nums` 中开销为 0 的子数组仅包含单元素子数组，共有 3 个。

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`
- `0 <= k <= 1015`

## English Statement

You are given an integer array `nums`, and an integer `k`.

For any subarray `nums[l..r]`, define its **cost** as:

`cost = (max(nums[l..r]) - min(nums[l..r])) * (r - l + 1)`.

Return an integer denoting the number of subarrays of `nums` whose cost is **less than or equal** to `k`.

**Example 1:**

**Input:** nums = \[1,3,2\], k = 4

**Output:** 5

**Explanation:**

We consider all subarrays of `nums`:

- `nums[0..0]`: `cost = (1 - 1) * 1 = 0`
- `nums[0..1]`: `cost = (3 - 1) * 2 = 4`
- `nums[0..2]`: `cost = (3 - 1) * 3 = 6`
- `nums[1..1]`: `cost = (3 - 3) * 1 = 0`
- `nums[1..2]`: `cost = (3 - 2) * 2 = 2`
- `nums[2..2]`: `cost = (2 - 2) * 1 = 0`

There are 5 subarrays whose cost is less than or equal to 4.

**Example 2:**

**Input:** nums = \[5,5,5,5\], k = 0

**Output:** 10

**Explanation:**

For any subarray of `nums`, the maximum and minimum values are the same, so the cost is always 0.

As a result, every subarray of `nums` has cost less than or equal to 0.

For an array of length 4, the total number of subarrays is `(4 * 5) / 2 = 10`.

**Example 3:**

**Input:** nums = \[1,2,3\], k = 0

**Output:** 3

**Explanation:**

The only subarrays of `nums` with cost 0 are the single-element subarrays, and there are 3 of them.

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`
- `0 <= k <= 1015`

## Hints

- Use sliding window.
- A monotonic deque is useful for maintaining the maximum or minimum in `O(1)` time per operation.
- When the current window's cost exceeds `k`, move the left boundary forward until the window becomes valid again. Count all subarrays ending at the current right boundary.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countSubarrays(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long countSubarrays(vector<int>& nums, long long k) {
        
    }
};
```
