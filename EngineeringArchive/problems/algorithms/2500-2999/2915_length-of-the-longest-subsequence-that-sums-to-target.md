---
id: "2915"
slug: "length-of-the-longest-subsequence-that-sums-to-target"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming","knapsack-problem","0-1-knapsack"]
ac_rate: 54.07912769770629
likes: 91
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/length-of-the-longest-subsequence-that-sums-to-target/"
leetcode_com_url: "https://leetcode.com/problems/length-of-the-longest-subsequence-that-sums-to-target/"
---

# 2915. 和为目标值的最长子序列的长度 / Length of the Longest Subsequence That Sums to Target

## 中文题目

给你一个下标从 **0** 开始的整数数组 `nums` 和一个整数 `target` 。

返回和为 `target` 的 `nums` 子序列中，子序列 **长度的最大值** 。如果不存在和为 `target` 的子序列，返回 `-1` 。

**子序列** 指的是从原数组中删除一些或者不删除任何元素后，剩余元素保持原来的顺序构成的数组。

**示例 1：**

```
输入：nums = [1,2,3,4,5], target = 9
输出：3
解释：总共有 3 个子序列的和为 9 ：[4,5] ，[1,3,5] 和 [2,3,4] 。最长的子序列是 [1,3,5] 和 [2,3,4] 。所以答案为 3 。
```

**示例 2：**

```
输入：nums = [4,1,3,2,1,5], target = 7
输出：4
解释：总共有 5 个子序列的和为 7 ：[4,3] ，[4,1,2] ，[4,2,1] ，[1,1,5] 和 [1,3,2,1] 。最长子序列为 [1,3,2,1] 。所以答案为 4 。
```

**示例 3：**

```
输入：nums = [1,1,5,4,5], target = 3
输出：-1
解释：无法得到和为 3 的子序列。
```

**提示：**

- `1 <= nums.length <= 1000`
- `1 <= nums[i] <= 1000`
- `1 <= target <= 1000`

## English Statement

You are given a **0-indexed** array of integers `nums`, and an integer `target`.

Return *the **length of the longest subsequence** of* `nums` *that sums up to* `target`. *If no such subsequence exists, return* `-1`.

A **subsequence** is an array that can be derived from another array by deleting some or no elements without changing the order of the remaining elements.

**Example 1:**

```
Input: nums = [1,2,3,4,5], target = 9
Output: 3
Explanation: There are 3 subsequences with a sum equal to 9: [4,5], [1,3,5], and [2,3,4]. The longest subsequences are [1,3,5], and [2,3,4]. Hence, the answer is 3.
```

**Example 2:**

```
Input: nums = [4,1,3,2,1,5], target = 7
Output: 4
Explanation: There are 5 subsequences with a sum equal to 7: [4,3], [4,1,2], [4,2,1], [1,1,5], and [1,3,2,1]. The longest subsequence is [1,3,2,1]. Hence, the answer is 4.
```

**Example 3:**

```
Input: nums = [1,1,5,4,5], target = 3
Output: -1
Explanation: It can be shown that nums has no subsequence that sums up to 3.
```

**Constraints:**

- `1 <= nums.length <= 1000`
- `1 <= nums[i] <= 1000`
- `1 <= target <= 1000`

## Hints

- Use dynamic programming.
- Let `dp[i][j]` be the maximum length of any subsequence of `nums[0..i - 1]` that sums to `j`.
- `dp[0][0] = 1`, and `dp[0][j] = 1` for all `target ≥ j > 0`.
- `dp[i][j] = max(dp[i - 1][j], dp[i - 1][j - nums[i -1])` for all `n ≥ i > 0` and `target ≥ j > nums[i - 1]`.

## Similar Questions

- [零钱兑换](https://leetcode.cn/problems/coin-change/) (Medium)
- [零钱兑换 II](https://leetcode.cn/problems/coin-change-ii/) (Medium)
- [找出有效子序列的最大长度 I](https://leetcode.cn/problems/find-the-maximum-length-of-valid-subsequence-i/) (Medium)
- [找出有效子序列的最大长度 II](https://leetcode.cn/problems/find-the-maximum-length-of-valid-subsequence-ii/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def lengthOfLongestSubsequence(self, nums: List[int], target: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int lengthOfLongestSubsequence(vector<int>& nums, int target) {
        
    }
};
```
