---
id: "3708"
slug: "longest-fibonacci-subarray"
difficulty: "Medium"
category: "Algorithms"
tags: ["array"]
ac_rate: 73.57954545454545
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/longest-fibonacci-subarray/"
leetcode_com_url: "https://leetcode.com/problems/longest-fibonacci-subarray/"
---

# 3708. 最长斐波那契子数组 / Longest Fibonacci Subarray

## 中文题目

给你一个由 **正** 整数组成的数组 `nums`。

**斐波那契** 数组是一个连续序列，其中第三项及其后的每一项都等于这一项前面两项之和。

返回 `nums` 中最长 **斐波那契** 子数组的长度。

**注意:** 长度为 1 或 2 的子数组总是 **斐波那契** 的。

**子数组** 是数组中 **非空** 的连续元素序列。

**示例 1:**

**输入:** nums = \[1,1,1,1,2,3,5,1\]

**输出:** 5

**解释:**

最长的斐波那契子数组是 `nums[2..6] = [1, 1, 2, 3, 5]`。

`[1, 1, 2, 3, 5]` 是斐波那契的，因为 `1 + 1 = 2`, `1 + 2 = 3`, 且 `2 + 3 = 5`。

**示例 2:**

**输入:** nums = \[5,2,7,9,16\]

**输出:** 5

**解释:**

最长的斐波那契子数组是 `nums[0..4] = [5, 2, 7, 9, 16]`。

`[5, 2, 7, 9, 16]` 是斐波那契的，因为 `5 + 2 = 7` ，`2 + 7 = 9` 且 `7 + 9 = 16`。

**示例 3:**

**输入:** nums = \[1000000000,1000000000,1000000000\]

**输出:** 2

**解释:**

最长的斐波那契子数组是 `nums[1..2] = [1000000000, 1000000000]`。

`[1000000000, 1000000000]` 是斐波那契的，因为它的长度为 2。

**提示:**

- `3 <= nums.length <= 105`
- `1 <= nums[i] <= 109`

## English Statement

You are given an array of **positive** integers `nums`.

A **Fibonacci** array is a contiguous sequence whose third and subsequent terms each equal the sum of the two preceding terms.

Return the length of the longest **Fibonacci** **subarray** in `nums`.

**Note:** Subarrays of length 1 or 2 are always **Fibonacci**.

**Example 1:**

**Input:** nums = \[1,1,1,1,2,3,5,1\]

**Output:** 5

**Explanation:**

The longest Fibonacci subarray is `nums[2..6] = [1, 1, 2, 3, 5]`.

`[1, 1, 2, 3, 5]` is Fibonacci because `1 + 1 = 2`, `1 + 2 = 3`, and `2 + 3 = 5`.

**Example 2:**

**Input:** nums = \[5,2,7,9,16\]

**Output:** 5

**Explanation:**

The longest Fibonacci subarray is `nums[0..4] = [5, 2, 7, 9, 16]`.

`[5, 2, 7, 9, 16]` is Fibonacci because `5 + 2 = 7`, `2 + 7 = 9`, and `7 + 9 = 16`.

**Example 3:**

**Input:** nums = \[1000000000,1000000000,1000000000\]

**Output:** 2

**Explanation:**

The longest Fibonacci subarray is `nums[1..2] = [1000000000, 1000000000]`.

`[1000000000, 1000000000]` is Fibonacci because its length is 2.

**Constraints:**

- `3 <= nums.length <= 105`
- `1 <= nums[i] <= 109`

## Hints

- Any subarray of `length <= 2` is valid. Start with length 2.
- If `a[i] == a[i - 1] + a[i - 2]`, extend; otherwise reset length to 2.
- Track the maximum length during one pass.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int longestSubarray(vector<int>& nums) {
        
    }
};
```
