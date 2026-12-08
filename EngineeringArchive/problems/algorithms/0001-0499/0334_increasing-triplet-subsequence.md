---
id: "334"
slug: "increasing-triplet-subsequence"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","longest-increasing-subsequence"]
ac_rate: 43.144747452532805
likes: 940
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/increasing-triplet-subsequence/"
leetcode_com_url: "https://leetcode.com/problems/increasing-triplet-subsequence/"
---

# 334. 递增的三元子序列 / Increasing Triplet Subsequence

## 中文题目

给你一个整数数组 `nums` ，判断这个数组中是否存在长度为 `3` 的递增子序列。

如果存在这样的三元组下标 `(i, j, k)` 且满足 `i < j < k` ，使得 `nums[i] < nums[j] < nums[k]` ，返回 `true` ；否则，返回 `false` 。

**示例 1：**

```
输入：nums = [1,2,3,4,5]
输出：true
解释：任何 i < j < k 的三元组都满足题意
```

**示例 2：**

```
输入：nums = [5,4,3,2,1]
输出：false
解释：不存在满足题意的三元组
```

**示例 3：**

```
输入：nums = [2,1,5,0,4,6]
输出：true
解释：其中一个满足题意的三元组是 (1, 4, 5)，因为 nums[1] == 1 < nums[4] == 4 < nums[5] == 6
```

**提示：**

- `1 <= nums.length <= 5 * 105`
- `-231 <= nums[i] <= 231 - 1`

**进阶：**你能实现时间复杂度为 `O(n)` ，空间复杂度为 `O(1)` 的解决方案吗？

## English Statement

You are given an integer array `nums`.

Return `true` *if there exists a triple of indices* `(i, j, k)` *such that* `i < j < k` *and* `nums[i] < nums[j] < nums[k]`. If no such indices exists, return `false`.

**Example 1:**

```
Input: nums = [1,2,3,4,5]
Output: true
Explanation: Any triplet where i < j < k is valid.
```

**Example 2:**

```
Input: nums = [5,4,3,2,1]
Output: false
Explanation: No triplet exists.
```

**Example 3:**

```
Input: nums = [2,1,5,0,4,6]
Output: true
Explanation: One of the valid triplet is (1, 4, 5), because nums[1] == 1 < nums[4] == 4 < nums[5] == 6.
```

**Constraints:**

- `1 <= nums.length <= 5 * 105`
- `-231 <= nums[i] <= 231 - 1`

**Follow up:** Could you implement a solution that runs in `O(n)` time complexity and `O(1)` space complexity?

## Hints

_No hints available._

## Similar Questions

- [最长递增子序列](https://leetcode.cn/problems/longest-increasing-subsequence/) (Medium)
- [统计特殊四元组](https://leetcode.cn/problems/count-special-quadruplets/) (Easy)
- [统计数组中好三元组数目](https://leetcode.cn/problems/count-good-triplets-in-an-array/) (Hard)
- [统计上升四元组](https://leetcode.cn/problems/count-increasing-quadruplets/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def increasingTriplet(self, nums: list[int]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool increasingTriplet(vector<int>& nums) {
        
    }
};
```
