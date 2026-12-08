---
id: "3542"
slug: "minimum-operations-to-convert-all-elements-to-zero"
difficulty: "Medium"
category: "Algorithms"
tags: ["stack","greedy","array","hash-table","monotonic-stack"]
ac_rate: 56.96435448671317
likes: 72
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-operations-to-convert-all-elements-to-zero/"
leetcode_com_url: "https://leetcode.com/problems/minimum-operations-to-convert-all-elements-to-zero/"
---

# 3542. 将所有元素变为 0 的最少操作次数 / Minimum Operations to Convert All Elements to Zero

## 中文题目

给你一个大小为 `n` 的 **非负** 整数数组 `nums` 。你的任务是对该数组执行若干次（可能为 0 次）操作，使得 **所有** 元素都变为 0。

在一次操作中，你可以选择一个子数组 `[i, j]`（其中 `0 <= i <= j < n`），将该子数组中所有 **最小的非负整数** 的设为 0。

返回使整个数组变为 0 所需的**最少**操作次数。

一个 **子数组** 是数组中的一段连续元素。

**示例 1：**

**输入:** nums = \[0,2\]

**输出:** 1

**解释:**

- 选择子数组 `[1,1]`（即 `[2]`），其中最小的非负整数是 2。将所有 2 设为 0，结果为 `[0,0]`。
- 因此，所需的最少操作次数为 1。

**示例 2：**

**输入:** nums = \[3,1,2,1\]

**输出:** 3

**解释:**

- 选择子数组 `[1,3]`（即 `[1,2,1]`），最小非负整数是 1。将所有 1 设为 0，结果为 `[3,0,2,0]`。
- 选择子数组 `[2,2]`（即 `[2]`），将 2 设为 0，结果为 `[3,0,0,0]`。
- 选择子数组 `[0,0]`（即 `[3]`），将 3 设为 0，结果为 `[0,0,0,0]`。
- 因此，最少操作次数为 3。

**示例 3：**

**输入:** nums = \[1,2,1,2,1,2\]

**输出:** 4

**解释:**

- 选择子数组 `[0,5]`（即 `[1,2,1,2,1,2]`），最小非负整数是 1。将所有 1 设为 0，结果为 `[0,2,0,2,0,2]`。
- 选择子数组 `[1,1]`（即 `[2]`），将 2 设为 0，结果为 `[0,0,0,2,0,2]`。
- 选择子数组 `[3,3]`（即 `[2]`），将 2 设为 0，结果为 `[0,0,0,0,0,2]`。
- 选择子数组 `[5,5]`（即 `[2]`），将 2 设为 0，结果为 `[0,0,0,0,0,0]`。
- 因此，最少操作次数为 4。

**提示:**

- `1 <= n == nums.length <= 105`
- `0 <= nums[i] <= 105`

## English Statement

You are given an array `nums` of size `n`, consisting of **non-negative** integers. Your task is to apply some (possibly zero) operations on the array so that **all** elements become 0.

In one operation, you can select a subarray `[i, j]` (where `0 <= i <= j < n`) and set all occurrences of the **minimum** **non-negative** integer in that subarray to 0.

Return the **minimum** number of operations required to make all elements in the array 0.

**Example 1:**

**Input:** nums = \[0,2\]

**Output:** 1

**Explanation:**

- Select the subarray `[1,1]` (which is `[2]`), where the minimum non-negative integer is 2. Setting all occurrences of 2 to 0 results in `[0,0]`.
- Thus, the minimum number of operations required is 1.

**Example 2:**

**Input:** nums = \[3,1,2,1\]

**Output:** 3

**Explanation:**

- Select subarray `[1,3]` (which is `[1,2,1]`), where the minimum non-negative integer is 1. Setting all occurrences of 1 to 0 results in `[3,0,2,0]`.
- Select subarray `[2,2]` (which is `[2]`), where the minimum non-negative integer is 2. Setting all occurrences of 2 to 0 results in `[3,0,0,0]`.
- Select subarray `[0,0]` (which is `[3]`), where the minimum non-negative integer is 3. Setting all occurrences of 3 to 0 results in `[0,0,0,0]`.
- Thus, the minimum number of operations required is 3.

**Example 3:**

**Input:** nums = \[1,2,1,2,1,2\]

**Output:** 4

**Explanation:**

- Select subarray `[0,5]` (which is `[1,2,1,2,1,2]`), where the minimum non-negative integer is 1. Setting all occurrences of 1 to 0 results in `[0,2,0,2,0,2]`.
- Select subarray `[1,1]` (which is `[2]`), where the minimum non-negative integer is 2. Setting all occurrences of 2 to 0 results in `[0,0,0,2,0,2]`.
- Select subarray `[3,3]` (which is `[2]`), where the minimum non-negative integer is 2. Setting all occurrences of 2 to 0 results in `[0,0,0,0,0,2]`.
- Select subarray `[5,5]` (which is `[2]`), where the minimum non-negative integer is 2. Setting all occurrences of 2 to 0 results in `[0,0,0,0,0,0]`.
- Thus, the minimum number of operations required is 4.

**Constraints:**

- `1 <= n == nums.length <= 105`
- `0 <= nums[i] <= 105`

## Hints

- Process the values in nums from smallest to largest (excluding 0).
- For each target value v, identify its maximal contiguous segments (subarrays where nums\[i\] == v); each segment can be zeroed out in one operation.
- After setting those segments to zero, dynamically update the remaining array and repeat with the next value.

## Similar Questions

_No similar questions listed._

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
