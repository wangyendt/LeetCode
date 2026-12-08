---
id: "3599"
slug: "partition-array-to-minimize-xor"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","array","dynamic-programming","prefix-sum"]
ac_rate: 57.23596256684492
likes: 14
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/partition-array-to-minimize-xor/"
leetcode_com_url: "https://leetcode.com/problems/partition-array-to-minimize-xor/"
---

# 3599. 划分数组得到最小 XOR / Partition Array to Minimize XOR

## 中文题目

给你一个整数数组 `nums` 和一个整数 `k`。

你的任务是将 `nums` 分成 `k` 个非空的 **子数组** 。对每个子数组，计算其所有元素的按位 **XOR** 值。

返回这 `k` 个子数组中 **最大 XOR** 的 **最小值** 。

**子数组** 是数组中连续的 **非空** 元素序列。

**示例 1：**

**输入：** nums = \[1,2,3\], k = 2

**输出：** 1

**解释：**

最优划分是 `[1]` 和 `[2, 3]`。

- 第一个子数组的 XOR 是 `1`。
- 第二个子数组的 XOR 是 `2 XOR 3 = 1`。

子数组中最大的 XOR 是 1，是最小可能值。

**示例 2：**

**输入：** nums = \[2,3,3,2\], k = 3

**输出：** 2

**解释：**

最优划分是 `[2]`、`[3, 3]` 和 `[2]`。

- 第一个子数组的 XOR 是 `2`。
- 第二个子数组的 XOR 是 `3 XOR 3 = 0`。
- 第三个子数组的 XOR 是 `2`。

子数组中最大的 XOR 是 2，是最小可能值。

**示例 3：**

**输入：** nums = \[1,1,2,3,1\], k = 2

**输出：** 0

**解释：**

最优划分是 `[1, 1]` 和 `[2, 3, 1]`。

- 第一个子数组的 XOR 是 `1 XOR 1 = 0`。
- 第二个子数组的 XOR 是 `2 XOR 3 XOR 1 = 0`。

子数组中最大的 XOR 是 0，是最小可能值。

**提示：**

- `1 <= nums.length <= 250`
- `1 <= nums[i] <= 109`
- `1 <= k <= n`

## English Statement

You are given an integer array `nums` and an integer `k`.

Your task is to partition `nums` into `k` non-empty **subarrays**. For each subarray, compute the bitwise **XOR** of all its elements.

Return the **minimum** possible value of the **maximum XOR** among these `k` subarrays.

**Example 1:**

**Input:** nums = \[1,2,3\], k = 2

**Output:** 1

**Explanation:**

The optimal partition is `[1]` and `[2, 3]`.

- XOR of the first subarray is `1`.
- XOR of the second subarray is `2 XOR 3 = 1`.

The maximum XOR among the subarrays is 1, which is the minimum possible.

**Example 2:**

**Input:** nums = \[2,3,3,2\], k = 3

**Output:** 2

**Explanation:**

The optimal partition is `[2]`, `[3, 3]`, and `[2]`.

- XOR of the first subarray is `2`.
- XOR of the second subarray is `3 XOR 3 = 0`.
- XOR of the third subarray is `2`.

The maximum XOR among the subarrays is 2, which is the minimum possible.

**Example 3:**

**Input:** nums = \[1,1,2,3,1\], k = 2

**Output:** 0

**Explanation:**

The optimal partition is `[1, 1]` and `[2, 3, 1]`.

- XOR of the first subarray is `1 XOR 1 = 0`.
- XOR of the second subarray is `2 XOR 3 XOR 1 = 0`.

The maximum XOR among the subarrays is 0, which is the minimum possible.

**Constraints:**

- `1 <= nums.length <= 250`
- `1 <= nums[i] <= 109`
- `1 <= k <= n`

## Hints

- Use dynamic programming.
- Precompute `pre[i] = nums[0] ^ … ^ nums[i-1]` so any subarray XOR is `pre[r] ^ pre[l]`.
- Define `dp[i][j]` = minimum possible “max‑XOR” when splitting the first `i` elements into `j` parts.
- For each `dp[i][j]`, try all splits `t < i` and take the minimum over `max(dp[t][j-1], pre[i] ^ pre[t])`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minXor(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minXor(vector<int>& nums, int k) {
        
    }
};
```
