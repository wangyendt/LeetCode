---
id: "3287"
slug: "find-the-maximum-sequence-value-of-array"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","array","dynamic-programming"]
ac_rate: 66.62031615925059
likes: 52
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-maximum-sequence-value-of-array/"
leetcode_com_url: "https://leetcode.com/problems/find-the-maximum-sequence-value-of-array/"
---

# 3287. 求出数组中最大序列值 / Find the Maximum Sequence Value of Array

## 中文题目

给你一个整数数组 `nums` 和一个 **正** 整数 `k` 。

定义长度为 `2 * x` 的序列 `seq` 的 **值** 为：

- `(seq[0] OR seq[1] OR ... OR seq[x - 1]) XOR (seq[x] OR seq[x + 1] OR ... OR seq[2 * x - 1])`.

请你求出 `nums` 中所有长度为 `2 * k` 的 子序列 的 **最大值** 。

**示例 1：**

**输入：**nums = \[2,6,7\], k = 1

**输出：**5

**解释：**

子序列 `[2, 7]` 的值最大，为 `2 XOR 7 = 5` 。

**示例 2：**

**输入：**nums = \[4,2,5,6,7\], k = 2

**输出：**2

**解释：**

子序列 `[4, 5, 6, 7]` 的值最大，为 `(4 OR 5) XOR (6 OR 7) = 2` 。

**提示：**

- `2 <= nums.length <= 400`
- `1 <= nums[i] < 27`
- `1 <= k <= nums.length / 2`

## English Statement

You are given an integer array `nums` and a **positive** integer `k`.

The **value** of a sequence `seq` of size `2 * x` is defined as:

- `(seq[0] OR seq[1] OR ... OR seq[x - 1]) XOR (seq[x] OR seq[x + 1] OR ... OR seq[2 * x - 1])`.

Return the **maximum** **value** of any subsequence of `nums` having size `2 * k`.

**Example 1:**

**Input:** nums = \[2,6,7\], k = 1

**Output:** 5

**Explanation:**

The subsequence `[2, 7]` has the maximum value of `2 XOR 7 = 5`.

**Example 2:**

**Input:** nums = \[4,2,5,6,7\], k = 2

**Output:** 2

**Explanation:**

The subsequence `[4, 5, 6, 7]` has the maximum value of `(4 OR 5) XOR (6 OR 7) = 2`.

**Constraints:**

- `2 <= nums.length <= 400`
- `1 <= nums[i] < 27`
- `1 <= k <= nums.length / 2`

## Hints

- Find all the possible `OR` till each `i` with `k` elements backward and forward.

## Similar Questions

- [子数组按位或操作](https://leetcode.cn/problems/bitwise-ors-of-subarrays/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maxValue(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxValue(vector<int>& nums, int k) {
        
    }
};
```
