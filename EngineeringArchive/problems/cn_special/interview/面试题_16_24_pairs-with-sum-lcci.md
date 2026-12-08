---
id: "面试题 16.24"
slug: "pairs-with-sum-lcci"
difficulty: "Medium"
category: "LCCI"
tags: ["array","hash-table","two-pointers","counting","sorting"]
ac_rate: 50.91645254224091
likes: 75
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/pairs-with-sum-lcci/"
leetcode_com_url: "https://leetcode.com/problems/pairs-with-sum-lcci/"
---

# 面试题 16.24. 数对和 / Pairs With Sum LCCI

## 中文题目

设计一个算法，找出数组中两数之和为指定值的所有整数对。一个数只能属于一个数对。

**示例 1：**

```
输入：nums = [5,6,5], target = 11
输出：[[5,6]]
```

**示例 2：**

```
输入：nums = [5,6,5,6], target = 11
输出：[[5,6],[5,6]]
```

**提示：**

- `nums.length <= 100000`
- `-105 <= nums[i], target <= 105`

## English Statement

Design an algorithm to find all pairs of integers within an array which sum to a specified value.

**Example 1:**

```
Input: nums = [5,6,5], target = 11
Output: [[5,6]]
```

**Example 2:**

```
Input: nums = [5,6,5,6], target = 11
Output: [[5,6],[5,6]]
```

**Note:**

- `nums.length <= 100000`
- `-10^5 <= nums[i], target <= 10^5`

## Hints

- 从蛮力解法开始。运行复杂度是什么？解决这个问题的最佳时间是什么？
- 我们可以用散列表使它更快吗?
- 如果数组有序呢？
- 如果我们对数组进行排序，那么就可以对数字进行重复的二进制搜索。如果数组是有序的呢？我们能否在O(N)时间和O(1)空间中求解这个问题？

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def pairSums(self, nums: List[int], target: int) -> List[List[int]]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<int>> pairSums(vector<int>& nums, int target) {
        
    }
};
```
