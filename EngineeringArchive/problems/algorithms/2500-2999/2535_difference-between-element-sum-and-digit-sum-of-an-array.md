---
id: "2535"
slug: "difference-between-element-sum-and-digit-sum-of-an-array"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","math"]
ac_rate: 84.93821579264618
likes: 34
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/difference-between-element-sum-and-digit-sum-of-an-array/"
leetcode_com_url: "https://leetcode.com/problems/difference-between-element-sum-and-digit-sum-of-an-array/"
---

# 2535. 数组元素和与数字和的绝对差 / Difference Between Element Sum and Digit Sum of an Array

## 中文题目

给你一个正整数数组 `nums` 。

- **元素和** 是 `nums` 中的所有元素相加求和。
- **数字和** 是 `nums` 中每一个元素的每一数位（重复数位需多次求和）相加求和。

返回 **元素和** 与 **数字和** 的绝对差。

**注意：**两个整数 `x` 和 `y` 的绝对差定义为 `|x - y|` 。

**示例 1：**

```
输入：nums = [1,15,6,3]
输出：9
解释：
nums 的元素和是 1 + 15 + 6 + 3 = 25 。
nums 的数字和是 1 + 1 + 5 + 6 + 3 = 16 。
元素和与数字和的绝对差是 |25 - 16| = 9 。
```

**示例 2：**

```
输入：nums = [1,2,3,4]
输出：0
解释：
nums 的元素和是 1 + 2 + 3 + 4 = 10 。
nums 的数字和是 1 + 2 + 3 + 4 = 10 。
元素和与数字和的绝对差是 |10 - 10| = 0 。
```

**提示：**

- `1 <= nums.length <= 2000`
- `1 <= nums[i] <= 2000`

## English Statement

You are given a positive integer array `nums`.

- The **element sum** is the sum of all the elements in `nums`.
- The **digit sum** is the sum of all the digits (not necessarily distinct) that appear in `nums`.

Return *the **absolute** difference between the **element sum** and **digit sum** of* `nums`.

**Note** that the absolute difference between two integers `x` and `y` is defined as `|x - y|`.

**Example 1:**

```
Input: nums = [1,15,6,3]
Output: 9
Explanation: 
The element sum of nums is 1 + 15 + 6 + 3 = 25.
The digit sum of nums is 1 + 1 + 5 + 6 + 3 = 16.
The absolute difference between the element sum and digit sum is |25 - 16| = 9.
```

**Example 2:**

```
Input: nums = [1,2,3,4]
Output: 0
Explanation:
The element sum of nums is 1 + 2 + 3 + 4 = 10.
The digit sum of nums is 1 + 2 + 3 + 4 = 10.
The absolute difference between the element sum and digit sum is |10 - 10| = 0.
```

**Constraints:**

- `1 <= nums.length <= 2000`
- `1 <= nums[i] <= 2000`

## Hints

- Use a simple for loop to iterate each number.
- How you can get the digit for each number?

## Similar Questions

- [各位相加](https://leetcode.cn/problems/add-digits/) (Easy)
- [拆分数位后四位数字的最小和](https://leetcode.cn/problems/minimum-sum-of-four-digit-number-after-splitting-digits/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def differenceOfSum(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int differenceOfSum(vector<int>& nums) {
        
    }
};
```
