---
id: "3326"
slug: "minimum-division-operations-to-make-array-non-decreasing"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","math","number-theory"]
ac_rate: 32.692087484255126
likes: 18
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-division-operations-to-make-array-non-decreasing/"
leetcode_com_url: "https://leetcode.com/problems/minimum-division-operations-to-make-array-non-decreasing/"
---

# 3326. 使数组非递减的最少除法操作次数 / Minimum Division Operations to Make Array Non Decreasing

## 中文题目

给你一个整数数组 `nums` 。

一个正整数 `x` 的任何一个 **严格小于** `x` 的 **正** 因子都被称为 `x` 的 **真因数** 。比方说 2 是 4 的 **真因数**，但 6 不是 6 的 **真因数**。

你可以对 `nums` 的任何数字做任意次 **操作** ，一次 **操作** 中，你可以选择 `nums` 中的任意一个元素，将它除以它的 **最大真因数** 。

你的目标是将数组变为 **非递减** 的，请你返回达成这一目标需要的 **最少操作** 次数。

如果 **无法** 将数组变成非递减的，请你返回 `-1` 。

**示例 1：**

**输入：**nums = \[25,7\]

**输出：**1

**解释：**

通过一次操作，25 除以 5 ，`nums` 变为 `[5, 7]` 。

**示例 2：**

**输入：**nums = \[7,7,6\]

**输出：**-1

**示例 3：**

**输入：**nums = \[1,1,1,1\]

**输出：**0

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 106`

## English Statement

You are given an integer array `nums`.

Any **positive** divisor of a natural number `x` that is **strictly less** than `x` is called a **proper divisor** of `x`. For example, 2 is a *proper divisor* of 4, while 6 is not a *proper divisor* of 6.

You are allowed to perform an **operation** any number of times on `nums`, where in each **operation** you select any *one* element from `nums` and divide it by its **greatest** **proper divisor**.

Return the **minimum** number of **operations** required to make the array **non-decreasing**.

If it is **not** possible to make the array *non-decreasing* using any number of operations, return `-1`.

**Example 1:**

**Input:** nums = \[25,7\]

**Output:** 1

**Explanation:**

Using a single operation, 25 gets divided by 5 and `nums` becomes `[5, 7]`.

**Example 2:**

**Input:** nums = \[7,7,6\]

**Output:** -1

**Example 3:**

**Input:** nums = \[1,1,1,1\]

**Output:** 0

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 106`

## Hints

- Iterate backward from the last index.
- Each number can be divided by its largest proper divisor to yield its smallest prime divisor.

## Similar Questions

- [使用质因数之和替换后可以取到的最小值](https://leetcode.cn/problems/smallest-value-after-replacing-with-sum-of-prime-factors/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minOperations(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minOperations(vector<int>& nums) {
        
    }
};
```
