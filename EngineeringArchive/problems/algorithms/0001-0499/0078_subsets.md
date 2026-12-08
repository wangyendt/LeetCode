---
id: "78"
slug: "subsets"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","array","backtracking"]
ac_rate: 81.69011790099574
likes: 2707
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/subsets/"
leetcode_com_url: "https://leetcode.com/problems/subsets/"
---

# 78. 子集 / Subsets

## 中文题目

给你一个整数数组 `nums` ，数组中的元素 **互不相同** 。返回该数组所有可能的子集（幂集）。

解集 **不能** 包含重复的子集。你可以按 **任意顺序** 返回解集。

**示例 1：**

```
输入：nums = [1,2,3]
输出：[[],[1],[2],[1,2],[3],[1,3],[2,3],[1,2,3]]
```

**示例 2：**

```
输入：nums = [0]
输出：[[],[0]]
```

**提示：**

- `1 <= nums.length <= 10`
- `-10 <= nums[i] <= 10`
- `nums` 中的所有元素 **互不相同**

## English Statement

Given an integer array `nums` of **unique** elements, return *all possible* *subsets* *(the power set)*.

The solution set **must not** contain duplicate subsets. Return the solution in **any order**.

**Example 1:**

```
Input: nums = [1,2,3]
Output: [[],[1],[2],[1,2],[3],[1,3],[2,3],[1,2,3]]
```

**Example 2:**

```
Input: nums = [0]
Output: [[],[0]]
```

**Constraints:**

- `1 <= nums.length <= 10`
- `-10 <= nums[i] <= 10`
- All the numbers of `nums` are **unique**.

## Hints

_No hints available._

## Similar Questions

- [子集 II](https://leetcode.cn/problems/subsets-ii/) (Medium)
- [列举单词的全部缩写](https://leetcode.cn/problems/generalized-abbreviation/) (Medium)
- [字母大小写全排列](https://leetcode.cn/problems/letter-case-permutation/) (Medium)
- [从子集的和还原数组](https://leetcode.cn/problems/find-array-given-subset-sums/) (Hard)
- [统计按位或能得到最大值的子集数目](https://leetcode.cn/problems/count-number-of-maximum-bitwise-or-subsets/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<int>> subsets(vector<int>& nums) {
        
    }
};
```
