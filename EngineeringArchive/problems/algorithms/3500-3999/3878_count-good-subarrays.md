---
id: "3878"
slug: "count-good-subarrays"
difficulty: "Hard"
category: "Algorithms"
tags: ["stack","bit-manipulation","array","monotonic-stack"]
ac_rate: 42.5082676163826
likes: 6
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-good-subarrays/"
leetcode_com_url: "https://leetcode.com/problems/count-good-subarrays/"
---

# 3878. 统计好子数组 / Count Good Subarrays

## 中文题目

给你一个整数数组 `nums`。

如果一个 **子数组** 中所有元素的 **按位或** 等于该子数组中 **至少出现一次** 的元素，则称其为 **好** 子数组。

返回 `nums` 中好子数组的数量。

**子数组** 是数组中一段连续的 **非空** 元素序列。

这里，两个整数 `a` 和 `b` 的按位或表示为 `a | b`。

**示例 1：**

**输入：** nums = \[4,2,3\]

**输出：** 4

**解释：**

`nums` 的子数组有：

| 子数组 | 按位或 | 存在于子数组中 |
| --- | --- | --- |
| `[4]` | `4 = 4` | 是 |
| `[2]` | `2 = 2` | 是 |
| `[3]` | `3 = 3` | 是 |
| `[4, 2]` | `4 \| 2 = 6` | 否 |
| `[2, 3]` | `2 \| 3 = 3` | 是 |
| `[4, 2, 3]` | `4 \| 2 \| 3 = 7` | 否 |

因此，`nums` 的好子数组是 `[4]`、`[2]`、`[3]` 和 `[2, 3]`。所以答案为 4。

**示例 2：**

**输入：** nums = \[1,3,1\]

**输出：** 6

**解释：**

`nums` 中任何包含 3 的子数组的按位或都等于 3，只包含 1 的子数组的按位或都等于 1。

在这两种情况下，结果都存在于子数组中，因此所有子数组都是好子数组，答案为 6。

**提示：**

- `1 <= nums.length <= 105`
- `0 <= nums[i] <= 109`

## English Statement

You are given an integer array `nums`.

A **subarray** is called **good** if the **bitwise OR** of all its elements is equal to **at least one** element present in that subarray.

Return the number of good subarrays in `nums`.

Here, the bitwise OR of two integers `a` and `b` is denoted by `a | b`.

**Example 1:**

**Input:** nums = \[4,2,3\]

**Output:** 4

**Explanation:**

The subarrays of `nums` are:

| Subarray | Bitwise OR | Present in Subarray |
| --- | --- | --- |
| `[4]` | `4 = 4` | Yes |
| `[2]` | `2 = 2` | Yes |
| `[3]` | `3 = 3` | Yes |
| `[4, 2]` | `4 \| 2 = 6` | No |
| `[2, 3]` | `2 \| 3 = 3` | Yes |
| `[4, 2, 3]` | `4 \| 2 \| 3 = 7` | No |

Thus, the good subarrays of `nums` are `[4]`, `[2]`, `[3]` and `[2, 3]`. Thus, the answer is 4.

**Example 2:**

**Input:** nums = \[1,3,1\]

**Output:** 6

**Explanation:**

Any subarray of `nums` containing 3 has bitwise OR equal to 3, and subarrays containing only 1 have bitwise OR equal to 1.

In both cases, the result is present in the subarray, so all subarrays are good, and the answer is 6.

**Constraints:**

- `1 <= nums.length <= 105`
- `0 <= nums[i] <= 109`

## Hints

- Observe that a subarray is good if its bitwise OR equals its maximum element. This happens when every element in the subarray has all its set bits contained inside the bits of the maximum element.
- Use a monotonic decreasing stack to compute for each index `i` the range `[L[i], R[i]]` where `nums[i]` is the maximum of the subarray (break ties so only one index owns equal values).
- Precompute for each bit the previous and next positions where that bit is set. For index `i`, shrink `[L[i], R[i]]` by excluding positions that contain a bit not set in `nums[i]`. The contribution of `i` is `(i - effective_left + 1) * (effective_right - i + 1)`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countGoodSubarrays(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long countGoodSubarrays(vector<int>& nums) {
        
    }
};
```
