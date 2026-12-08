---
id: "90"
slug: "subsets-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","array","backtracking"]
ac_rate: 63.95388544110224
likes: 1377
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/subsets-ii/"
leetcode_com_url: "https://leetcode.com/problems/subsets-ii/"
---

# 90. 子集 II / Subsets II

## 中文题目

给你一个整数数组 `nums` ，其中可能包含重复元素，请你返回该数组所有可能的 子集（幂集）。

解集 **不能** 包含重复的子集。返回的解集中，子集可以按 **任意顺序** 排列。

**示例 1：**

```
输入：nums = [1,2,2]
输出：[[],[1],[1,2],[1,2,2],[2],[2,2]]
```

**示例 2：**

```
输入：nums = [0]
输出：[[],[0]]
```

**提示：**

- `1 <= nums.length <= 10`
- `-10 <= nums[i] <= 10`

## English Statement

Given an integer array `nums` that may contain duplicates, return *all possible* *subsets* *(the power set)*.

The solution set **must not** contain duplicate subsets. Return the solution in **any order**.

**Example 1:**

```
Input: nums = [1,2,2]
Output: [[],[1],[1,2],[1,2,2],[2],[2,2]]
```

**Example 2:**

```
Input: nums = [0]
Output: [[],[0]]
```

**Constraints:**

- `1 <= nums.length <= 10`
- `-10 <= nums[i] <= 10`

## Hints

_No hints available._

## Similar Questions

- [子集](https://leetcode.cn/problems/subsets/) (Medium)
- [从子集的和还原数组](https://leetcode.cn/problems/find-array-given-subset-sums/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<int>> subsetsWithDup(vector<int>& nums) {
        
    }
};
```
