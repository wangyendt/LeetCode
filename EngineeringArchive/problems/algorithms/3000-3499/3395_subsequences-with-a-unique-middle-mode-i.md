---
id: "3395"
slug: "subsequences-with-a-unique-middle-mode-i"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","hash-table","math","combinatorics"]
ac_rate: 42.241379310344826
likes: 5
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/subsequences-with-a-unique-middle-mode-i/"
leetcode_com_url: "https://leetcode.com/problems/subsequences-with-a-unique-middle-mode-i/"
---

# 3395. 唯一中间众数子序列 I / Subsequences with a Unique Middle Mode I

## 中文题目

给你一个整数数组 `nums` ，请你求出 `nums` 中大小为 5 的 子序列 的数目，它是 **唯一中间众数序列** 。

由于答案可能很大，请你将答案对 `109 + 7` **取余** 后返回。

**众数** 指的是一个数字序列中出现次数 **最多** 的元素。

如果一个数字序列众数只有一个，我们称这个序列有 **唯一众数** 。

一个大小为 5 的数字序列 `seq` ，如果它中间的数字（`seq[2]`）是唯一众数，那么称它是 **唯一中间众数** 序列。

**示例 1：**

**输入：**nums = \[1,1,1,1,1,1\]

**输出：**6

**解释：**

`[1, 1, 1, 1, 1]` 是唯一长度为 5 的子序列。1 是它的唯一中间众数。有 6 个这样的子序列，所以返回 6 。

**示例 2：**

**输入：**nums = \[1,2,2,3,3,4\]

**输出：**4

**解释：**

`[1, 2, 2, 3, 4]` 和 `[1, 2, 3, 3, 4]` 都有唯一中间众数，因为子序列中下标为 2 的元素在子序列中出现次数最多。`[1, 2, 2, 3, 3]` 没有唯一中间众数，因为 2 和 3 都出现了两次。

**示例 3：**

**输入：**nums = \[0,1,2,3,4,5,6,7,8\]

**输出：**0

**解释：**

没有长度为 5 的唯一中间众数子序列。

**提示：**

- `5 <= nums.length <= 1000`
- `-109 <= nums[i] <= 109`

## English Statement

Given an integer array `nums`, find the number of subsequences of size 5 of `nums` with a **unique middle mode**.

Since the answer may be very large, return it **modulo** `109 + 7`.

A **mode** of a sequence of numbers is defined as the element that appears the **maximum** number of times in the sequence.

A sequence of numbers contains a **unique mode** if it has only one mode.

A sequence of numbers `seq` of size 5 contains a **unique middle mode** if the *middle element* (`seq[2]`) is a **unique mode**.

**Example 1:**

**Input:** nums = \[1,1,1,1,1,1\]

**Output:** 6

**Explanation:**

`[1, 1, 1, 1, 1]` is the only subsequence of size 5 that can be formed, and it has a unique middle mode of 1. This subsequence can be formed in 6 different ways, so the output is 6.

**Example 2:**

**Input:** nums = \[1,2,2,3,3,4\]

**Output:** 4

**Explanation:**

`[1, 2, 2, 3, 4]` and `[1, 2, 3, 3, 4]` each have a unique middle mode because the number at index 2 has the greatest frequency in the subsequence. `[1, 2, 2, 3, 3]` does not have a unique middle mode because 2 and 3 appear twice.

**Example 3:**

**Input:** nums = \[0,1,2,3,4,5,6,7,8\]

**Output:** 0

**Explanation:**

There is no subsequence of length 5 with a unique middle mode.

**Constraints:**

- `5 <= nums.length <= 1000`
- `-109 <= nums[i] <= 109`

## Hints

- For each index, find the number of subsequences for which it is the unique middle mode. What combinations of values can the two numbers on the left and the right take?
- For example, we can have exactly 1 element on the left equal to the middle and all other elements differ. What other combinations are acceptable?

## Similar Questions

- [唯一中间众数子序列 II](https://leetcode.cn/problems/subsequences-with-a-unique-middle-mode-ii/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def subsequencesWithMiddleMode(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int subsequencesWithMiddleMode(vector<int>& nums) {
        
    }
};
```
