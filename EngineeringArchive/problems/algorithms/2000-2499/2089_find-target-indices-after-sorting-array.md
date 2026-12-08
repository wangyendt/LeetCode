---
id: "2089"
slug: "find-target-indices-after-sorting-array"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","binary-search","sorting"]
ac_rate: 79.22781234735702
likes: 65
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/find-target-indices-after-sorting-array/"
leetcode_com_url: "https://leetcode.com/problems/find-target-indices-after-sorting-array/"
---

# 2089. 找出数组排序后的目标下标 / Find Target Indices After Sorting Array

## 中文题目

给你一个下标从 **0** 开始的整数数组 `nums` 以及一个目标元素 `target` 。

**目标下标** 是一个满足 `nums[i] == target` 的下标 `i` 。

将 `nums` 按 **非递减** 顺序排序后，返回由 `nums` 中目标下标组成的列表。如果不存在目标下标，返回一个 **空** 列表。返回的列表必须按 **递增** 顺序排列。

**示例 1：**

```
输入：nums = [1,2,5,2,3], target = 2
输出：[1,2]
解释：排序后，nums 变为 [1,2,2,3,5] 。
满足 nums[i] == 2 的下标是 1 和 2 。
```

**示例 2：**

```
输入：nums = [1,2,5,2,3], target = 3
输出：[3]
解释：排序后，nums 变为 [1,2,2,3,5] 。
满足 nums[i] == 3 的下标是 3 。
```

**示例 3：**

```
输入：nums = [1,2,5,2,3], target = 5
输出：[4]
解释：排序后，nums 变为 [1,2,2,3,5] 。
满足 nums[i] == 5 的下标是 4 。
```

**示例 4：**

```
输入：nums = [1,2,5,2,3], target = 4
输出：[]
解释：nums 中不含值为 4 的元素。
```

**提示：**

- `1 <= nums.length <= 100`
- `1 <= nums[i], target <= 100`

## English Statement

You are given a **0-indexed** integer array `nums` and a target element `target`.

A **target index** is an index `i` such that `nums[i] == target`.

Return *a list of the target indices of* `nums` after *sorting* `nums` *in **non-decreasing** order*. If there are no target indices, return *an **empty** list*. The returned list must be sorted in **increasing** order.

**Example 1:**

```
Input: nums = [1,2,5,2,3], target = 2
Output: [1,2]
Explanation: After sorting, nums is [1,2,2,3,5].
The indices where nums[i] == 2 are 1 and 2.
```

**Example 2:**

```
Input: nums = [1,2,5,2,3], target = 3
Output: [3]
Explanation: After sorting, nums is [1,2,2,3,5].
The index where nums[i] == 3 is 3.
```

**Example 3:**

```
Input: nums = [1,2,5,2,3], target = 5
Output: [4]
Explanation: After sorting, nums is [1,2,2,3,5].
The index where nums[i] == 5 is 4.
```

**Constraints:**

- `1 <= nums.length <= 100`
- `1 <= nums[i], target <= 100`

## Hints

- Try "sorting" the array first.
- Now find all indices in the array whose values are equal to target.

## Similar Questions

- [在排序数组中查找元素的第一个和最后一个位置](https://leetcode.cn/problems/find-first-and-last-position-of-element-in-sorted-array/) (Medium)
- [数组序号转换](https://leetcode.cn/problems/rank-transform-of-an-array/) (Easy)
- [查找包含给定字符的单词](https://leetcode.cn/problems/find-words-containing-character/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def targetIndices(self, nums: list[int], target: int) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> targetIndices(vector<int>& nums, int target) {
        
    }
};
```
