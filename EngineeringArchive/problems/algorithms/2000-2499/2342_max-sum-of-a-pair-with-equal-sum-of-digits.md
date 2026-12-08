---
id: "2342"
slug: "max-sum-of-a-pair-with-equal-sum-of-digits"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","sorting","heap-priority-queue"]
ac_rate: 64.60701666159363
likes: 112
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/max-sum-of-a-pair-with-equal-sum-of-digits/"
leetcode_com_url: "https://leetcode.com/problems/max-sum-of-a-pair-with-equal-sum-of-digits/"
---

# 2342. 数位和相等数对的最大和 / Max Sum of a Pair With Equal Sum of Digits

## 中文题目

给你一个下标从 **0** 开始的数组 `nums` ，数组中的元素都是 **正** 整数。请你选出两个下标 `i` 和 `j`（`i != j`），且 `nums[i]` 的数位和 与 `nums[j]` 的数位和相等。

请你找出所有满足条件的下标 `i` 和 `j` ，找出并返回 `nums[i] + nums[j]` 可以得到的 **最大值***。*如果不存在这样的下标对，返回 -1。

**示例 1：**

```
输入：nums = [18,43,36,13,7]
输出：54
解释：满足条件的数对 (i, j) 为：
- (0, 2) ，两个数字的数位和都是 9 ，相加得到 18 + 36 = 54 。
- (1, 4) ，两个数字的数位和都是 7 ，相加得到 43 + 7 = 50 。
所以可以获得的最大和是 54 。
```

**示例 2：**

```
输入：nums = [10,12,19,14]
输出：-1
解释：不存在满足条件的数对，返回 -1 。
```

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`

## English Statement

You are given a **0-indexed** array `nums` consisting of **positive** integers. You can choose two indices `i` and `j`, such that `i != j`, and the sum of digits of the number `nums[i]` is equal to that of `nums[j]`.

Return the **maximum** value of `nums[i] + nums[j]` that you can obtain over all possible indices `i` and `j` that satisfy the conditions. If no such pair of indices exists, return -1.

**Example 1:**

```
Input: nums = [18,43,36,13,7]
Output: 54
Explanation: The pairs (i, j) that satisfy the conditions are:
- (0, 2), both numbers have a sum of digits equal to 9, and their sum is 18 + 36 = 54.
- (1, 4), both numbers have a sum of digits equal to 7, and their sum is 43 + 7 = 50.
So the maximum sum that we can obtain is 54.
```

**Example 2:**

```
Input: nums = [10,12,19,14]
Output: -1
Explanation: There are no two numbers that satisfy the conditions, so we return -1.
```

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`

## Hints

- What is the largest possible sum of digits a number can have?
- Group the array elements by the sum of their digits, and find the largest two elements of each group.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maximumSum(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maximumSum(vector<int>& nums) {
        
    }
};
```
