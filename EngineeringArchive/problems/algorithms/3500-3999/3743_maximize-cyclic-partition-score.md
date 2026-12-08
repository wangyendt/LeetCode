---
id: "3743"
slug: "maximize-cyclic-partition-score"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","dynamic-programming"]
ac_rate: 31.445868945868945
likes: 12
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximize-cyclic-partition-score/"
leetcode_com_url: "https://leetcode.com/problems/maximize-cyclic-partition-score/"
---

# 3743. 循环划分的最大得分 / Maximize Cyclic Partition Score

## 中文题目

给你一个 **循环** 数组 `nums` 和一个整数 `k`。

将 `nums` **划分** 为 **最多** `k` 个子数组。由于 `nums` 是循环数组，这些子数组可以从数组末尾环绕回起点。

子数组的 **范围** 定义为其 **最大值** 与 **最小值** 的差值。划分的 **得分** 是所有子数组范围的总和。

返回所有循环划分方案中可能获得的 **最大得分** 。

**子数组** 是数组中的一个连续非空的元素序列。

**示例 1：**

**输入：** nums = \[1,2,3,3\], k = 2

**输出：** 3

**解释：**

- 将 `nums` 划分为 `[2, 3]` 和 `[3, 1]`（环绕）。
- `[2, 3]` 的范围是 `max(2, 3) - min(2, 3) = 3 - 2 = 1`。
- `[3, 1]` 的范围是 `max(3, 1) - min(3, 1) = 3 - 1 = 2`。
- 总得分为 `1 + 2 = 3`。

**示例 2：**

**输入：** nums = \[1,2,3,3\], k = 1

**输出：** 2

**解释：**

- 将 `nums` 划分为 `[1, 2, 3, 3]`。
- `[1, 2, 3, 3]` 的范围是 `max(1, 2, 3, 3) - min(1, 2, 3, 3) = 3 - 1 = 2`。
- 总得分为 `2`。

**示例 3：**

**输入：** nums = \[1,2,3,3\], k = 4

**输出：** 3

**解释：**

与示例 1 相同，将 `nums` 划分为 `[2, 3]` 和 `[3, 1]`。注意，可以将 `nums` 划分为少于 `k` 个子数组。

**提示：**

- `1 <= nums.length <= 1000`
- `1 <= nums[i] <= 109`
- `1 <= k <= nums.length`

## English Statement

You are given a **cyclic** array `nums` and an integer `k`.

**Partition** `nums` into **at most** `k` subarrays. As `nums` is cyclic, these subarrays may wrap around from the end of the array back to the beginning.

The **range** of a subarray is the difference between its **maximum** and **minimum** values. The **score** of a partition is the sum of subarray **ranges**.

Return the **maximum** possible **score** among all cyclic partitions.

**Example 1:**

**Input:** nums = \[1,2,3,3\], k = 2

**Output:** 3

**Explanation:**

- Partition `nums` into `[2, 3]` and `[3, 1]` (wrapped around).
- The range of `[2, 3]` is `max(2, 3) - min(2, 3) = 3 - 2 = 1`.
- The range of `[3, 1]` is `max(3, 1) - min(3, 1) = 3 - 1 = 2`.
- The score is `1 + 2 = 3`.

**Example 2:**

**Input:** nums = \[1,2,3,3\], k = 1

**Output:** 2

**Explanation:**

- Partition `nums` into `[1, 2, 3, 3]`.
- The range of `[1, 2, 3, 3]` is `max(1, 2, 3, 3) - min(1, 2, 3, 3) = 3 - 1 = 2`.
- The score is 2.

**Example 3:**

**Input:** nums = \[1,2,3,3\], k = 4

**Output:** 3

**Explanation:**

Identical to Example 1, we partition `nums` into `[2, 3]` and `[3, 1]`. Note that `nums` may be partitioned into fewer than `k` subarrays.

**Constraints:**

- `1 <= nums.length <= 1000`
- `1 <= nums[i] <= 109`
- `1 <= k <= nums.length`

## Hints

- Use dynamic programming on the number of extreme picks: allow up to `2 * k` picks (each partition can supply a + and a -), so the problem becomes choosing which elements are + or -.
- Model a partition by its max (+`nums[i]`) and min (-`nums[i]`) contributions; selecting an element as a max adds +`nums[i]`, and selecting it as a min adds -`nums[i]`.
- Use a DP state `(picks, balance)` where `picks` is the total number of + and - chosen so far (<= `2 * k`), and `balance` represents the difference between the counts of + and - currently; at each `i`, you conceptually take +, take -, or skip.
- Handle cyclicity by limiting `balance` to the range `[0, 2]`. You can show that such a balance is always achievable.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maximumScore(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maximumScore(vector<int>& nums, int k) {
        
    }
};
```
