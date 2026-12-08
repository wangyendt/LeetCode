---
id: "2902"
slug: "count-of-sub-multisets-with-bounded-sum"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","hash-table","dynamic-programming","knapsack-problem","sliding-window","multiple-knapsack"]
ac_rate: 34.96323855080166
likes: 33
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-of-sub-multisets-with-bounded-sum/"
leetcode_com_url: "https://leetcode.com/problems/count-of-sub-multisets-with-bounded-sum/"
---

# 2902. 和带限制的子多重集合的数目 / Count of Sub-Multisets With Bounded Sum

## 中文题目

给你一个下标从 **0** 开始的非负整数数组 `nums` 和两个整数 `l` 和 `r` 。

请你返回 `nums` 中子多重集合的和在闭区间 `[l, r]` 之间的 **子多重集合的数目** 。

由于答案可能很大，请你将答案对 `109 + 7` 取余后返回。

**子多重集合** 指的是从数组中选出一些元素构成的 **无序** 集合，每个元素 `x` 出现的次数可以是 `0, 1, ..., occ[x]` 次，其中 `occ[x]` 是元素 `x` 在数组中的出现次数。

**注意：**

- 如果两个子多重集合中的元素排序后一模一样，那么它们两个是相同的 **子多重集合** 。
- **空** 集合的和是 `0` 。

**示例 1：**

```
输入：nums = [1,2,2,3], l = 6, r = 6
输出：1
解释：唯一和为 6 的子集合是 {1, 2, 3} 。
```

**示例 2：**

```
输入：nums = [2,1,4,2,7], l = 1, r = 5
输出：7
解释：和在闭区间 [1, 5] 之间的子多重集合为 {1} ，{2} ，{4} ，{2, 2} ，{1, 2} ，{1, 4} 和 {1, 2, 2} 。
```

**示例 3：**

```
输入：nums = [1,2,1,3,5,2], l = 3, r = 5
输出：9
解释：和在闭区间 [3, 5] 之间的子多重集合为 {3} ，{5} ，{1, 2} ，{1, 3} ，{2, 2} ，{2, 3} ，{1, 1, 2} ，{1, 1, 3} 和 {1, 2, 2} 。
```

**提示：**

- `1 <= nums.length <= 2 * 104`
- `0 <= nums[i] <= 2 * 104`
- `nums` 的和不超过 `2 * 104` 。
- `0 <= l <= r <= 2 * 104`

## English Statement

You are given a **0-indexed** array `nums` of non-negative integers, and two integers `l` and `r`.

Return *the **count of sub-multisets** within* `nums` *where the sum of elements in each subset falls within the inclusive range of* `[l, r]`.

Since the answer may be large, return it modulo `109 + 7`.

A **sub-multiset** is an **unordered** collection of elements of the array in which a given value `x` can occur `0, 1, ..., occ[x]` times, where `occ[x]` is the number of occurrences of `x` in the array.

**Note** that:

- Two **sub-multisets** are the same if sorting both sub-multisets results in identical multisets.
- The sum of an **empty** multiset is `0`.

**Example 1:**

```
Input: nums = [1,2,2,3], l = 6, r = 6
Output: 1
Explanation: The only subset of nums that has a sum of 6 is {1, 2, 3}.
```

**Example 2:**

```
Input: nums = [2,1,4,2,7], l = 1, r = 5
Output: 7
Explanation: The subsets of nums that have a sum within the range [1, 5] are {1}, {2}, {4}, {2, 2}, {1, 2}, {1, 4}, and {1, 2, 2}.
```

**Example 3:**

```
Input: nums = [1,2,1,3,5,2], l = 3, r = 5
Output: 9
Explanation: The subsets of nums that have a sum within the range [3, 5] are {3}, {5}, {1, 2}, {1, 3}, {2, 2}, {2, 3}, {1, 1, 2}, {1, 1, 3}, and {1, 2, 2}.
```

**Constraints:**

- `1 <= nums.length <= 2 * 104`
- `0 <= nums[i] <= 2 * 104`
- Sum of `nums` does not exceed `2 * 104`.
- `0 <= l <= r <= 2 * 104`

## Hints

- Since the sum of `nums`is at most `20000`, the number of distinct elements of nums is `200`.
- Let `dp[x]` be the number of submultisets of `nums` with sum `x`.
- The answer to the problem is `dp[l] + dp[l+1] + … + dp[r]`.
- Use coin change dp to transition between states.

## Similar Questions

- [零钱兑换](https://leetcode.cn/problems/coin-change/) (Medium)
- [零钱兑换 II](https://leetcode.cn/problems/coin-change-ii/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def countSubMultisets(self, nums: List[int], l: int, r: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countSubMultisets(vector<int>& nums, int l, int r) {
        
    }
};
```
