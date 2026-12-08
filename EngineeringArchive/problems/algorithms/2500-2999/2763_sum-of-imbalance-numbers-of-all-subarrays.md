---
id: "2763"
slug: "sum-of-imbalance-numbers-of-all-subarrays"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","hash-table","enumeration"]
ac_rate: 63.01466690227956
likes: 21
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/sum-of-imbalance-numbers-of-all-subarrays/"
leetcode_com_url: "https://leetcode.com/problems/sum-of-imbalance-numbers-of-all-subarrays/"
---

# 2763. 所有子数组中不平衡数字之和 / Sum of Imbalance Numbers of All Subarrays

## 中文题目

一个长度为 `n` 下标从 **0** 开始的整数数组 `arr` 的 **不平衡数字** 定义为，在 `sarr = sorted(arr)` 数组中，满足以下条件的下标数目：

- `0 <= i < n - 1` ，和
- `sarr[i+1] - sarr[i] > 1`

这里，`sorted(arr)` 表示将数组 `arr` 排序后得到的数组。

给你一个下标从 **0** 开始的整数数组 `nums` ，请你返回它所有 **子数组** 的 **不平衡数字** 之和。

子数组指的是一个数组中连续一段 **非空** 的元素序列。

**示例 1：**

```
输入：nums = [2,3,1,4]
输出：3
解释：总共有 3 个子数组有非 0 不平衡数字：
- 子数组 [3, 1] ，不平衡数字为 1 。
- 子数组 [3, 1, 4] ，不平衡数字为 1 。
- 子数组 [1, 4] ，不平衡数字为 1 。
其他所有子数组的不平衡数字都是 0 ，所以所有子数组的不平衡数字之和为 3 。
```

**示例 2：**

```
输入：nums = [1,3,3,3,5]
输出：8
解释：总共有 7 个子数组有非 0 不平衡数字：
- 子数组 [1, 3] ，不平衡数字为 1 。
- 子数组 [1, 3, 3] ，不平衡数字为 1 。
- 子数组 [1, 3, 3, 3] ，不平衡数字为 1 。
- 子数组 [1, 3, 3, 3, 5] ，不平衡数字为 2 。
- 子数组 [3, 3, 3, 5] ，不平衡数字为 1 。
- 子数组 [3, 3, 5] ，不平衡数字为 1 。
- 子数组 [3, 5] ，不平衡数字为 1 。
其他所有子数组的不平衡数字都是 0 ，所以所有子数组的不平衡数字之和为 8 。
```

**提示：**

- `1 <= nums.length <= 1000`
- `1 <= nums[i] <= nums.length`

## English Statement

The **imbalance number** of a **0-indexed** integer array `arr` of length `n` is defined as the number of indices in `sarr = sorted(arr)` such that:

- `0 <= i < n - 1`, and
- `sarr[i+1] - sarr[i] > 1`

Here, `sorted(arr)` is the function that returns the sorted version of `arr`.

Given a **0-indexed** integer array `nums`, return *the **sum of imbalance numbers** of all its **subarrays***.

A **subarray** is a contiguous **non-empty** sequence of elements within an array.

**Example 1:**

```
Input: nums = [2,3,1,4]
Output: 3
Explanation: There are 3 subarrays with non-zero imbalance numbers:
- Subarray [3, 1] with an imbalance number of 1.
- Subarray [3, 1, 4] with an imbalance number of 1.
- Subarray [1, 4] with an imbalance number of 1.
The imbalance number of all other subarrays is 0. Hence, the sum of imbalance numbers of all the subarrays of nums is 3. 
```

**Example 2:**

```
Input: nums = [1,3,3,3,5]
Output: 8
Explanation: There are 7 subarrays with non-zero imbalance numbers:
- Subarray [1, 3] with an imbalance number of 1.
- Subarray [1, 3, 3] with an imbalance number of 1.
- Subarray [1, 3, 3, 3] with an imbalance number of 1.
- Subarray [1, 3, 3, 3, 5] with an imbalance number of 2. 
- Subarray [3, 3, 3, 5] with an imbalance number of 1. 
- Subarray [3, 3, 5] with an imbalance number of 1.
- Subarray [3, 5] with an imbalance number of 1.
The imbalance number of all other subarrays is 0. Hence, the sum of imbalance numbers of all the subarrays of nums is 8. 
```

**Constraints:**

- `1 <= nums.length <= 1000`
- `1 <= nums[i] <= nums.length`

## Hints

- Iterate over all subarrays in a nested fashion. Namely, for each left endpoint, start from nums\[left\] and add elements nums\[left + 1\], nums\[left + 2\], etc.
- To keep track of the imbalance value, maintain a set of added elements.
- Increment the imbalance value whenever a new number is not adjacent (+/- 1) to other old numbers. For example, when you add 3 to \[1, 5\], or when you add 5 to \[1, 3\]. For a formal proof, consider three cases: new value is (i) largest, (ii) smallest, (iii) between two old numbers.
- Decrement the imbalance value whenever a new number is adjacent (+/- 1) to two old numbers. For example, when you add 3 to \[2, 4\]. The imbalance value does not change in the case of one adjacent old number.

## Similar Questions

- [统计中位数为 K 的子数组](https://leetcode.cn/problems/count-subarrays-with-median-k/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def sumImbalanceNumbers(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int sumImbalanceNumbers(vector<int>& nums) {
        
    }
};
```
