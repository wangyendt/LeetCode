---
id: "3082"
slug: "find-the-sum-of-the-power-of-all-subsequences"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","dynamic-programming","knapsack-problem","0-1-knapsack"]
ac_rate: 49.87620592504055
likes: 42
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-sum-of-the-power-of-all-subsequences/"
leetcode_com_url: "https://leetcode.com/problems/find-the-sum-of-the-power-of-all-subsequences/"
---

# 3082. 求出所有子序列的能量和 / Find the Sum of the Power of All Subsequences

## 中文题目

给你一个长度为 `n` 的整数数组 `nums` 和一个 **正** 整数 `k` 。

一个整数数组的 **能量** 定义为和 **等于** `k` 的子序列的数目。

请你返回 `nums` 中所有子序列的 **能量和** 。

由于答案可能很大，请你将它对 `109 + 7` **取余** 后返回。

**示例 1：**

**输入：**  nums = \[1,2,3\], k = 3

**输出：**  6

**解释：**

总共有 `5` 个能量不为 0 的子序列：

- 子序列 `[1,2,3]` 有 `2` 个和为 `3` 的子序列：`[1,2,3]` 和 `[1,2,3]` 。
- 子序列 `[1,2,3]` 有 `1` 个和为 `3` 的子序列：`[1,2,3]` 。
- 子序列 `[1,2,3]` 有 `1` 个和为 `3` 的子序列：`[1,2,3]` 。
- 子序列 `[1,2,3]` 有 `1` 个和为 `3` 的子序列：`[1,2,3]` 。
- 子序列 `[1,2,3]` 有 `1` 个和为 `3` 的子序列：`[1,2,3]` 。

所以答案为 `2 + 1 + 1 + 1 + 1 = 6` 。

**示例 2：**

**输入：**  nums = \[2,3,3\], k = 5

**输出：**  4

**解释：**

总共有 `3` 个能量不为 0 的子序列：

- 子序列 `[2,3,3]` 有 2 个子序列和为 `5` ：`[2,3,3]` 和 `[2,3,3]` 。
- 子序列 `[2,3,3]` 有 1 个子序列和为 `5` ：`[2,3,3]` 。
- 子序列 `[2,3,3]` 有 1 个子序列和为 `5` ：`[2,3,3]` 。

所以答案为 `2 + 1 + 1 = 4` 。

**示例 3：**

**输入：**  nums = \[1,2,3\], k = 7

**输出：**  0

**解释：**不存在和为 `7` 的子序列，所以 `nums` 的能量和为 `0` 。

**提示：**

- `1 <= n <= 100`
- `1 <= nums[i] <= 104`
- `1 <= k <= 100`

## English Statement

You are given an integer array `nums` of length `n` and a **positive** integer `k`.

The **power** of an array of integers is defined as the number of subsequences with their sum **equal** to `k`.

Return *the **sum** of **power** of all subsequences of* `nums`*.*

Since the answer may be very large, return it **modulo** `109 + 7`.

**Example 1:**

**Input:**   nums = \[1,2,3\], k = 3

**Output:**   6

**Explanation:**

There are `5` subsequences of nums with non-zero power:

- The subsequence `[1,2,3]` has `2` subsequences with `sum == 3`: `[1,2,3]` and `[1,2,3]`.
- The subsequence `[1,2,3]` has `1` subsequence with `sum == 3`: `[1,2,3]`.
- The subsequence `[1,2,3]` has `1` subsequence with `sum == 3`: `[1,2,3]`.
- The subsequence `[1,2,3]` has `1` subsequence with `sum == 3`: `[1,2,3]`.
- The subsequence `[1,2,3]` has `1` subsequence with `sum == 3`: `[1,2,3]`.

Hence the answer is `2 + 1 + 1 + 1 + 1 = 6`.

**Example 2:**

**Input:**   nums = \[2,3,3\], k = 5

**Output:**   4

**Explanation:**

There are `3` subsequences of nums with non-zero power:

- The subsequence `[2,3,3]` has 2 subsequences with `sum == 5`: `[2,3,3]` and `[2,3,3]`.
- The subsequence `[2,3,3]` has 1 subsequence with `sum == 5`: `[2,3,3]`.
- The subsequence `[2,3,3]` has 1 subsequence with `sum == 5`: `[2,3,3]`.

Hence the answer is `2 + 1 + 1 = 4`.

**Example 3:**

**Input:**   nums = \[1,2,3\], k = 7

**Output:**   0

**Explanation:** There exists no subsequence with sum `7`. Hence all subsequences of nums have `power = 0`.

**Constraints:**

- `1 <= n <= 100`
- `1 <= nums[i] <= 104`
- `1 <= k <= 100`

## Hints

- If there is a subsequence of length `j` with the sum of elements `k`, it contributes `2n - j` to the answer.
- Let `dp[i][j]` represent the number of subsequences in the subarray `nums[0..i]` which have a sum of `j`.
- We can find the `dp[i][k]` for all `0 <= i <= n-1` and multiply them with `2n - j` to get final answer.

## Similar Questions

- [满足条件的子序列数目](https://leetcode.cn/problems/number-of-subsequences-that-satisfy-the-given-sum-condition/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def sumOfPower(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int sumOfPower(vector<int>& nums, int k) {
        
    }
};
```
