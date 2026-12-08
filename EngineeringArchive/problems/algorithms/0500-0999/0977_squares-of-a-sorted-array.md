---
id: "977"
slug: "squares-of-a-sorted-array"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","two-pointers","sorting"]
ac_rate: 68.26357165733201
likes: 1203
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/squares-of-a-sorted-array/"
leetcode_com_url: "https://leetcode.com/problems/squares-of-a-sorted-array/"
---

# 977. 有序数组的平方 / Squares of a Sorted Array

## 中文题目

给你一个按 **非递减顺序** 排序的整数数组 `nums`，返回 **每个数字的平方** 组成的新数组，要求也按 **非递减顺序** 排序。

**示例 1：**

```
输入：nums = [-4,-1,0,3,10]
输出：[0,1,9,16,100]
解释：平方后，数组变为 [16,1,0,9,100]
排序后，数组变为 [0,1,9,16,100]
```

**示例 2：**

```
输入：nums = [-7,-3,2,3,11]
输出：[4,9,9,49,121]
```

**提示：**

- `1 <= nums.length <= 104`
- `-104 <= nums[i] <= 104`
- `nums` 已按 **非递减顺序** 排序

**进阶：**

- 请你设计时间复杂度为 `O(n)` 的算法解决本问题

## English Statement

Given an integer array `nums` sorted in **non-decreasing** order, return *an array of **the squares of each number** sorted in non-decreasing order*.

**Example 1:**

```
Input: nums = [-4,-1,0,3,10]
Output: [0,1,9,16,100]
Explanation: After squaring, the array becomes [16,1,0,9,100].
After sorting, it becomes [0,1,9,16,100].
```

**Example 2:**

```
Input: nums = [-7,-3,2,3,11]
Output: [4,9,9,49,121]
```

**Constraints:**

- `1 <= nums.length <= 104`
- `-104 <= nums[i] <= 104`
- `nums` is sorted in **non-decreasing** order.

**Follow up:** Squaring each element and sorting the new array is very trivial, could you find an `O(n)` solution using a different approach?

## Hints

_No hints available._

## Similar Questions

- [合并两个有序数组](https://leetcode.cn/problems/merge-sorted-array/) (Easy)
- [有序转化数组](https://leetcode.cn/problems/sort-transformed-array/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> sortedSquares(vector<int>& nums) {
        
    }
};
```
