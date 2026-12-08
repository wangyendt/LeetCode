---
id: "46"
slug: "permutations"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","backtracking"]
ac_rate: 79.98404511571609
likes: 3409
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/permutations/"
leetcode_com_url: "https://leetcode.com/problems/permutations/"
---

# 46. 全排列 / Permutations

## 中文题目

给定一个不含重复数字的数组 `nums` ，返回其 *所有可能的全排列* 。你可以 **按任意顺序** 返回答案。

**示例 1：**

```
输入：nums = [1,2,3]
输出：[[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]
```

**示例 2：**

```
输入：nums = [0,1]
输出：[[0,1],[1,0]]
```

**示例 3：**

```
输入：nums = [1]
输出：[[1]]
```

**提示：**

- `1 <= nums.length <= 6`
- `-10 <= nums[i] <= 10`
- `nums` 中的所有整数 **互不相同**

## English Statement

Given an array `nums` of distinct integers, return all the possible permutations. You can return the answer in **any order**.

**Example 1:**

```
Input: nums = [1,2,3]
Output: [[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]
```

**Example 2:**

```
Input: nums = [0,1]
Output: [[0,1],[1,0]]
```

**Example 3:**

```
Input: nums = [1]
Output: [[1]]
```

**Constraints:**

- `1 <= nums.length <= 6`
- `-10 <= nums[i] <= 10`
- All the integers of `nums` are **unique**.

## Hints

_No hints available._

## Similar Questions

- [下一个排列](https://leetcode.cn/problems/next-permutation/) (Medium)
- [全排列 II](https://leetcode.cn/problems/permutations-ii/) (Medium)
- [排列序列](https://leetcode.cn/problems/permutation-sequence/) (Hard)
- [组合](https://leetcode.cn/problems/combinations/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<int>> permute(vector<int>& nums) {
        
    }
};
```
