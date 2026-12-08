---
id: "3578"
slug: "count-partitions-with-max-min-difference-at-most-k"
difficulty: "Medium"
category: "Algorithms"
tags: ["queue","array","dynamic-programming","prefix-sum","sliding-window","monotonic-queue"]
ac_rate: 57.39269622954707
likes: 61
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-partitions-with-max-min-difference-at-most-k/"
leetcode_com_url: "https://leetcode.com/problems/count-partitions-with-max-min-difference-at-most-k/"
---

# 3578. 统计极差最大为 K 的分割方式数 / Count Partitions With Max-Min Difference at Most K

## 中文题目

给你一个整数数组 `nums` 和一个整数 `k`。你的任务是将 `nums` 分割成一个或多个 **非空** 的连续子段，使得每个子段的 **最大值** 与 **最小值** 之间的差值 **不超过** `k`。

返回在此条件下将 `nums` 分割的总方法数。

由于答案可能非常大，返回结果需要对 `109 + 7` 取余数。

**示例 1：**

**输入：** nums = \[9,4,1,3,7\], k = 4

**输出：** 6

**解释：**

共有 6 种有效的分割方式，使得每个子段中的最大值与最小值之差不超过 `k = 4`：

- `[[9], [4], [1], [3], [7]]`
- `[[9], [4], [1], [3, 7]]`
- `[[9], [4], [1, 3], [7]]`
- `[[9], [4, 1], [3], [7]]`
- `[[9], [4, 1], [3, 7]]`
- `[[9], [4, 1, 3], [7]]`

**示例 2：**

**输入：** nums = \[3,3,4\], k = 0

**输出：** 2

**解释：**

共有 2 种有效的分割方式，满足给定条件：

- `[[3], [3], [4]]`
- `[[3, 3], [4]]`

**提示：**

- `2 <= nums.length <= 5 * 104`
- `1 <= nums[i] <= 109`
- `0 <= k <= 109`

## English Statement

You are given an integer array `nums` and an integer `k`. Your task is to partition `nums` into one or more **non-empty** contiguous segments such that in each segment, the difference between its **maximum** and **minimum** elements is **at most** `k`.

Return the total number of ways to partition `nums` under this condition.

Since the answer may be too large, return it **modulo** `109 + 7`.

**Example 1:**

**Input:** nums = \[9,4,1,3,7\], k = 4

**Output:** 6

**Explanation:**

There are 6 valid partitions where the difference between the maximum and minimum elements in each segment is at most `k = 4`:

- `[[9], [4], [1], [3], [7]]`
- `[[9], [4], [1], [3, 7]]`
- `[[9], [4], [1, 3], [7]]`
- `[[9], [4, 1], [3], [7]]`
- `[[9], [4, 1], [3, 7]]`
- `[[9], [4, 1, 3], [7]]`

**Example 2:**

**Input:** nums = \[3,3,4\], k = 0

**Output:** 2

**Explanation:**

There are 2 valid partitions that satisfy the given conditions:

- `[[3], [3], [4]]`
- `[[3, 3], [4]]`

**Constraints:**

- `2 <= nums.length <= 5 * 104`
- `1 <= nums[i] <= 109`
- `0 <= k <= 109`

## Hints

- Use dynamic programming.
- Let `dp[idx]` be the count of ways to partition the array with the last partition ending at index `idx`.
- Try using a sliding window; we can track the minimum and maximum in the window using deques.

## Similar Questions

- [好分区的数目](https://leetcode.cn/problems/number-of-great-partitions/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def countPartitions(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countPartitions(vector<int>& nums, int k) {
        
    }
};
```
