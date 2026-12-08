---
id: "2835"
slug: "minimum-operations-to-form-subsequence-with-target-sum"
difficulty: "Hard"
category: "Algorithms"
tags: ["greedy","bit-manipulation","array"]
ac_rate: 37.6432559506318
likes: 56
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-operations-to-form-subsequence-with-target-sum/"
leetcode_com_url: "https://leetcode.com/problems/minimum-operations-to-form-subsequence-with-target-sum/"
---

# 2835. 使子序列的和等于目标的最少操作次数 / Minimum Operations to Form Subsequence With Target Sum

## 中文题目

给你一个下标从 **0** 开始的数组 `nums` ，它包含 **非负** 整数，且全部为 `2` 的幂，同时给你一个整数 `target` 。

一次操作中，你必须对数组做以下修改：

- 选择数组中一个元素 `nums[i]` ，满足 `nums[i] > 1` 。
- 将 `nums[i]` 从数组中删除。
- 在 `nums` 的 **末尾** 添加 **两个** 数，值都为 `nums[i] / 2` 。

你的目标是让 `nums` 的一个 **子序列** 的元素和等于 `target` ，请你返回达成这一目标的 **最少操作次数** 。如果无法得到这样的子序列，请你返回 `-1` 。

数组中一个 **子序列** 是通过删除原数组中一些元素，并且不改变剩余元素顺序得到的剩余数组。

**示例 1：**

```
输入：nums = [1,2,8], target = 7
输出：1
解释：第一次操作中，我们选择元素 nums[2] 。数组变为 nums = [1,2,4,4] 。
这时候，nums 包含子序列 [1,2,4] ，和为 7 。
无法通过更少的操作得到和为 7 的子序列。
```

**示例 2：**

```
输入：nums = [1,32,1,2], target = 12
输出：2
解释：第一次操作中，我们选择元素 nums[1] 。数组变为 nums = [1,1,2,16,16] 。
第二次操作中，我们选择元素 nums[3] 。数组变为 nums = [1,1,2,16,8,8] 。
这时候，nums 包含子序列 [1,1,2,8] ，和为 12 。
无法通过更少的操作得到和为 12 的子序列。
```

**示例 3：**

```
输入：nums = [1,32,1], target = 35
输出：-1
解释：无法得到和为 35 的子序列。
```

**提示：**

- `1 <= nums.length <= 1000`
- `1 <= nums[i] <= 230`
- `nums` 只包含非负整数，且均为 2 的幂。
- `1 <= target < 231`

## English Statement

You are given a **0-indexed** array `nums` consisting of **non-negative** powers of `2`, and an integer `target`.

In one operation, you must apply the following changes to the array:

- Choose any element of the array `nums[i]` such that `nums[i] > 1`.
- Remove `nums[i]` from the array.
- Add **two** occurrences of `nums[i] / 2` to the **end** of `nums`.

Return the ***minimum number of operations** you need to perform so that* `nums` *contains a **subsequence** whose elements sum to* `target`. If it is impossible to obtain such a subsequence, return `-1`.

A **subsequence** is an array that can be derived from another array by deleting some or no elements without changing the order of the remaining elements.

**Example 1:**

```
Input: nums = [1,2,8], target = 7
Output: 1
Explanation: In the first operation, we choose element nums[2]. The array becomes equal to nums = [1,2,4,4].
At this stage, nums contains the subsequence [1,2,4] which sums up to 7.
It can be shown that there is no shorter sequence of operations that results in a subsequnce that sums up to 7.
```

**Example 2:**

```
Input: nums = [1,32,1,2], target = 12
Output: 2
Explanation: In the first operation, we choose element nums[1]. The array becomes equal to nums = [1,1,2,16,16].
In the second operation, we choose element nums[3]. The array becomes equal to nums = [1,1,2,16,8,8]
At this stage, nums contains the subsequence [1,1,2,8] which sums up to 12.
It can be shown that there is no shorter sequence of operations that results in a subsequence that sums up to 12.
```

**Example 3:**

```
Input: nums = [1,32,1], target = 35
Output: -1
Explanation: It can be shown that no sequence of operations results in a subsequence that sums up to 35.
```

**Constraints:**

- `1 <= nums.length <= 1000`
- `1 <= nums[i] <= 230`
- `nums` consists only of non-negative powers of two.
- `1 <= target < 231`

## Hints

- if ` target > sum(nums[i])  `, return `-1`. Otherwise, an answer exists
- Solve the problem for each set bit of `target`, independently, from least significant to most significant bit.
- For each set `bit` of `target` from least to most significant, let `X = sum(nums[i])` for `nums[i] <= 2^bit`.
- if `X >= 2^bit`, repeatedly select the maximum `nums[i]` such that `nums[i]<=2^bit` that has not been selected yet, until the sum of selected elements equals `2^bit`. The selected `nums[i]` will be part of the subsequence whose elements sum to target, so those elements can not be selected again.
- Otherwise, select the smallest `nums[i]` such that `nums[i] > 2^bit`, delete `nums[i]` and add two occurences of `nums[i]/2`. Without moving to the next `bit`, go back to the step in hint 3.

## Similar Questions

- [满足条件的子序列数目](https://leetcode.cn/problems/number-of-subsequences-that-satisfy-the-given-sum-condition/) (Medium)
- [最接近目标值的子序列和](https://leetcode.cn/problems/closest-subsequence-sum/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def minOperations(self, nums: List[int], target: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minOperations(vector<int>& nums, int target) {
        
    }
};
```
