---
id: "3691"
slug: "maximum-total-subarray-value-ii"
difficulty: "Hard"
category: "Algorithms"
tags: ["greedy","segment-tree","array","heap-priority-queue"]
ac_rate: 51.69234821546161
likes: 39
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-total-subarray-value-ii/"
leetcode_com_url: "https://leetcode.com/problems/maximum-total-subarray-value-ii/"
---

# 3691. 最大子数组总值 II / Maximum Total Subarray Value II

## 中文题目

给你一个长度为 `n` 的整数数组 `nums` 和一个整数 `k`。

你必须从 `nums` 中选择 **恰好** `k` 个 **不同** 的 子数组 `nums[l..r]`。子数组可以重叠，但同一个子数组（相同的 `l` 和 `r`）**不能** 被选择超过一次。

子数组 `nums[l..r]` 的 **值** 定义为：`max(nums[l..r]) - min(nums[l..r])`。

**总值** 是所有被选子数组的 **值** 之和。

返回你能实现的 **最大** 可能总值。

**子数组** 是数组中连续的 **非空** 元素序列。

**示例 1:**

**输入:** nums = \[1,3,2\], k = 2

**输出:** 4

**解释:**

一种最优的方法是：

- 选择 `nums[0..1] = [1, 3]`。最大值为 3，最小值为 1，得到的值为 `3 - 1 = 2`。
- 选择 `nums[0..2] = [1, 3, 2]`。最大值仍为 3，最小值仍为 1，所以值也是 `3 - 1 = 2`。

将它们相加得到 `2 + 2 = 4`。

**示例 2:**

**输入:** nums = \[4,2,5,1\], k = 3

**输出:** 12

**解释:**

一种最优的方法是：

- 选择 `nums[0..3] = [4, 2, 5, 1]`。最大值为 5，最小值为 1，得到的值为 `5 - 1 = 4`。
- 选择 `nums[1..3] = [2, 5, 1]`。最大值为 5，最小值为 1，所以值也是 `4`。
- 选择 `nums[2..3] = [5, 1]`。最大值为 5，最小值为 1，所以值同样是 `4`。

将它们相加得到 `4 + 4 + 4 = 12`。

**提示:**

- `1 <= n == nums.length <= 5 * 104`
- `0 <= nums[i] <= 109`
- `1 <= k <= min(105, n * (n + 1) / 2)`

## English Statement

You are given an integer array `nums` of length `n` and an integer `k`.

You must select **exactly** `k` **distinct** subarrays `nums[l..r]` of `nums`. Subarrays may overlap, but the exact same subarray (same `l` and `r`) **cannot** be chosen more than once.

The **value** of a subarray `nums[l..r]` is defined as: `max(nums[l..r]) - min(nums[l..r])`.

The **total value** is the sum of the **values** of all chosen subarrays.

Return the **maximum** possible total value you can achieve.

**Example 1:**

**Input:** nums = \[1,3,2\], k = 2

**Output:** 4

**Explanation:**

One optimal approach is:

- Choose `nums[0..1] = [1, 3]`. The maximum is 3 and the minimum is 1, giving a value of `3 - 1 = 2`.
- Choose `nums[0..2] = [1, 3, 2]`. The maximum is still 3 and the minimum is still 1, so the value is also `3 - 1 = 2`.

Adding these gives `2 + 2 = 4`.

**Example 2:**

**Input:** nums = \[4,2,5,1\], k = 3

**Output:** 12

**Explanation:**

One optimal approach is:

- Choose `nums[0..3] = [4, 2, 5, 1]`. The maximum is 5 and the minimum is 1, giving a value of `5 - 1 = 4`.
- Choose `nums[1..3] = [2, 5, 1]`. The maximum is 5 and the minimum is 1, so the value is also `4`.
- Choose `nums[2..3] = [5, 1]`. The maximum is 5 and the minimum is 1, so the value is again `4`.

Adding these gives `4 + 4 + 4 = 12`.

**Constraints:**

- `1 <= n == nums.length <= 5 * 10​​​​​​​4`
- `0 <= nums[i] <= 109`
- `1 <= k <= min(105, n * (n + 1) / 2)`

## Hints

- For fixed `l`, the sequence `v(l,r)=max(nums[l..r])−min(nums[l..r])` is non-increasing as `r` moves left.
- Build RMQs (sparse tables) for range max/min so each `v(l,r)` is queryable in `O(1)`.
- Use a max-heap with `v(l,n-1)` for all `l`; pop the largest `k` times, and after popping an entry from `(l,r)` push `(l,r-1)` if `r>l`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxTotalValue(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maxTotalValue(vector<int>& nums, int k) {
        
    }
};
```
