---
id: "4114"
slug: "count-consistent-subarrays-ii"
difficulty: "Hard"
category: "Algorithms"
tags: []
ac_rate: 50.41446872645064
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-consistent-subarrays-ii/"
leetcode_com_url: "https://leetcode.com/problems/count-consistent-subarrays-ii/"
---

# 4114. 统计一致子数组数目 II / Count Consistent Subarrays II

## 中文题目

给你一个整数数组 `nums`。

如果一个子数组中所有元素的 **按位与** 运算结果等于该子数组的 **最小值** ，则称该子数组为 **一致子数组** 。

返回 `nums` 中 **一致子数组** 的个数。

**子数组** 是数组中一个连续、非空的元素序列。

**示例 1：**

**输入：** nums = \[5,3,1,2\]

**输出：** 6

**解释：**

以下子数组是一致子数组：

| 子数组 | 包含的值 | 按位与 | 最小值 |
| --- | --- | --- | --- |
| nums\[0..0\] | \[5\] | 5 | 5 |
| nums\[1..1\] | \[3\] | 3 | 3 |
| nums\[2..2\] | \[1\] | 1 | 1 |
| nums\[3..3\] | \[2\] | 2 | 2 |
| nums\[1..2\] | \[3, 1\] | 3 & 1 = 1 | 1 |
| nums\[0..2\] | \[5, 3, 1\] | 5 & 3 & 1 = 1 | 1 |

因此，一致子数组的个数为 6。

**示例 2：**

**输入：** nums = \[1,1,1\]

**输出：** 6

**解释：**

对于每个子数组，其按位与运算结果和最小值均等于 1。因此，答案为 6。

**示例 3：**

**输入：** nums = \[0\]

**输出：** 1

**解释：**

唯一的子数组是 `[0]`，其按位与运算结果和最小值均为 0。因此，答案为 1。

**提示：**

- `1 <= nums.length <= 2 * 105`
- `0 <= nums[i] <= 106`

## English Statement

You are given an integer array `nums`.

A subarray is called **consistent** if the **bitwise AND** of all its elements is equal to the **minimum** value of the subarray.

Return the number of **consistent subarrays** in `nums`.

**Example 1:**

**Input:** nums = \[5,3,1,2\]

**Output:** 6

**Explanation:**

The following subarrays are consistent:

| Subarray | Values | Bitwise AND | Minimum Value |
| --- | --- | --- | --- |
| nums\[0..0\] | \[5\] | 5 | 5 |
| nums\[1..1\] | \[3\] | 3 | 3 |
| nums\[2..2\] | \[1\] | 1 | 1 |
| nums\[3..3\] | \[2\] | 2 | 2 |
| nums\[1..2\] | \[3, 1\] | 3 AND 1 = 1 | 1 |
| nums\[0..2\] | \[5, 3, 1\] | 5 AND 3 AND 1 = 1 | 1 |

Therefore, the number of consistent subarrays is 6.

**Example 2:**

**Input:** nums = \[1,1,1\]

**Output:** 6

**Explanation:**

For every subarray, both the bitwise AND and the minimum value are equal to 1. Therefore, the answer is 6.

**Example 3:**

**Input:** nums = \[0\]

**Output:** 1

**Explanation:**

The only subarray is `[0]`, whose bitwise AND and minimum value are both 0. Therefore, the answer is 1.

**Constraints:**

- `1 <= nums.length <= 2 * 10​​​​​​​5`
- `0 <= nums[i] <= 106`

## Hints

- **1a (Distinct Suffix ANDs):** The bitwise AND of a subarray is at most every element in it. Therefore, it equals the minimum exactly when the AND itself occurs in the subarray.
- **1b (Distinct Suffix ANDs):** Fix the right endpoint and move the start left. Each change in the AND clears at least one bit, so the starting positions split into only a few ranges of equal AND. To advance the right endpoint, AND each range's value with the new element, add the singleton, and merge adjacent ranges with equal values.
- **1c (Distinct Suffix ANDs):** Suppose starts in `[a, b]` give AND `x`. Among them, count the starts at or before the most recent occurrence of `x`. If `x` has not appeared, this range contributes zero.
- **2a (Monotonic Stack):** Assign each consistent subarray to its leftmost minimum at index `i`. Every element in it must contain every set bit of `nums[i]`. How far can the subarray extend on either side of `i`?
- **2b (Monotonic Stack):** On each side, stop at the nearest element missing a required bit. On the left, an equal value also stops the extension. If the stopping indices are `L` and `R`, index `i` contributes `(i - L) * (R - i)` subarrays. Use `-1` and `n` for missing boundaries.
- **2c (Monotonic Stack):** Scan from left to right with a stack of indices waiting for their right boundary. While the current value lacks a set bit of the top value, pop the top and assign its boundary. Then push the current index. The surviving masks form a chain by bit inclusion, so checking the top is enough. Scan in reverse for left boundaries, also popping equal values.

## Similar Questions

- [统计一致子数组数目 I](https://leetcode.cn/problems/count-consistent-subarrays-i/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def countConsistent(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long countConsistent(vector<int>& nums) {
        
    }
};
```
