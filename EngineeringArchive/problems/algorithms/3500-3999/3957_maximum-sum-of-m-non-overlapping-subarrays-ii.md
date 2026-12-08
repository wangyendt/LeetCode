---
id: "3957"
slug: "maximum-sum-of-m-non-overlapping-subarrays-ii"
difficulty: "Hard"
category: "Algorithms"
tags: ["queue","array","binary-search","dynamic-programming","prefix-sum","sliding-window","monotonic-queue"]
ac_rate: 38.7584767866458
likes: 0
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-sum-of-m-non-overlapping-subarrays-ii/"
leetcode_com_url: "https://leetcode.com/problems/maximum-sum-of-m-non-overlapping-subarrays-ii/"
---

# 3957. M 个非重叠子数组最大和 II / Maximum Sum of M Non-Overlapping Subarrays II

## 中文题目

给你一个长度为 `n` 的整数数组 `nums`，以及三个整数 `m`、`l` 和 `r`。

你的任务是从 `nums` 中选择 **至少** 一个且 **至多** `m` 个 **互不重叠的子数组**，并满足：

- 每个被选择的 **子数组** 的长度都在 `[l, r]` 范围内（包含两端）。
- 所有被选择 **子数组** 的总和 **最大** 。

返回你能够取得的 **最大** 总和。

**子数组** 是数组中一个连续的 **非空** 元素序列。

**示例 1：**

**输入：** nums = \[4,1,-5,2\], m = 2, l = 1, r = 3

**输出：** 7

**解释：**

一种最优策略是：

- 选择子数组 `[4, 1]`，其和为 `4 + 1 = 5`；再选择子数组 `[2]`，其和为 2。两个子数组的长度都在 `[l, r]` 范围内。
- 这些子数组的总和为 `5 + 2 = 7`，这是在至多 `m = 2` 个子数组下能够取得的最大总和。

**示例 2：**

**输入：** nums = \[1,0,3,4\], m = 2, l = 1, r = 2

**输出：** 8

**解释：**

一种最优策略是：

- 选择子数组 `[1]`，其和为 `1`；再选择子数组 `[3, 4]`，其和为 `3 + 4 = 7`。两个子数组的长度都在 `[l, r]` 范围内。
- 这些子数组的总和为 `1 + 7 = 8`，这是在至多 `m = 2` 个子数组下能够取得的最大总和。

**示例 3：**

**输入：** nums = \[-1,7,-4\], m = 1, l = 2, r = 3

**输出：** 6

**解释：**

- 选择 `nums` 中的子数组 `[-1, 7]`，其长度在 `[l, r]` 范围内。
- 该子数组的总和为 `-1 + 7 = 6`，这是在至多 `m = 1` 个子数组下能够取得的最大总和。

**示例 4：**

**输入：** nums = \[-3,-4,-1\], m = 2, l = 1, r = 2

**输出：** -1

**解释：**

- `nums` 的所有子数组和均为负数。最优策略是选择子数组 `[-1]`，它的长度在 `[l, r]` 范围内。
- 该子数组的总和为 -1，这是在至多 `m = 2` 个子数组下能够取得的最大总和。

**提示：**

- `1 <= n == nums.length <= 105`
- `-105 <= nums[i] <= 105`
- `1 <= m <= n`
- `1 <= l <= r <= n`

## English Statement

You are given an integer array `nums` of length `n`, and three integers `m`, `l`, and `r`.

Your task is to select **at least** one and **at most** `m` **non-overlapping subarrays** from `nums` such that:

- Each selected **subarray** has a length between `[l, r]` (inclusive).
- The total sum of all selected **subarrays** is **maximized**.

Return the **maximum** total sum you can achieve.

**Example 1:**

**Input:** nums = \[4,1,-5,2\], m = 2, l = 1, r = 3

**Output:** 7

**Explanation:**

One optimal strategy is to:

- Select the subarray `[4, 1]` with sum `4 + 1 = 5` and the subarray `[2]` with sum 2. Both subarrays have length between `[l, r]`.
- The total sum of these subarrays is `5 + 2 = 7`, which is the maximum achievable sum with at most `m = 2` subarrays.

**Example 2:**

**Input:** nums = \[1,0,3,4\], m = 2, l = 1, r = 2

**Output:** 8

**Explanation:**

One optimal strategy is to:

- Select the subarray `[1]` with sum `1` and the subarray `[3, 4]` with sum `3 + 4 = 7`. Both subarrays have length between `[l, r]`.
- The total sum of these subarrays is `1 + 7 = 8`, which is the maximum achievable sum with at most `m = 2` subarrays.

**Example 3:**

**Input:** nums = \[-1,7,-4\], m = 1, l = 2, r = 3

**Output:** 6

**Explanation:**

- Select the subarray `[-1, 7]` from `nums` which has length between `[l, r]`.
- The total sum of this subarray is `-1 + 7 = 6`, which is the maximum achievable sum with at most `m = 1` subarray.

**Example 4:**

**Input:** nums = \[-3,-4,-1\], m = 2, l = 1, r = 2

**Output:** -1

**Explanation:**

- All subarrays of `nums` have negative sums. The optimal strategy is to select the subarray `[-1]`, which has length between `[l, r]`.
- The total sum of this subarray is -1, which is the maximum achievable sum with at most `m = 2` subarrays.

**Constraints:**

- `1 <= n == nums.length <= 105`
- `-105 <= nums[i] <= 105​​​​​​​`
- `1 <= m <= n`
- `1 <= l <= r <= n`

## Hints

- WQS Binary Search
- Instead of directly limiting the number of selected subarrays, assign a penalty `x` for choosing each subarray.
- For a fixed penalty `x`, maximize the adjusted value `sum - x * count`, while also tracking how many subarrays are chosen.
- For each fixed penalty, use a deque to optimize transitions over previous split points whose distance is between `l` and `r`.
- As `x` increases, the optimal number of selected subarrays decreases, so binary search the penalty.
- Convert the adjusted answer back by adding `x * m`.

## Similar Questions

- [M 个非重叠子数组最大和 I](https://leetcode.cn/problems/maximum-sum-of-m-non-overlapping-subarrays-i/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def maximumSum(self, nums: list[int], m: int, l: int, r: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maximumSum(vector<int>& nums, int m, int l, int r) {
        
    }
};
```
