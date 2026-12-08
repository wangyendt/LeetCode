---
id: "3825"
slug: "longest-strictly-increasing-subsequence-with-non-zero-bitwise-and"
difficulty: "Medium"
category: "Algorithms"
tags: []
ac_rate: 51.02286401925391
likes: 8
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/longest-strictly-increasing-subsequence-with-non-zero-bitwise-and/"
leetcode_com_url: "https://leetcode.com/problems/longest-strictly-increasing-subsequence-with-non-zero-bitwise-and/"
---

# 3825. 按位与结果非零的最长上升子序列 / Longest Strictly Increasing Subsequence With Non-Zero Bitwise AND

## 中文题目

给你一个整数数组 `nums`。

返回 `nums` 中按位 **与（AND）** 结果为 **非零** 的 **最长严格递增子序列** 的长度。如果不存在这样的 **子序列**，返回 0。

**子序列** 是指从另一个数组中删除一些或不删除元素，且不改变剩余元素顺序而得到的 **非空** 数组。

**示例 1：**

**输入：** nums = \[5,4,7\]

**输出：** 2

**解释：**

一个最长严格递增子序列是 `[5, 7]`。按位与的结果是 `5 AND 7 = 5`，结果为非零。

**示例 2：**

**输入：** nums = \[2,3,6\]

**输出：** 3

**解释：**

最长严格递增子序列是 `[2, 3, 6]`。按位与的结果是 `2 AND 3 AND 6 = 2`，结果为非零。

**示例 3：**

**输入：** nums = \[0,1\]

**输出：** 1

**解释：**

一个最长严格递增子序列是 `[1]`。按位与的结果是 1，结果为非零。

**提示：**

- `1 <= nums.length <= 105`
- `0 <= nums[i] <= 109`

## English Statement

You are given an integer array `nums`.

Return the length of the **longest strictly increasing subsequence** in `nums` whose bitwise **AND** is **non-zero**. If no such **subsequence** exists, return 0.

**Example 1:**

**Input:** nums = \[5,4,7\]

**Output:** 2

**Explanation:**

One longest strictly increasing subsequence is `[5, 7]`. The bitwise AND is `5 AND 7 = 5`, which is non-zero.

**Example 2:**

**Input:** nums = \[2,3,6\]

**Output:** 3

**Explanation:**

The longest strictly increasing subsequence is `[2, 3, 6]`. The bitwise AND is `2 AND 3 AND 6 = 2`, which is non-zero.

**Example 3:**

**Input:** nums = \[0,1\]

**Output:** 1

**Explanation:**

One longest strictly increasing subsequence is `[1]`. The bitwise AND is 1, which is non-zero.

**Constraints:**

- `1 <= nums.length <= 105`
- `0 <= nums[i] <= 109`​​​​​​​

## Hints

- Solve bit-by-bit for each `b` in `0..30`.
- Filter: take elements with bit `b` set, preserving order.
- On that filtered sequence compute the longest increasing subsequence (LIS).
- Return the maximum LIS over all bits; if no candidates return `0`.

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
