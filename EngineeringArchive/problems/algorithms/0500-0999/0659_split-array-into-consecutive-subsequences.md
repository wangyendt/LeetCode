---
id: "659"
slug: "split-array-into-consecutive-subsequences"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","hash-table","heap-priority-queue"]
ac_rate: 55.8174491078486
likes: 504
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/split-array-into-consecutive-subsequences/"
leetcode_com_url: "https://leetcode.com/problems/split-array-into-consecutive-subsequences/"
---

# 659. 分割数组为连续子序列 / Split Array into Consecutive Subsequences

## 中文题目

给你一个按 **非递减顺序** 排列的整数数组 `nums` 。

请你判断是否能在将 `nums` 分割成 **一个或多个子序列** 的同时满足下述 **两个** 条件：

- 每个子序列都是一个 **连续递增序列**（即，每个整数 **恰好** 比前一个整数大 **1** ）。
- 所有子序列的长度 **至少** 为 `3` 。

如果可以分割 `nums` 并满足上述条件，则返回 `true` ；否则，返回 `false` 。

**示例 1：**

```
输入：nums = [1,2,3,3,4,5]
输出：true
解释：nums 可以分割成以下子序列：
[1,2,3,3,4,5] --> 1, 2, 3
[1,2,3,3,4,5] --> 3, 4, 5
```

**示例 2：**

```
输入：nums = [1,2,3,3,4,4,5,5]
输出：true
解释：nums 可以分割成以下子序列：
[1,2,3,3,4,4,5,5] --> 1, 2, 3, 4, 5
[1,2,3,3,4,4,5,5] --> 3, 4, 5
```

**示例 3：**

```
输入：nums = [1,2,3,4,4,5]
输出：false
解释：无法将 nums 分割成长度至少为 3 的连续递增子序列。
```

**提示：**

- `1 <= nums.length <= 104`
- `-1000 <= nums[i] <= 1000`
- `nums` 按非递减顺序排列

## English Statement

You are given an integer array `nums` that is **sorted in non-decreasing order**.

Determine if it is possible to split `nums` into **one or more subsequences** such that **both** of the following conditions are true:

- Each subsequence is a **consecutive increasing sequence** (i.e. each integer is **exactly one** more than the previous integer).
- All subsequences have a length of `3` **or more**.

Return `true` *if you can split* `nums` *according to the above conditions, or* `false` *otherwise*.

A **subsequence** of an array is a new array that is formed from the original array by deleting some (can be none) of the elements without disturbing the relative positions of the remaining elements. (i.e., `[1,3,5]` is a subsequence of `[1,2,3,4,5]` while `[1,3,2]` is not).

**Example 1:**

```
Input: nums = [1,2,3,3,4,5]
Output: true
Explanation: nums can be split into the following subsequences:
[1,2,3,3,4,5] --> 1, 2, 3
[1,2,3,3,4,5] --> 3, 4, 5
```

**Example 2:**

```
Input: nums = [1,2,3,3,4,4,5,5]
Output: true
Explanation: nums can be split into the following subsequences:
[1,2,3,3,4,4,5,5] --> 1, 2, 3, 4, 5
[1,2,3,3,4,4,5,5] --> 3, 4, 5
```

**Example 3:**

```
Input: nums = [1,2,3,4,4,5]
Output: false
Explanation: It is impossible to split nums into consecutive increasing subsequences of length 3 or more.
```

**Constraints:**

- `1 <= nums.length <= 104`
- `-1000 <= nums[i] <= 1000`
- `nums` is sorted in **non-decreasing** order.

## Hints

_No hints available._

## Similar Questions

- [前 K 个高频元素](https://leetcode.cn/problems/top-k-frequent-elements/) (Medium)
- [划分数组为连续数字的集合](https://leetcode.cn/problems/divide-array-in-sets-of-k-consecutive-numbers/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def isPossible(self, nums: list[int]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool isPossible(vector<int>& nums) {
        
    }
};
```
