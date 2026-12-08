---
id: "2909"
slug: "minimum-sum-of-mountain-triplets-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","prefix-sum"]
ac_rate: 60.314496601219474
likes: 56
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-sum-of-mountain-triplets-ii/"
leetcode_com_url: "https://leetcode.com/problems/minimum-sum-of-mountain-triplets-ii/"
---

# 2909. 元素和最小的山形三元组 II / Minimum Sum of Mountain Triplets II

## 中文题目

给你一个下标从 **0** 开始的整数数组 `nums` 。

如果下标三元组 `(i, j, k)` 满足下述全部条件，则认为它是一个 **山形三元组** ：

- `i < j < k`
- `nums[i] < nums[j]` 且 `nums[k] < nums[j]`

请你找出 `nums` 中 **元素和最小** 的山形三元组，并返回其 **元素和** 。如果不存在满足条件的三元组，返回 `-1` 。

**示例 1：**

```
输入：nums = [8,6,1,5,3]
输出：9
解释：三元组 (2, 3, 4) 是一个元素和等于 9 的山形三元组，因为： 
- 2 < 3 < 4
- nums[2] < nums[3] 且 nums[4] < nums[3]
这个三元组的元素和等于 nums[2] + nums[3] + nums[4] = 9 。可以证明不存在元素和小于 9 的山形三元组。
```

**示例 2：**

```
输入：nums = [5,4,8,7,10,2]
输出：13
解释：三元组 (1, 3, 5) 是一个元素和等于 13 的山形三元组，因为： 
- 1 < 3 < 5 
- nums[1] < nums[3] 且 nums[5] < nums[3]
这个三元组的元素和等于 nums[1] + nums[3] + nums[5] = 13 。可以证明不存在元素和小于 13 的山形三元组。
```

**示例 3：**

```
输入：nums = [6,5,4,3,4,5]
输出：-1
解释：可以证明 nums 中不存在山形三元组。
```

**提示：**

- `3 <= nums.length <= 105`
- `1 <= nums[i] <= 108`

## English Statement

You are given a **0-indexed** array `nums` of integers.

A triplet of indices `(i, j, k)` is a **mountain** if:

- `i < j < k`
- `nums[i] < nums[j]` and `nums[k] < nums[j]`

Return *the **minimum possible sum** of a mountain triplet of* `nums`. *If no such triplet exists, return* `-1`.

**Example 1:**

```
Input: nums = [8,6,1,5,3]
Output: 9
Explanation: Triplet (2, 3, 4) is a mountain triplet of sum 9 since: 
- 2 < 3 < 4
- nums[2] < nums[3] and nums[4] < nums[3]
And the sum of this triplet is nums[2] + nums[3] + nums[4] = 9. It can be shown that there are no mountain triplets with a sum of less than 9.
```

**Example 2:**

```
Input: nums = [5,4,8,7,10,2]
Output: 13
Explanation: Triplet (1, 3, 5) is a mountain triplet of sum 13 since: 
- 1 < 3 < 5
- nums[1] < nums[3] and nums[5] < nums[3]
And the sum of this triplet is nums[1] + nums[3] + nums[5] = 13. It can be shown that there are no mountain triplets with a sum of less than 13.
```

**Example 3:**

```
Input: nums = [6,5,4,3,4,5]
Output: -1
Explanation: It can be shown that there are no mountain triplets in nums.
```

**Constraints:**

- `3 <= nums.length <= 105`
- `1 <= nums[i] <= 108`

## Hints

- If you fix index `j`, `i` will be the smallest integer to the left of `j`, and `k` the largest integer to the right of `j`.
- To find `i` and `k`, preprocess the prefix minimum array `prefix_min[i] = min(nums[0], nums[1], ..., nums[i])`, and the suffix minimum array `suffix_min[i] = min(nums[i], nums[i + 1], ..., nums[i - 1])`.

## Similar Questions

- [三数之和](https://leetcode.cn/problems/3sum/) (Medium)
- [有序三元组中的最大值 II](https://leetcode.cn/problems/maximum-value-of-an-ordered-triplet-ii/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minimumSum(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumSum(vector<int>& nums) {
        
    }
};
```
