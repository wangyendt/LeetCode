---
id: "47"
slug: "permutations-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","backtracking","sorting"]
ac_rate: 66.77336736380553
likes: 1827
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/permutations-ii/"
leetcode_com_url: "https://leetcode.com/problems/permutations-ii/"
---

# 47. 全排列 II / Permutations II

## 中文题目

给定一个可包含重复数字的序列 `nums` ，***按任意顺序*** 返回所有不重复的全排列。

**示例 1：**

```
输入：nums = [1,1,2]
输出：
[[1,1,2],
 [1,2,1],
 [2,1,1]]
```

**示例 2：**

```
输入：nums = [1,2,3]
输出：[[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]
```

**提示：**

- `1 <= nums.length <= 8`
- `-10 <= nums[i] <= 10`

## English Statement

Given a collection of numbers, `nums`, that might contain duplicates, return *all possible unique permutations **in any order**.*

**Example 1:**

```
Input: nums = [1,1,2]
Output:
[[1,1,2],
 [1,2,1],
 [2,1,1]]
```

**Example 2:**

```
Input: nums = [1,2,3]
Output: [[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]
```

**Constraints:**

- `1 <= nums.length <= 8`
- `-10 <= nums[i] <= 10`

## Hints

_No hints available._

## Similar Questions

- [下一个排列](https://leetcode.cn/problems/next-permutation/) (Medium)
- [全排列](https://leetcode.cn/problems/permutations/) (Medium)
- [回文排列 II](https://leetcode.cn/problems/palindrome-permutation-ii/) (Medium)
- [平方数组的数目](https://leetcode.cn/problems/number-of-squareful-arrays/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<int>> permuteUnique(vector<int>& nums) {
        
    }
};
```
