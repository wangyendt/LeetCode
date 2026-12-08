---
id: "2592"
slug: "maximize-greatness-of-an-array"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","two-pointers","sorting"]
ac_rate: 63.40162952312485
likes: 35
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximize-greatness-of-an-array/"
leetcode_com_url: "https://leetcode.com/problems/maximize-greatness-of-an-array/"
---

# 2592. 最大化数组的伟大值 / Maximize Greatness of an Array

## 中文题目

给你一个下标从 0 开始的整数数组 `nums` 。你需要将 `nums` 重新排列成一个新的数组 `perm` 。

定义 `nums` 的 **伟大值** 为满足 `0 <= i < nums.length` 且 `perm[i] > nums[i]` 的下标数目。

请你返回重新排列 `nums` 后的 **最大** 伟大值。

**示例 1：**

```
输入：nums = [1,3,5,2,1,3,1]
输出：4
解释：一个最优安排方案为 perm = [2,5,1,3,3,1,1] 。
在下标为 0, 1, 3 和 4 处，都有 perm[i] > nums[i] 。因此我们返回 4 。
```

**示例 2：**

```
输入：nums = [1,2,3,4]
输出：3
解释：最优排列为 [2,3,4,1] 。
在下标为 0, 1 和 2 处，都有 perm[i] > nums[i] 。因此我们返回 3 。
```

**提示：**

- `1 <= nums.length <= 105`
- `0 <= nums[i] <= 109`

## English Statement

You are given a 0-indexed integer array `nums`. You are allowed to permute `nums` into a new array `perm` of your choosing.

We define the **greatness** of `nums` be the number of indices `0 <= i < nums.length` for which `perm[i] > nums[i]`.

Return *the **maximum** possible greatness you can achieve after permuting* `nums`.

**Example 1:**

```
Input: nums = [1,3,5,2,1,3,1]
Output: 4
Explanation: One of the optimal rearrangements is perm = [2,5,1,3,3,1,1].
At indices = 0, 1, 3, and 4, perm[i] > nums[i]. Hence, we return 4.
```

**Example 2:**

```
Input: nums = [1,2,3,4]
Output: 3
Explanation: We can prove the optimal perm is [2,3,4,1].
At indices = 0, 1, and 2, perm[i] > nums[i]. Hence, we return 3.
```

**Constraints:**

- `1 <= nums.length <= 105`
- `0 <= nums[i] <= 109`

## Hints

- Can we use sorting and two pointers here?
- Assign every element the next bigger unused element as many times as possible.

## Similar Questions

- [较小的三数之和](https://leetcode.cn/problems/3sum-smaller/) (Medium)
- [运动员和训练师的最大匹配数](https://leetcode.cn/problems/maximum-matching-of-players-with-trainers/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maximizeGreatness(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maximizeGreatness(vector<int>& nums) {
        
    }
};
```
