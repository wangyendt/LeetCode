---
id: "3781"
slug: "maximum-score-after-binary-swaps"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","string","heap-priority-queue"]
ac_rate: 46.60826594788859
likes: 5
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-score-after-binary-swaps/"
leetcode_com_url: "https://leetcode.com/problems/maximum-score-after-binary-swaps/"
---

# 3781. 二进制交换后的最大分数 / Maximum Score After Binary Swaps

## 中文题目

给你一个长度为 `n` 的整数数组 `nums` 和一个相同长度的二进制字符串 `s`。

一开始，你的分数为 0。对于每一个 `s[i] = '1'` 的下标 `i`，都会为分数贡献 `nums[i]`。

你可以执行 **任意** 次操作（包括零次）。在一次操作中，你可以选择一个下标 `i`（`0 <= i < n - 1`），满足 `s[i] = '0'` 且 `s[i + 1] = '1'`，并交换这两个字符。

返回一个整数，表示你可以获得的 **最大可能分数**。

**示例 1：**

**输入：** nums = \[2,1,5,2,3\], s = "01010"

**输出：** 7

**解释：**

我们可以执行以下交换操作：

- 在下标 `i = 0` 处交换：`"01010"` 变为 `"10010"`
- 在下标 `i = 2` 处交换：`"10010"` 变为 `"10100"`

下标 0 和 2 包含 `'1'`，贡献的分数为 `nums[0] + nums[2] = 2 + 5 = 7`。这是可以获得的最大分数。

**示例 2：**

**输入：** nums = \[4,7,2,9\], s = "0000"

**输出：** 0

**解释：**

字符串 `s` 中没有字符 `'1'`，因此无法执行交换操作。分数保持为 0。

**提示：**

- `n == nums.length == s.length`
- `1 <= n <= 105`
- `1 <= nums[i] <= 109`
- `s[i]` 是 `'0'` 或 `'1'`

## English Statement

You are given an integer array `nums` of length `n` and a binary string `s` of the same length.

Initially, your score is 0. Each index `i` where `s[i] = '1'` contributes `nums[i]` to the score.

You may perform **any** number of operations (including zero). In one operation, you may choose an index `i` such that `0 <= i < n - 1`, where `s[i] = '0'`, and `s[i + 1] = '1'`, and swap these two characters.

Return an integer denoting the **maximum possible score** you can achieve.

**Example 1:**

**Input:** nums = \[2,1,5,2,3\], s = "01010"

**Output:** 7

**Explanation:**

We can perform the following swaps:

- Swap at index `i = 0`: `"01010"` changes to `"10010"`
- Swap at index `i = 2`: `"10010"` changes to `"10100"`

Positions 0 and 2 contain `'1'`, contributing `nums[0] + nums[2] = 2 + 5 = 7`. This is maximum score achievable.

**Example 2:**

**Input:** nums = \[4,7,2,9\], s = "0000"

**Output:** 0

**Explanation:**

There are no `'1'` characters in `s`, so no swaps can be performed. The score remains 0.

**Constraints:**

- `n == nums.length == s.length`
- `1 <= n <= 105`
- `1 <= nums[i] <= 109`
- `s[i]` is either `'0'` or `'1'`

## Hints

- The problem can be solved greedily
- The operation only allows `'1'`s to move backward
- Going from left to right, maintain a priority queue (max heap)
- When at a `'1'`, pop the top of the priority queue if it is not empty

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maximumScore(self, nums: List[int], s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maximumScore(vector<int>& nums, string s) {
        
    }
};
```
