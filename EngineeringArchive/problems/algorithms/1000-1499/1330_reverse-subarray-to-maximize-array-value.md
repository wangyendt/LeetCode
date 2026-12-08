---
id: "1330"
slug: "reverse-subarray-to-maximize-array-value"
difficulty: "Hard"
category: "Algorithms"
tags: ["greedy","array","math"]
ac_rate: 57.085427135678394
likes: 182
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/reverse-subarray-to-maximize-array-value/"
leetcode_com_url: "https://leetcode.com/problems/reverse-subarray-to-maximize-array-value/"
---

# 1330. 翻转子数组得到最大的数组值 / Reverse Subarray To Maximize Array Value

## 中文题目

给你一个整数数组 `nums` 。「数组值」定义为所有满足 `0 <= i < nums.length-1` 的 `|nums[i]-nums[i+1]|` 的和。

你可以选择给定数组的任意子数组，并将该子数组翻转。但你只能执行这个操作 **一次** 。

请你找到可行的最大 **数组值** 。

**示例 1：**

```
输入：nums = [2,3,1,5,4]
输出：10
解释：通过翻转子数组 [3,1,5] ，数组变成 [2,5,1,3,4] ，数组值为 10 。
```

**示例 2：**

```
输入：nums = [2,4,9,24,2,1,10]
输出：68
```

**提示：**

- `2 <= nums.length <= 3*104`
- `-105 <= nums[i] <= 105`
- 答案保证在 32 位整数范围内。

## English Statement

You are given an integer array `nums`. The *value* of this array is defined as the sum of `|nums[i] - nums[i + 1]|` for all `0 <= i < nums.length - 1`.

You are allowed to select any subarray of the given array and reverse it. You can perform this operation **only once**.

Find maximum possible value of the final array.

**Example 1:**

```
Input: nums = [2,3,1,5,4]
Output: 10
Explanation: By reversing the subarray [3,1,5] the array becomes [2,5,1,3,4] whose value is 10.
```

**Example 2:**

```
Input: nums = [2,4,9,24,2,1,10]
Output: 68
```

**Constraints:**

- `2 <= nums.length <= 3 * 104`
- `-105 <= nums[i] <= 105`
- The answer is guaranteed to fit in a 32-bit integer.

## Hints

- What's the score after reversing a sub-array \[L, R\] ?
- It's the score without reversing it + abs(a\[R\] - a\[L-1\]) + abs(a\[L\] - a\[R+1\]) - abs(a\[L\] - a\[L-1\]) - abs(a\[R\] - a\[R+1\])
- How to maximize that formula given that abs(x - y) = max(x - y, y - x) ?
- This can be written as max(max(a\[R\] - a\[L - 1\], a\[L - 1\] - a\[R\]) + max(a\[R + 1\] - a\[L\], a\[L\] - a\[R + 1\]) - value(L) - value(R + 1)) over all L < R where value(i) = abs(a\[i\] - a\[i-1\])
- This can be divided into 4 cases.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxValueAfterReverse(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxValueAfterReverse(vector<int>& nums) {
        
    }
};
```
