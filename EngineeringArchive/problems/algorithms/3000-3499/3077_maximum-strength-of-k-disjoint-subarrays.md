---
id: "3077"
slug: "maximum-strength-of-k-disjoint-subarrays"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","dynamic-programming","prefix-sum"]
ac_rate: 39.62057243118763
likes: 28
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-strength-of-k-disjoint-subarrays/"
leetcode_com_url: "https://leetcode.com/problems/maximum-strength-of-k-disjoint-subarrays/"
---

# 3077. K 个不相交子数组的最大能量值 / Maximum Strength of K Disjoint Subarrays

## 中文题目

给你一个长度为 `n` 下标从 **0** 开始的整数数组 `nums` 和一个 **正奇数** 整数 `k` 。

`x` 个子数组的能量值定义为 `strength = sum[1] * x - sum[2] * (x - 1) + sum[3] * (x - 2) - sum[4] * (x - 3) + ... + sum[x] * 1` ，其中 `sum[i]` 是第 `i` 个子数组的和。更正式的，能量值是满足 `1 <= i <= x` 的所有 `i` 对应的 `(-1)i+1 * sum[i] * (x - i + 1)` 之和。

你需要在 `nums` 中选择 `k` 个 **不相交****子数组** ，使得 **能量值最大** 。

请你返回可以得到的 **最大****能量值** 。

**注意**，选出来的所有子数组 **不** 需要覆盖整个数组。

**示例 1：**

```
输入：nums = [1,2,3,-1,2], k = 3
输出：22
解释：选择 3 个子数组的最好方式是选择：nums[0..2] ，nums[3..3] 和 nums[4..4] 。能量值为 (1 + 2 + 3) * 3 - (-1) * 2 + 2 * 1 = 22 。
```

**示例 2：**

```
输入：nums = [12,-2,-2,-2,-2], k = 5
输出：64
解释：唯一一种选 5 个不相交子数组的方案是：nums[0..0] ，nums[1..1] ，nums[2..2] ，nums[3..3] 和 nums[4..4] 。能量值为 12 * 5 - (-2) * 4 + (-2) * 3 - (-2) * 2 + (-2) * 1 = 64 。
```

**示例 3：**

```
输入：nums = [-1,-2,-3], k = 1
输出：-1
解释：选择 1 个子数组的最优方案是：nums[0..0] 。能量值为 -1 。
```

**提示：**

- `1 <= n <= 104`
- `-109 <= nums[i] <= 109`
- `1 <= k <= n`
- `1 <= n * k <= 106`
- `k` 是奇数。

## English Statement

You are given an array of integers `nums` with length `n`, and a positive **odd** integer `k`.

Select exactly **`k`** disjoint subarrays **`sub1, sub2, ..., subk`** from `nums` such that the last element of `subi` appears before the first element of `sub{i+1}` for all `1 <= i <= k-1`. The goal is to maximize their combined strength.

The strength of the selected subarrays is defined as:

`strength = k * sum(sub1)- (k - 1) * sum(sub2) + (k - 2) * sum(sub3) - ... - 2 * sum(sub{k-1}) + sum(subk)`

where **`sum(subi)`** is the sum of the elements in the `i`-th subarray.

Return the **maximum** possible strength that can be obtained from selecting exactly **`k`** disjoint subarrays from `nums`.

**Note** that the chosen subarrays **don't** need to cover the entire array.

**Example 1:**

**Input:** nums = \[1,2,3,-1,2\], k = 3

**Output:** 22

**Explanation:**

The best possible way to select 3 subarrays is: nums\[0..2\], nums\[3..3\], and nums\[4..4\]. The strength is calculated as follows:

`strength = 3 * (1 + 2 + 3) - 2 * (-1) + 2 = 22`

**Example 2:**

**Input:** nums = \[12,-2,-2,-2,-2\], k = 5

**Output:** 64

**Explanation:**

The only possible way to select 5 disjoint subarrays is: nums\[0..0\], nums\[1..1\], nums\[2..2\], nums\[3..3\], and nums\[4..4\]. The strength is calculated as follows:

`strength = 5 * 12 - 4 * (-2) + 3 * (-2) - 2 * (-2) + (-2) = 64`

**Example 3:**

**Input:** nums = \[-1,-2,-3\], k = 1

**Output:** -1

**Explanation:**

The best possible way to select 1 subarray is: nums\[0..0\]. The strength is -1.

**Constraints:**

- `1 <= n <= 104`
- `-109 <= nums[i] <= 109`
- `1 <= k <= n`
- `1 <= n * k <= 106`
- `k` is odd.

## Hints

- Let `dp[i][j][x == 0/1]` be the maximum strength to select `j` disjoint subarrays from the original array’s suffix (`nums[i..(n - 1)]`), x denotes whether we select the element or not.
- Initially `dp[n][0][0] == 0`.
- We have `dp[i][j][1] = nums[i] * get(j) + max(dp[i + 1][j - 1][0], dp[i + 1][j][1])` where `get(j) = j` if `j` is odd, otherwise `-j`.
- We can select `nums[i]` as a separate subarray or select at least `nums[i]` and `nums[i + 1]` as the first subarray. `dp[i][j][0] = max(dp[i + 1][j][0], dp[i][j][1])`.
- The answer is `dp[0][k][0]`.

## Similar Questions

- [分割数组](https://leetcode.cn/problems/partition-array-into-disjoint-intervals/) (Medium)
- [一个小组的最大实力值](https://leetcode.cn/problems/maximum-strength-of-a-group/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maximumStrength(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maximumStrength(vector<int>& nums, int k) {
        
    }
};
```
