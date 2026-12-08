---
id: "3686"
slug: "number-of-stable-subsequences"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","dynamic-programming"]
ac_rate: 59.05254560304928
likes: 6
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/number-of-stable-subsequences/"
leetcode_com_url: "https://leetcode.com/problems/number-of-stable-subsequences/"
---

# 3686. 稳定子序列的数量 / Number of Stable Subsequences

## 中文题目

给你一个整数数组 `nums`。

如果一个 **子序列** 中 **不存在连续三个** 元素奇偶性相同（**仅考虑该子序列内**），则称该子序列为**稳定子序列** 。

请返回所有稳定子序列的数量。

由于结果可能非常大，请将答案对 `109 + 7` 取余数后返回。

**子序列** 是一个从数组中通过删除某些元素（或不删除任何元素），并保持剩余元素相对顺序不变的 **非空** 数组。

**示例 1：**

**输入：** nums = \[1,3,5\]

**输出：** 6

**解释：**

- 稳定子序列为：`[1]`, `[3]`, `[5]`, `[1, 3]`, `[1, 5]`, 和 `[3, 5]`。
- 子序列 `[1, 3, 5]` 不稳定，因为它包含三个连续的奇数。因此答案是 6。

**示例 2：**

**输入：** nums = \[2,3,4,2\]

**输出：** 14

**解释：**

- 唯一一个不稳定子序列是 `[2, 4, 2]`，因为它包含三个连续的偶数。
- 所有其他子序列都是稳定子序列。因此答案是 14。

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 105`

## English Statement

You are given an integer array `nums`.

A **subsequence** is **stable** if it does not contain **three consecutive** elements with the **same** parity when the subsequence is read **in order** (i.e., consecutive **inside the subsequence**).

Return the number of stable subsequences.

Since the answer may be too large, return it **modulo** `109 + 7`.

**Example 1:**

**Input:** nums = \[1,3,5\]

**Output:** 6

**Explanation:**

- Stable subsequences are `[1]`, `[3]`, `[5]`, `[1, 3]`, `[1, 5]`, and `[3, 5]`.
- Subsequence `[1, 3, 5]` is not stable because it contains three consecutive odd numbers. Thus, the answer is 6.

**Example 2:**

**Input:** nums = \[2,3,4,2\]

**Output:** 14

**Explanation:**

- The only subsequence that is not stable is `[2, 4, 2]`, which contains three consecutive even numbers.
- All other subsequences are stable. Thus, the answer is 14.

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 10​​​​​​​5`

## Hints

- Any subsequence of length 1 or 2 is always stable.
- A subsequence becomes invalid only if you add a third consecutive element of the same parity.
- Use DP tracking the last element’s parity and how many consecutive of that parity you have (1 or 2).
- For each new number, either start a new subsequence, extend with same parity (if `count < 2`), or extend with different parity (reset count = 1).

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countStableSubsequences(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countStableSubsequences(vector<int>& nums) {
        
    }
};
```
