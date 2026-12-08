---
id: "3702"
slug: "longest-subsequence-with-non-zero-bitwise-xor"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","array"]
ac_rate: 60.71739859202145
likes: 13
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/longest-subsequence-with-non-zero-bitwise-xor/"
leetcode_com_url: "https://leetcode.com/problems/longest-subsequence-with-non-zero-bitwise-xor/"
---

# 3702. 按位异或非零的最长子序列 / Longest Subsequence With Non-Zero Bitwise XOR

## 中文题目

给你一个整数数组 `nums`。

返回 `nums` 中 **按位异或**（XOR）计算结果 **非零** 的 **最长子序列** 的长度。如果不存在这样的 **子序列** ，返回 0 。

**子序列** 是一个 **非空** 数组，可以通过从原数组中删除一些或不删除任何元素（不改变剩余元素的顺序）派生而来。

**示例 1：**

**输入：** nums = \[1,2,3\]

**输出：** 2

**解释：**

最长子序列之一是 `[2, 3]`。按位异或计算为 `2 XOR 3 = 1`，它是非零的。

**示例 2：**

**输入：** nums = \[2,3,4\]

**输出：** 3

**解释：**

最长子序列是 `[2, 3, 4]`。按位异或计算为 `2 XOR 3 XOR 4 = 5`，它是非零的。

**提示：**

- `1 <= nums.length <= 105`
- `0 <= nums[i] <= 109`

## English Statement

You are given an integer array `nums`.

Return the length of the **longest subsequence** in `nums` whose bitwise **XOR** is **non-zero**. If no such **subsequence** exists, return 0.

**Example 1:**

**Input:** nums = \[1,2,3\]

**Output:** 2

**Explanation:**

One longest subsequence is `[2, 3]`. The bitwise XOR is computed as `2 XOR 3 = 1`, which is non-zero.

**Example 2:**

**Input:** nums = \[2,3,4\]

**Output:** 3

**Explanation:**

The longest subsequence is `[2, 3, 4]`. The bitwise XOR is computed as `2 XOR 3 XOR 4 = 5`, which is non-zero.

**Constraints:**

- `1 <= nums.length <= 105`
- `0 <= nums[i] <= 109`

## Hints

- What happens if you take the entire array?
- If the XOR of the entire array is 0, can removing one element help?
- What if all elements are 0?

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def longestSubsequence(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int longestSubsequence(vector<int>& nums) {
        
    }
};
```
