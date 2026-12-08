---
id: "2161"
slug: "partition-array-according-to-given-pivot"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","two-pointers","simulation"]
ac_rate: 85.97248448880497
likes: 49
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/partition-array-according-to-given-pivot/"
leetcode_com_url: "https://leetcode.com/problems/partition-array-according-to-given-pivot/"
---

# 2161. 根据给定数字划分数组 / Partition Array According to Given Pivot

## 中文题目

给你一个下标从 **0** 开始的整数数组 `nums` 和一个整数 `pivot` 。请你将 `nums` 重新排列，使得以下条件均成立：

- 所有小于 `pivot` 的元素都出现在所有大于 `pivot` 的元素 **之前** 。
- 所有等于 `pivot` 的元素都出现在小于和大于 `pivot` 的元素 **中间** 。
- 小于 `pivot` 的元素之间和大于 `pivot` 的元素之间的 **相对顺序** 不发生改变。

  - 更正式的，考虑每一对 `pi`，`pj` ，`pi` 是初始时位置 `i` 元素的新位置，`pj` 是初始时位置 `j` 元素的新位置。如果 `i < j` 且两个元素 **都** 小于（或大于）`pivot`，那么 `pi < pj` 。

请你返回重新排列 `nums` 数组后的结果数组。

**示例 1：**

```
输入：nums = [9,12,5,10,14,3,10], pivot = 10
输出：[9,5,3,10,10,12,14]
解释：
元素 9 ，5 和 3 小于 pivot ，所以它们在数组的最左边。
元素 12 和 14 大于 pivot ，所以它们在数组的最右边。
小于 pivot 的元素的相对位置和大于 pivot 的元素的相对位置分别为 [9, 5, 3] 和 [12, 14] ，它们在结果数组中的相对顺序需要保留。
```

**示例 2：**

```
输入：nums = [-3,4,3,2], pivot = 2
输出：[-3,2,4,3]
解释：
元素 -3 小于 pivot ，所以在数组的最左边。
元素 4 和 3 大于 pivot ，所以它们在数组的最右边。
小于 pivot 的元素的相对位置和大于 pivot 的元素的相对位置分别为 [-3] 和 [4, 3] ，它们在结果数组中的相对顺序需要保留。
```

**提示：**

- `1 <= nums.length <= 105`
- `-106 <= nums[i] <= 106`
- `pivot` 等于 `nums` 中的一个元素。

## English Statement

You are given a **0-indexed** integer array `nums` and an integer `pivot`. Rearrange `nums` such that the following conditions are satisfied:

- Every element less than `pivot` appears **before** every element greater than `pivot`.
- Every element equal to `pivot` appears **in between** the elements less than and greater than `pivot`.
- The **relative order** of the elements less than `pivot` and the elements greater than `pivot` is maintained.

  - More formally, consider every `pi`, `pj` where `pi` is the new position of the `ith` element and `pj` is the new position of the `jth` element. If `i < j` and **both** elements are smaller (*or larger*) than `pivot`, then `pi < pj`.

Return `nums` *after the rearrangement.*

**Example 1:**

```
Input: nums = [9,12,5,10,14,3,10], pivot = 10
Output: [9,5,3,10,10,12,14]
Explanation: 
The elements 9, 5, and 3 are less than the pivot so they are on the left side of the array.
The elements 12 and 14 are greater than the pivot so they are on the right side of the array.
The relative ordering of the elements less than and greater than pivot is also maintained. [9, 5, 3] and [12, 14] are the respective orderings.
```

**Example 2:**

```
Input: nums = [-3,4,3,2], pivot = 2
Output: [-3,2,4,3]
Explanation: 
The element -3 is less than the pivot so it is on the left side of the array.
The elements 4 and 3 are greater than the pivot so they are on the right side of the array.
The relative ordering of the elements less than and greater than pivot is also maintained. [-3] and [4, 3] are the respective orderings.
```

**Constraints:**

- `1 <= nums.length <= 105`
- `-106 <= nums[i] <= 106`
- `pivot` equals to an element of `nums`.

## Hints

- Could you put the elements smaller than the pivot and greater than the pivot in a separate list as in the sequence that they occur?
- With the separate lists generated, could you then generate the result?

## Similar Questions

- [分隔链表](https://leetcode.cn/problems/partition-list/) (Medium)
- [按符号重排数组](https://leetcode.cn/problems/rearrange-array-elements-by-sign/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def pivotArray(self, nums: List[int], pivot: int) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> pivotArray(vector<int>& nums, int pivot) {
        
    }
};
```
