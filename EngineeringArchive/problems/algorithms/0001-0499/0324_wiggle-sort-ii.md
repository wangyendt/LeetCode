---
id: "324"
slug: "wiggle-sort-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","divide-and-conquer","quickselect","sorting"]
ac_rate: 41.69795534173508
likes: 637
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/wiggle-sort-ii/"
leetcode_com_url: "https://leetcode.com/problems/wiggle-sort-ii/"
---

# 324. 摆动排序 II / Wiggle Sort II

## 中文题目

给你一个整数数组 `nums`，将它重新排列成 `nums[0] < nums[1] > nums[2] < nums[3]...` 的顺序。

你可以假设所有输入数组都可以得到满足题目要求的结果。

**示例 1：**

```
输入：nums = [1,5,1,1,6,4]
输出：[1,6,1,5,1,4]
解释：[1,4,1,5,1,6] 同样是符合题目要求的结果，可以被判题程序接受。
```

**示例 2：**

```
输入：nums = [1,3,2,2,3,1]
输出：[2,3,1,3,1,2]
```

**提示：**

- `1 <= nums.length <= 5 * 104`
- `0 <= nums[i] <= 5000`
- 题目数据保证，对于给定的输入 `nums` ，总能产生满足题目要求的结果

**进阶：**你能用 O(n) 时间复杂度和 / 或原地 O(1) 额外空间来实现吗？

## English Statement

Given an integer array `nums`, reorder it such that `nums[0] < nums[1] > nums[2] < nums[3]...`.

You may assume the input array always has a valid answer.

**Example 1:**

```
Input: nums = [1,5,1,1,6,4]
Output: [1,6,1,5,1,4]
Explanation: [1,4,1,5,1,6] is also accepted.
```

**Example 2:**

```
Input: nums = [1,3,2,2,3,1]
Output: [2,3,1,3,1,2]
```

**Constraints:**

- `1 <= nums.length <= 5 * 104`
- `0 <= nums[i] <= 5000`
- It is guaranteed that there will be an answer for the given input `nums`.

**Follow Up:** Can you do it in `O(n)` time and/or **in-place** with `O(1)` extra space?

## Hints

_No hints available._

## Similar Questions

- [颜色分类](https://leetcode.cn/problems/sort-colors/) (Medium)
- [数组中的第K个最大元素](https://leetcode.cn/problems/kth-largest-element-in-an-array/) (Medium)
- [摆动排序](https://leetcode.cn/problems/wiggle-sort/) (Medium)
- [构造元素不等于两相邻元素平均值的数组](https://leetcode.cn/problems/array-with-elements-not-equal-to-average-of-neighbors/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def wiggleSort(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    void wiggleSort(vector<int>& nums) {
        
    }
};
```
