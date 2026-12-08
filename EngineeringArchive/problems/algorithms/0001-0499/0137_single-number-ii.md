---
id: "137"
slug: "single-number-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","array"]
ac_rate: 72.56705763434441
likes: 1390
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/single-number-ii/"
leetcode_com_url: "https://leetcode.com/problems/single-number-ii/"
---

# 137. 只出现一次的数字 II / Single Number II

## 中文题目

给你一个整数数组 `nums` ，除某个元素仅出现 **一次** 外，其余每个元素都恰出现 **三次 。**请你找出并返回那个只出现了一次的元素。

你必须设计并实现线性时间复杂度的算法且使用常数级空间来解决此问题。

**示例 1：**

```
输入：nums = [2,2,3,2]
输出：3
```

**示例 2：**

```
输入：nums = [0,1,0,1,0,1,99]
输出：99
```

**提示：**

- `1 <= nums.length <= 3 * 104`
- `-231 <= nums[i] <= 231 - 1`
- `nums` 中，除某个元素仅出现 **一次** 外，其余每个元素都恰出现 **三次**

## English Statement

Given an integer array `nums` where every element appears **three times** except for one, which appears **exactly once**. *Find the single element and return it*.

You must implement a solution with a linear runtime complexity and use only constant extra space.

**Example 1:**

```
Input: nums = [2,2,3,2]
Output: 3
```

**Example 2:**

```
Input: nums = [0,1,0,1,0,1,99]
Output: 99
```

**Constraints:**

- `1 <= nums.length <= 3 * 104`
- `-231 <= nums[i] <= 231 - 1`
- Each element in `nums` appears exactly **three times** except for one element which appears **once**.

## Hints

_No hints available._

## Similar Questions

- [只出现一次的数字](https://leetcode.cn/problems/single-number/) (Easy)
- [只出现一次的数字 III](https://leetcode.cn/problems/single-number-iii/) (Medium)
- [求出出现两次数字的 XOR 值](https://leetcode.cn/problems/find-the-xor-of-numbers-which-appear-twice/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int singleNumber(vector<int>& nums) {
        
    }
};
```
