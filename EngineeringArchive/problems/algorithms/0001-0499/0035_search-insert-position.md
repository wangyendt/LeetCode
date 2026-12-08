---
id: "35"
slug: "search-insert-position"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","binary-search"]
ac_rate: 50.101009461110166
likes: 2746
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/search-insert-position/"
leetcode_com_url: "https://leetcode.com/problems/search-insert-position/"
---

# 35. 搜索插入位置 / Search Insert Position

## 中文题目

给定一个排序数组和一个目标值，在数组中找到目标值，并返回其索引。如果目标值不存在于数组中，返回它将会被按顺序插入的位置。

请必须使用时间复杂度为 `O(log n)` 的算法。

**示例 1:**

```
输入: nums = [1,3,5,6], target = 5
输出: 2
```

**示例 2:**

```
输入: nums = [1,3,5,6], target = 2
输出: 1
```

**示例 3:**

```
输入: nums = [1,3,5,6], target = 7
输出: 4
```

**提示:**

- `1 <= nums.length <= 104`
- `-104 <= nums[i] <= 104`
- `nums` 为 **无重复元素** 的 **升序** 排列数组
- `-104 <= target <= 104`

## English Statement

Given a sorted array of distinct integers and a target value, return the index if the target is found. If not, return the index where it would be if it were inserted in order.

You must write an algorithm with `O(log n)` runtime complexity.

**Example 1:**

```
Input: nums = [1,3,5,6], target = 5
Output: 2
```

**Example 2:**

```
Input: nums = [1,3,5,6], target = 2
Output: 1
```

**Example 3:**

```
Input: nums = [1,3,5,6], target = 7
Output: 4
```

**Constraints:**

- `1 <= nums.length <= 104`
- `-104 <= nums[i] <= 104`
- `nums` contains **distinct** values sorted in **ascending** order.
- `-104 <= target <= 104`

## Hints

_No hints available._

## Similar Questions

- [第一个错误的版本](https://leetcode.cn/problems/first-bad-version/) (Easy)
- [超过阈值的最少操作数 I](https://leetcode.cn/problems/minimum-operations-to-exceed-threshold-value-i/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int searchInsert(vector<int>& nums, int target) {
        
    }
};
```
