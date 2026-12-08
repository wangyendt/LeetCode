---
id: "2441"
slug: "largest-positive-integer-that-exists-with-its-negative"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","two-pointers","sorting"]
ac_rate: 74.26705684712513
likes: 76
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/largest-positive-integer-that-exists-with-its-negative/"
leetcode_com_url: "https://leetcode.com/problems/largest-positive-integer-that-exists-with-its-negative/"
---

# 2441. 与对应负数同时存在的最大正整数 / Largest Positive Integer That Exists With Its Negative

## 中文题目

给你一个 **不包含** 任何零的整数数组 `nums` ，找出自身与对应的负数都在数组中存在的最大正整数 `k` 。

返回正整数 `k` ，如果不存在这样的整数，返回 `-1` 。

**示例 1：**

```
输入：nums = [-1,2,-3,3]
输出：3
解释：3 是数组中唯一一个满足题目要求的 k 。
```

**示例 2：**

```
输入：nums = [-1,10,6,7,-7,1]
输出：7
解释：数组中存在 1 和 7 对应的负数，7 的值更大。
```

**示例 3：**

```
输入：nums = [-10,8,6,7,-2,-3]
输出：-1
解释：不存在满足题目要求的 k ，返回 -1 。
```

**提示：**

- `1 <= nums.length <= 1000`
- `-1000 <= nums[i] <= 1000`
- `nums[i] != 0`

## English Statement

Given an integer array `nums` that **does not contain** any zeros, find **the largest positive** integer `k` such that `-k` also exists in the array.

Return *the positive integer* `k`. If there is no such integer, return `-1`.

**Example 1:**

```
Input: nums = [-1,2,-3,3]
Output: 3
Explanation: 3 is the only valid k we can find in the array.
```

**Example 2:**

```
Input: nums = [-1,10,6,7,-7,1]
Output: 7
Explanation: Both 1 and 7 have their corresponding negative values in the array. 7 has a larger value.
```

**Example 3:**

```
Input: nums = [-10,8,6,7,-2,-3]
Output: -1
Explanation: There is no a single valid k, we return -1.
```

**Constraints:**

- `1 <= nums.length <= 1000`
- `-1000 <= nums[i] <= 1000`
- `nums[i] != 0`

## Hints

- What data structure can help you to determine if an element exists?
- Would a hash table help?

## Similar Questions

- [两数之和](https://leetcode.cn/problems/two-sum/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def findMaxK(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int findMaxK(vector<int>& nums) {
        
    }
};
```
