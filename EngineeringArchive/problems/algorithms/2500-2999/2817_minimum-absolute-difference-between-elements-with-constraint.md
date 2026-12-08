---
id: "2817"
slug: "minimum-absolute-difference-between-elements-with-constraint"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","binary-search","ordered-set"]
ac_rate: 34.268227780734435
likes: 35
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-absolute-difference-between-elements-with-constraint/"
leetcode_com_url: "https://leetcode.com/problems/minimum-absolute-difference-between-elements-with-constraint/"
---

# 2817. 限制条件下元素之间的最小绝对差 / Minimum Absolute Difference Between Elements With Constraint

## 中文题目

给你一个下标从 **0** 开始的整数数组 `nums` 和一个整数 `x` 。

请你找到数组中下标距离至少为 `x` 的两个元素的 **差值绝对值** 的 **最小值** 。

换言之，请你找到两个下标 `i` 和 `j` ，满足 `abs(i - j) >= x` 且 `abs(nums[i] - nums[j])` 的值最小。

请你返回一个整数，表示下标距离至少为 `x` 的两个元素之间的差值绝对值的 **最小值** 。

**示例 1：**

```
输入：nums = [4,3,2,4], x = 2
输出：0
解释：我们选择 nums[0] = 4 和 nums[3] = 4 。
它们下标距离满足至少为 2 ，差值绝对值为最小值 0 。
0 是最优解。
```

**示例 2：**

```
输入：nums = [5,3,2,10,15], x = 1
输出：1
解释：我们选择 nums[1] = 3 和 nums[2] = 2 。
它们下标距离满足至少为 1 ，差值绝对值为最小值 1 。
1 是最优解。
```

**示例 3：**

```
输入：nums = [1,2,3,4], x = 3
输出：3
解释：我们选择 nums[0] = 1 和 nums[3] = 4 。
它们下标距离满足至少为 3 ，差值绝对值为最小值 3 。
3 是最优解。
```

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`
- `0 <= x < nums.length`

## English Statement

You are given a **0-indexed** integer array `nums` and an integer `x`.

Find the **minimum absolute difference** between two elements in the array that are at least `x` indices apart.

In other words, find two indices `i` and `j` such that `abs(i - j) >= x` and `abs(nums[i] - nums[j])` is minimized.

Return *an integer denoting the **minimum** absolute difference between two elements that are at least* `x` *indices apart*.

**Example 1:**

```
Input: nums = [4,3,2,4], x = 2
Output: 0
Explanation: We can select nums[0] = 4 and nums[3] = 4. 
They are at least 2 indices apart, and their absolute difference is the minimum, 0. 
It can be shown that 0 is the optimal answer.
```

**Example 2:**

```
Input: nums = [5,3,2,10,15], x = 1
Output: 1
Explanation: We can select nums[1] = 3 and nums[2] = 2.
They are at least 1 index apart, and their absolute difference is the minimum, 1.
It can be shown that 1 is the optimal answer.
```

**Example 3:**

```
Input: nums = [1,2,3,4], x = 3
Output: 3
Explanation: We can select nums[0] = 1 and nums[3] = 4.
They are at least 3 indices apart, and their absolute difference is the minimum, 3.
It can be shown that 3 is the optimal answer.
```

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`
- `0 <= x < nums.length`

## Hints

- Let's only consider the cases where `i < j`, as the problem is symmetric.
- For an index `j`, we are interested in an index `i` in the range `[0, j - x]` that minimizes `abs(nums[i] - nums[j])`.
- For every index `j`, while going from left to right, add `nums[j - x]` to a set (C++ set, Java TreeSet, and Python sorted set).
- After inserting `nums[j - x]`, we can calculate the closest value to `nums[j]` in the set using binary search and store the absolute difference. In C++, we can achieve this by using lower\_bound and/or upper\_bound.
- Calculate the minimum absolute difference among all indices.

## Similar Questions

- [数组中的 k-diff 数对](https://leetcode.cn/problems/k-diff-pairs-in-an-array/) (Medium)
- [找出数组中的所有 K 近邻下标](https://leetcode.cn/problems/find-all-k-distant-indices-in-an-array/) (Easy)
- [找出满足差值条件的下标 I](https://leetcode.cn/problems/find-indices-with-index-and-value-difference-i/) (Easy)
- [找出满足差值条件的下标 II](https://leetcode.cn/problems/find-indices-with-index-and-value-difference-ii/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minAbsoluteDifference(self, nums: List[int], x: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minAbsoluteDifference(vector<int>& nums, int x) {
        
    }
};
```
