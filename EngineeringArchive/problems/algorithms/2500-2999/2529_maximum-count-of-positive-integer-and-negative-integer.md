---
id: "2529"
slug: "maximum-count-of-positive-integer-and-negative-integer"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","binary-search","counting"]
ac_rate: 67.49214378784394
likes: 89
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-count-of-positive-integer-and-negative-integer/"
leetcode_com_url: "https://leetcode.com/problems/maximum-count-of-positive-integer-and-negative-integer/"
---

# 2529. 正整数和负整数的最大计数 / Maximum Count of Positive Integer and Negative Integer

## 中文题目

给你一个按 **非递减顺序** 排列的数组 `nums` ，返回正整数数目和负整数数目中的最大值。

- 换句话讲，如果 `nums` 中正整数的数目是 `pos` ，而负整数的数目是 `neg` ，返回 `pos` 和 `neg`二者中的最大值。

**注意：**`0` 既不是正整数也不是负整数。

**示例 1：**

```
输入：nums = [-2,-1,-1,1,2,3]
输出：3
解释：共有 3 个正整数和 3 个负整数。计数得到的最大值是 3 。
```

**示例 2：**

```
输入：nums = [-3,-2,-1,0,0,1,2]
输出：3
解释：共有 2 个正整数和 3 个负整数。计数得到的最大值是 3 。
```

**示例 3：**

```
输入：nums = [5,20,66,1314]
输出：4
解释：共有 4 个正整数和 0 个负整数。计数得到的最大值是 4 。
```

**提示：**

- `1 <= nums.length <= 2000`
- `-2000 <= nums[i] <= 2000`
- `nums` 按 **非递减顺序** 排列。

**进阶：**你可以设计并实现时间复杂度为 `O(log(n))` 的算法解决此问题吗？

## English Statement

Given an array `nums` sorted in **non-decreasing** order, return *the maximum between the number of positive integers and the number of negative integers.*

- In other words, if the number of positive integers in `nums` is `pos` and the number of negative integers is `neg`, then return the maximum of `pos` and `neg`.

**Note** that `0` is neither positive nor negative.

**Example 1:**

```
Input: nums = [-2,-1,-1,1,2,3]
Output: 3
Explanation: There are 3 positive integers and 3 negative integers. The maximum count among them is 3.
```

**Example 2:**

```
Input: nums = [-3,-2,-1,0,0,1,2]
Output: 3
Explanation: There are 2 positive integers and 3 negative integers. The maximum count among them is 3.
```

**Example 3:**

```
Input: nums = [5,20,66,1314]
Output: 4
Explanation: There are 4 positive integers and 0 negative integers. The maximum count among them is 4.
```

**Constraints:**

- `1 <= nums.length <= 2000`
- `-2000 <= nums[i] <= 2000`
- `nums` is sorted in a **non-decreasing order**.

**Follow up:** Can you solve the problem in `O(log(n))` time complexity?

## Hints

- Count how many positive integers and negative integers are in the array.
- Since the array is sorted, can we use the binary search?

## Similar Questions

- [二分查找](https://leetcode.cn/problems/binary-search/) (Easy)
- [统计有序矩阵中的负数](https://leetcode.cn/problems/count-negative-numbers-in-a-sorted-matrix/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def maximumCount(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maximumCount(vector<int>& nums) {
        
    }
};
```
