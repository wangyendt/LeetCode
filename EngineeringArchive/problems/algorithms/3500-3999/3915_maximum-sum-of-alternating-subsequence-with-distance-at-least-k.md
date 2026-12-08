---
id: "3915"
slug: "maximum-sum-of-alternating-subsequence-with-distance-at-least-k"
difficulty: "Hard"
category: "Algorithms"
tags: ["segment-tree","array","dynamic-programming"]
ac_rate: 52.18446601941748
likes: 0
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-sum-of-alternating-subsequence-with-distance-at-least-k/"
leetcode_com_url: "https://leetcode.com/problems/maximum-sum-of-alternating-subsequence-with-distance-at-least-k/"
---

# 3915. 距离至少为 K 的交替子序列的最大和 / Maximum Sum of Alternating Subsequence With Distance at Least K

## 中文题目

给你一个长度为 `n` 的整数数组 `nums` 和一个整数 `k`。

选择一个下标满足 `0 <= i1 < i2 < ... < im < n` 的 **子序列**，并满足：

- 对于每个 `1 <= t < m`，都有 `it+1 - it >= k`。
- 所选的值构成一个 **严格交替** 序列。换句话说，满足以下两种形式之一：

  - `nums[i1] < nums[i2] > nums[i3] < ...`，或
  - `nums[i1] > nums[i2] < nums[i3] > ...`

长度为 1 的 **子序列** 也被认为符合 **严格交替** 。一个 **有效** 子序列的得分为其所选元素值的 **总和**。

返回一个整数，表示有效子序列可能取得的 **最大****得分**。  
   
 **子序列** 是指通过删除原数组中的某些元素或不删除任何元素，并且不改变剩余元素相对顺序后得到的数组。

**示例 1：**

**输入：** nums = \[5,4,2\], k = 2

**输出：** 7

**解释：**

一种最优选择是下标 `[0, 2]`，对应的值为 `[5, 2]`。

- 距离条件成立，因为 `2 - 0 = 2 >= k`。
- 这些值严格交替，因为 `5 > 2`。

得分为 `5 + 2 = 7`。

**示例 2：**

**输入：** nums = \[3,5,4,2,4\], k = 1

**输出：** 14

**解释：**

一种最优选择是下标 `[0, 1, 3, 4]`，对应的值为 `[3, 5, 2, 4]`。

- 距离条件成立，因为任意两个相邻选中下标之差都至少为 `k = 1`。
- 这些值严格交替，因为 `3 < 5 > 2 < 4`。

得分为 `3 + 5 + 2 + 4 = 14`。

**示例 3：**

**输入：** nums = \[5\], k = 1

**输出：** 5

**解释：**

唯一的有效子序列是 `[5]`。长度为 1 的子序列始终是严格交替的，因此得分为 5。

**提示：**

- `1 <= n == nums.length <= 105`
- `1 <= nums[i] <= 105`
- `1 <= k <= n`

## English Statement

You are given an integer array `nums` of length `n` and an integer `k`.

Pick a **subsequence** with indices `0 <= i1 < i2 < ... < im < n` such that:

- For every `1 <= t < m`, `it+1 - it >= k`.
- The selected values form a **strictly alternating** sequence. In other words, either:

  - `nums[i1] < nums[i2] > nums[i3] < ...`, or
  - `nums[i1] > nums[i2] < nums[i3] > ...`

A **subsequence** of length 1 is also considered **strictly** alternating. The score of a **valid** subsequence is the **sum** of its selected values.

Return an integer denoting the **maximum** possible **score** of a valid subsequence.

**Example 1:**

**Input:** nums = \[5,4,2\], k = 2

**Output:** 7

**Explanation:**

An optimal choice is indices `[0, 2]`, which gives values `[5, 2]`.

- The distance condition holds because `2 - 0 = 2 >= k`.
- The values are strictly alternating because `5 > 2`.

The score is `5 + 2 = 7`.

**Example 2:**

**Input:** nums = \[3,5,4,2,4\], k = 1

**Output:** 14

**Explanation:**

An optimal choice is indices `[0, 1, 3, 4]`, which gives values `[3, 5, 2, 4]`.

- The distance condition holds because each pair of consecutive chosen indices differs by at least `k = 1`.
- The values are strictly alternating since `3 < 5 > 2 < 4`.

The score is `3 + 5 + 2 + 4 = 14`.

**Example 3:**

**Input:** nums = \[5\], k = 1

**Output:** 5

**Explanation:**

The only valid subsequence is `[5]`. A subsequence with 1 element is always strictly alternating, so the score is 5.

**Constraints:**

- `1 <= n == nums.length <= 105`
- `1 <= nums[i] <= 105`
- `1 <= k <= n`

## Hints

- Use dynamic programming
- Let `dp[i][val][0/1]` represent the maximum score using the first `i` values, where the last selected value is `val` and `0/1` indicates the alternating relation of the last two selected values
- Use a segment tree to query values greater than or less than `val` during the DP transitions

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxAlternatingSum(self, nums: list[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maxAlternatingSum(vector<int>& nums, int k) {
        
    }
};
```
