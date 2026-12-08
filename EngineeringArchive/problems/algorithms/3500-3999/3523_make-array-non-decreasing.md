---
id: "3523"
slug: "make-array-non-decreasing"
difficulty: "Medium"
category: "Algorithms"
tags: ["stack","greedy","array","monotonic-stack"]
ac_rate: 64.87108655616943
likes: 9
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/make-array-non-decreasing/"
leetcode_com_url: "https://leetcode.com/problems/make-array-non-decreasing/"
---

# 3523. 非递减数组的最大长度 / Make Array Non-decreasing

## 中文题目

给你一个整数数组 `nums`。在一次操作中，你可以选择一个子数组，并将其替换为一个等于该子数组 **最大值** 的单个元素。

返回经过零次或多次操作后，数组仍为 **非递减** 的情况下，数组 **可能的最大长度**。

**子数组** 是数组中一个连续、**非空** 的元素序列。

**示例 1：**

**输入：** nums = \[4,2,5,3,5\]

**输出：** 3

**解释：**

实现最大长度的一种方法是：

1. 将子数组 `nums[1..2] = [2, 5]` 替换为 `5` → `[4, 5, 3, 5]`。
2. 将子数组 `nums[2..3] = [3, 5]` 替换为 `5` → `[4, 5, 5]`。

最终数组 `[4, 5, 5]` 是非递减的，长度为 3。

**示例 2：**

**输入：** nums = \[1,2,3\]

**输出：** 3

**解释：**

无需任何操作，因为数组 `[1,2,3]` 已经是非递减的。

**提示：**

- `1 <= nums.length <= 2 * 105`
- `1 <= nums[i] <= 2 * 105`

## English Statement

You are given an integer array `nums`. In one operation, you can select a subarray and replace it with a single element equal to its **maximum** value.

Return the **maximum possible size** of the array after performing zero or more operations such that the resulting array is **non-decreasing**.

**Example 1:**

**Input:** nums = \[4,2,5,3,5\]

**Output:** 3

**Explanation:**

One way to achieve the maximum size is:

1. Replace subarray `nums[1..2] = [2, 5]` with `5` → `[4, 5, 3, 5]`.
2. Replace subarray `nums[2..3] = [3, 5]` with `5` → `[4, 5, 5]`.

The final array `[4, 5, 5]` is non-decreasing with size 3.

**Example 2:**

**Input:** nums = \[1,2,3\]

**Output:** 3

**Explanation:**

No operation is needed as the array `[1,2,3]` is already non-decreasing.

**Constraints:**

- `1 <= nums.length <= 2 * 105`
- `1 <= nums[i] <= 2 * 105`

## Hints

- Iterate backwards.
- Can you remove the largest element in the array? Is that ever helpful?

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maximumPossibleSize(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maximumPossibleSize(vector<int>& nums) {
        
    }
};
```
