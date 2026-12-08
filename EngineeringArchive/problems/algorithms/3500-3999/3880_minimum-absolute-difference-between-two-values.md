---
id: "3880"
slug: "minimum-absolute-difference-between-two-values"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","enumeration"]
ac_rate: 69.42036836403034
likes: 5
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-absolute-difference-between-two-values/"
leetcode_com_url: "https://leetcode.com/problems/minimum-absolute-difference-between-two-values/"
---

# 3880. 两个值之间的最小绝对差值 / Minimum Absolute Difference Between Two Values

## 中文题目

给你一个只包含 0、1 和 2 的整数数组 `nums`。

如果 `nums[i] == 1` 且 `nums[j] == 2`，则称下标对 `(i, j)` 为 **有效** 的。

请返回所有有效下标对中 `i` 和 `j` 之间的 **最小** 绝对差。如果不存在有效下标对，则返回 -1。

下标 `i` 和 `j` 之间的绝对差定义为 `abs(i - j)`。

**示例 1：**

**输入：** nums = \[1,0,0,2,0,1\]

**输出：** 2

**解释：**

有效下标对有：

- (0, 3)，其绝对差为 `abs(0 - 3) = 3`。
- (5, 3)，其绝对差为 `abs(5 - 3) = 2`。

因此，结果是 2。

**示例 2：**

**输入：** nums = \[1,0,1,0\]

**输出：** -1

**解释：**

数组中不存在有效下标对，因此结果是 -1。

**提示：**

- `1 <= nums.length <= 100`
- `0 <= nums[i] <= 2`

## English Statement

You are given an integer array `nums` consisting only of 0, 1, and 2.

A pair of indices `(i, j)` is called **valid** if `nums[i] == 1` and `nums[j] == 2`.

Return the **minimum** absolute difference between `i` and `j` among all valid pairs. If no valid pair exists, return -1.

The absolute difference between indices `i` and `j` is defined as `abs(i - j)`.

**Example 1:**

**Input:** nums = \[1,0,0,2,0,1\]

**Output:** 2

**Explanation:**

The valid pairs are:

- (0, 3) which has absolute difference of `abs(0 - 3) = 3`.
- (5, 3) which has absolute difference of `abs(5 - 3) = 2`.

Thus, the answer is 2.

**Example 2:**

**Input:** nums = \[1,0,1,0\]

**Output:** -1

**Explanation:**

There are no valid pairs in the array, thus the answer is -1.

**Constraints:**

- `1 <= nums.length <= 100`
- `0 <= nums[i] <= 2`

## Hints

- Use brute force

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minAbsoluteDifference(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minAbsoluteDifference(vector<int>& nums) {
        
    }
};
```
