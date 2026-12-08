---
id: "4088"
slug: "difference-between-peaks-and-valleys"
difficulty: "Easy"
category: "Algorithms"
tags: []
ac_rate: 88.57566765578635
likes: 0
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/difference-between-peaks-and-valleys/"
leetcode_com_url: "https://leetcode.com/problems/difference-between-peaks-and-valleys/"
---

# 4088. 峰值与谷值的差 / Difference Between Peaks and Valleys

## 中文题目

给你一个长度为 `n` 的整数数组 `nums`。

如果满足以下 **所有** 条件，则下标 `i` 被称为 **峰值** ：

- `0 < i < n - 1`
- `nums[i] > nums[i - 1]`
- `nums[i] > nums[i + 1]`

如果满足以下 **所有** 条件，则下标 `i` 被称为 **谷值** ：

- `0 < i < n - 1`
- `nums[i] < nums[i - 1]`
- `nums[i] < nums[i + 1]`

返回一个整数，表示所有峰值之和与所有谷值之和的 **差值** 。

**示例 1：**

**输入：** nums = \[1,5,2,4,1,3,0\]

**输出：** 9

**解释：**

- 峰值分别是 `nums[1] = 5`、`nums[3] = 4` 和 `nums[5] = 3`。
- 谷值分别是 `nums[2] = 2` 和 `nums[4] = 1`。
- 峰值之和与谷值之和的差值为 `(5 + 4 + 3) - (2 + 1) = 9`。因此，答案是 9。

**示例 2：**

**输入：** nums = \[-5,-6,-1,-2,5,3,2\]

**输出：** 12

**解释：**

- 峰值分别是 `nums[2] = -1` 和 `nums[4] = 5`。
- 谷值分别是 `nums[1] = -6` 和 `nums[3] = -2`。
- 峰值之和与谷值之和的差值为 `(-1 + 5) - (-6 + (-2)) = 12`。因此，答案是 12。

**示例 3：**

**输入：** nums = \[6,5,2,5,5,3,6\]

**输出：** -5

**解释：**

- 数组中没有峰值。
- 谷值分别是 `nums[2] = 2` 和 `nums[5] = 3`。
- 峰值之和与谷值之和的差值为 `(0) - (2 + 3) = -5`。因此，答案是 -5。

**提示：**

- `3 <= n == nums.length <= 100`
- `-100 <= nums[i] <= 100`

## English Statement

You are given an integer array `nums` of length `n`.

An index `i` is called a **peak** if **all** of the following conditions hold:

- `0 < i < n - 1`
- `nums[i] > nums[i - 1]`
- `nums[i] > nums[i + 1]`

An index `i` is called a **valley** if **all** of the following conditions hold:

- `0 < i < n - 1`
- `nums[i] < nums[i - 1]`
- `nums[i] < nums[i + 1]`

Return an integer denoting the **difference** between the sum of all peak values and the sum of all valley values.

**Example 1:**

**Input:** nums = \[1,5,2,4,1,3,0\]

**Output:** 9

**Explanation:**

- The peak values are `nums[1] = 5`, `nums[3] = 4`, and `nums[5] = 3`.
- The valley values are `nums[2] = 2` and `nums[4] = 1`.
- The difference between the sum of the peak values and the sum of the valley values is `(5 + 4 + 3) - (2 + 1) = 9`. Hence, the answer is 9.

**Example 2:**

**Input:** nums = \[-5,-6,-1,-2,5,3,2\]

**Output:** 12

**Explanation:**

- The peak values are `nums[2] = -1` and `nums[4] = 5`.
- The valley values are `nums[1] = -6` and `nums[3] = -2`.
- The difference between the sum of the peak values and the sum of the valley values is `(-1 + 5) - (-6 + (-2)) = 12`. Hence, the answer is 12.

**Example 3:**

**Input:** nums = \[6,5,2,5,5,3,6\]

**Output:** -5

**Explanation:**

- There are no peak values in the array.
- The valley values are `nums[2] = 2` and `nums[5] = 3`.
- The difference between the sum of the peak values and the sum of the valley values is `(0) - (2 + 3) = -5`. Hence, the answer is -5.

**Constraints:**

- `3 <= n == nums.length <= 100`
- `-100 <= nums[i] <= 100`

## Hints

- For each interior index, add its value if it is a peak and subtract its value if it is a valley. Use strict comparisons, so equal neighboring values do not qualify.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def peakValleyDifference(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int peakValleyDifference(vector<int>& nums) {
        
    }
};
```
