---
id: "3674"
slug: "minimum-operations-to-equalize-array"
difficulty: "Easy"
category: "Algorithms"
tags: ["bit-manipulation","brainteaser","array"]
ac_rate: 75.92316299888101
likes: 5
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-operations-to-equalize-array/"
leetcode_com_url: "https://leetcode.com/problems/minimum-operations-to-equalize-array/"
---

# 3674. 数组元素相等的最小操作次数 / Minimum Operations to Equalize Array

## 中文题目

给你一个长度为 `n` 的整数数组 `nums`。

在一次操作中，可以选择任意子数组 `nums[l...r]` （`0 <= l <= r < n`），并将该子数组中的每个元素 **替换** 为所有元素的 **按位与（bitwise AND）**结果。

返回使数组 `nums` 中所有元素相等所需的最小操作次数。

**子数组** 是数组中连续的、非空的元素序列。

**示例 1：**

**输入：** nums = \[1,2\]

**输出：** 1

**解释：**

选择 `nums[0...1]`：`(1 AND 2) = 0`，因此数组变为 `[0, 0]`，所有元素在一次操作后相等。

**示例 2：**

**输入：** nums = \[5,5,5\]

**输出：** 0

**解释：**

`nums` 本身是 `[5, 5, 5]`，所有元素已经相等，因此不需要任何操作。

**提示：**

- `1 <= n == nums.length <= 100`
- `1 <= nums[i] <= 105`

## English Statement

You are given an integer array `nums` of length `n`.

In one operation, choose any subarray `nums[l...r]` (`0 <= l <= r < n`) and **replace** each element in that subarray with the **bitwise AND** of all elements.

Return the **minimum** number of operations required to make all elements of `nums` equal.

A **subarray** is a contiguous **non-empty** sequence of elements within an array.

**Example 1:**

**Input:** nums = \[1,2\]

**Output:** 1

**Explanation:**

Choose `nums[0...1]`: `(1 AND 2) = 0`, so the array becomes `[0, 0]` and all elements are equal in 1 operation.

**Example 2:**

**Input:** nums = \[5,5,5\]

**Output:** 0

**Explanation:**

`nums` is `[5, 5, 5]` which already has all elements equal, so 0 operations are required.

**Constraints:**

- `1 <= n == nums.length <= 100`
- `1 <= nums[i] <= 105`

## Hints

- If all elements of `nums` are already equal, how many operations are needed?
- The answer is either `0` or `1`.
- The answer is `0` if all values in the array are initially equal, and `1` otherwise, since you can apply the AND operation on the whole array in one step.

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
