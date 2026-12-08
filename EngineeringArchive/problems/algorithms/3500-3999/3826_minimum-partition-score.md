---
id: "3826"
slug: "minimum-partition-score"
difficulty: "Hard"
category: "Algorithms"
tags: ["queue","array","binary-search","divide-and-conquer","dynamic-programming","prefix-sum","monotonic-queue"]
ac_rate: 47.01754385964912
likes: 5
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-partition-score/"
leetcode_com_url: "https://leetcode.com/problems/minimum-partition-score/"
---

# 3826. 最小分割分数 / Minimum Partition Score

## 中文题目

给你一个整数数组 `nums` 和一个整数 `k`。

你的任务是将 `nums` 分割成 **恰好** `k` 个子数组，并返回所有有效分割方案中 **最小可能的分数**。

一个分割方案的 **分数** 是其所有子数组 **值** 的 **总和**。

子数组的 **值** 定义为 `sumArr * (sumArr + 1) / 2`，其中 `sumArr` 是该子数组元素的总和。

**子数组** 是数组中连续的非空元素序列。

**示例 1：**

**输入：** nums = \[5,1,2,1\], k = 2

**输出：** 25

**解释：**

- 我们必须将数组分割成 `k = 2` 个子数组。一种最优方案是 `[5]` 和 `[1, 2, 1]`。
- 第一个子数组的 `sumArr = 5`，`value = 5 × 6 / 2 = 15`。
- 第二个子数组的 `sumArr = 1 + 2 + 1 = 4`，`value = 4 × 5 / 2 = 10`。
- 该分割方案的分数为 `15 + 10 = 25`，这是可能的最小分数。

**示例 2：**

**输入：** nums = \[1,2,3,4\], k = 1

**输出：** 55

**解释：**

- 由于必须分割成 `k = 1` 个子数组，所有元素都属于同一个子数组：`[1, 2, 3, 4]`。
- 该子数组的 `sumArr = 1 + 2 + 3 + 4 = 10`，`value = 10 × 11 / 2 = 55`。
- 该分割方案的分数为 55，这是可能的最小分数。

**示例 3：**

**输入：** nums = \[1,1,1\], k = 3

**输出：** 3

**解释：**

- 我们必须将数组分割成 `k = 3` 个子数组。唯一的有效分割方案是 `[1], [1], [1]`。
- 每个子数组的 `sumArr = 1`，`value = 1 × 2 / 2 = 1`。
- 该分割方案的分数为 `1 + 1 + 1 = 3`，这是可能的最小分数。

**提示：**

- `1 <= nums.length <= 1000`
- `1 <= nums[i] <= 104`
- ` 1 <= k <= nums.length  `

## English Statement

You are given an integer array `nums` and an integer `k`.

Your task is to partition `nums` into **exactly** `k` subarrays and return an integer denoting the **minimum possible score** among all valid partitions.

The **score** of a partition is the **sum** of the **values** of all its subarrays.

The **value** of a subarray is defined as `sumArr * (sumArr + 1) / 2`, where `sumArr` is the sum of its elements.

**Example 1:**

**Input:** nums = \[5,1,2,1\], k = 2

**Output:** 25

**Explanation:**

- We must partition the array into `k = 2` subarrays. One optimal partition is `[5]` and `[1, 2, 1]`.
- The first subarray has `sumArr = 5` and `value = 5 × 6 / 2 = 15`.
- The second subarray has `sumArr = 1 + 2 + 1 = 4` and `value = 4 × 5 / 2 = 10`.
- The score of this partition is `15 + 10 = 25`, which is the minimum possible score.

**Example 2:**

**Input:** nums = \[1,2,3,4\], k = 1

**Output:** 55

**Explanation:**

- Since we must partition the array into `k = 1` subarray, all elements belong to the same subarray: `[1, 2, 3, 4]`.
- This subarray has `sumArr = 1 + 2 + 3 + 4 = 10` and `value = 10 × 11 / 2 = 55`.​​​​​​​
- The score of this partition is 55, which is the minimum possible score.

**Example 3:**

**Input:** nums = \[1,1,1\], k = 3

**Output:** 3

**Explanation:**

- We must partition the array into `k = 3` subarrays. The only valid partition is `[1], [1], [1]`.
- Each subarray has `sumArr = 1` and `value = 1 × 2 / 2 = 1`.
- The score of this partition is `1 + 1 + 1 = 3`, which is the minimum possible score.

**Constraints:**

- `1 <= nums.length <= 1000`
- `1 <= nums[i] <= 104`
- ` 1 <= k <= nums.length  `

## Hints

- Let `dp[k][i]` be the minimum score to partition the first `i` elements into `k` subarrays. The transition is `dp[k][i] = min(dp[k-1][j] + value(subarray nums[j...i-1]))` for `j < i`.
- The naive DP approach takes `O(K*N2)`, which is too slow. Look for optimizations applicable to partitioning problems.
- The cost function is convex. This suggests that the optimal splitting point satisfies the Quadrangle Inequality, enabling Divide and Conquer Optimization to reduce the complexity.

## Similar Questions

- [最小分割分数 II](https://leetcode.cn/problems/minimum-partition-score-ii/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def minPartitionScore(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long minPartitionScore(vector<int>& nums, int k) {
        
    }
};
```
