---
id: "2772"
slug: "apply-operations-to-make-all-array-elements-equal-to-zero"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","prefix-sum"]
ac_rate: 38.93889976081757
likes: 54
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/apply-operations-to-make-all-array-elements-equal-to-zero/"
leetcode_com_url: "https://leetcode.com/problems/apply-operations-to-make-all-array-elements-equal-to-zero/"
---

# 2772. 使数组中的所有元素都等于零 / Apply Operations to Make All Array Elements Equal to Zero

## 中文题目

给你一个下标从 **0** 开始的整数数组 `nums` 和一个正整数 `k` 。

你可以对数组执行下述操作 **任意次** ：

- 从数组中选出长度为 `k` 的 **任一** 子数组，并将子数组中每个元素都 **减去** `1` 。

如果你可以使数组中的所有元素都等于 `0` ，返回 `true` ；否则，返回 `false` 。

**子数组** 是数组中的一个非空连续元素序列。

**示例 1：**

```
输入：nums = [2,2,3,1,1,0], k = 3
输出：true
解释：可以执行下述操作：
- 选出子数组 [2,2,3] ，执行操作后，数组变为 nums = [1,1,2,1,1,0] 。
- 选出子数组 [2,1,1] ，执行操作后，数组变为 nums = [1,1,1,0,0,0] 。
- 选出子数组 [1,1,1] ，执行操作后，数组变为 nums = [0,0,0,0,0,0] 。
```

**示例 2：**

```
输入：nums = [1,3,1,1], k = 2
输出：false
解释：无法使数组中的所有元素等于 0 。
```

**提示：**

- `1 <= k <= nums.length <= 105`
- `0 <= nums[i] <= 106`

## English Statement

You are given a **0-indexed** integer array `nums` and a positive integer `k`.

You can apply the following operation on the array **any** number of times:

- Choose **any** subarray of size `k` from the array and **decrease** all its elements by `1`.

Return `true` *if you can make all the array elements equal to* `0`*, or* `false` *otherwise*.

A **subarray** is a contiguous non-empty part of an array.

**Example 1:**

```
Input: nums = [2,2,3,1,1,0], k = 3
Output: true
Explanation: We can do the following operations:
- Choose the subarray [2,2,3]. The resulting array will be nums = [1,1,2,1,1,0].
- Choose the subarray [2,1,1]. The resulting array will be nums = [1,1,1,0,0,0].
- Choose the subarray [1,1,1]. The resulting array will be nums = [0,0,0,0,0,0].
```

**Example 2:**

```
Input: nums = [1,3,1,1], k = 2
Output: false
Explanation: It is not possible to make all the array elements equal to 0.
```

**Constraints:**

- `1 <= k <= nums.length <= 105`
- `0 <= nums[i] <= 106`

## Hints

- In case it is possible, then how can you do the operations? which subarrays do you choose and in what order?
- The order of the chosen subarrays should be from the left to the right of the array

## Similar Questions

- [连续的子数组和](https://leetcode.cn/problems/continuous-subarray-sum/) (Medium)
- [大小为 K 且平均值大于等于阈值的子数组数目](https://leetcode.cn/problems/number-of-sub-arrays-of-size-k-and-average-greater-than-or-equal-to-threshold/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def checkArray(self, nums: List[int], k: int) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool checkArray(vector<int>& nums, int k) {
        
    }
};
```
