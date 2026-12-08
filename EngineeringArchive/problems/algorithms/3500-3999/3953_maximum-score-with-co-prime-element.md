---
id: "3953"
slug: "maximum-score-with-co-prime-element"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","hash-table","math","combinatorics","enumeration","number-theory"]
ac_rate: 37.850746268656714
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-score-with-co-prime-element/"
leetcode_com_url: "https://leetcode.com/problems/maximum-score-with-co-prime-element/"
---

# 3953. 互质元素的最大得分 / Maximum Score with Co-Prime Element

## 中文题目

给你一个长度为 `n` 的整数数组 `nums` 和一个整数 `maxVal`。

你 **可以** 将 `nums` 中的任意元素更改为 **小于或等于** `maxVal` 的任意正整数。每次这样的更改代价为 1。

如果两个整数的 **最大公约数（GCD）** 为 1，则这两个整数 **互质**。

在所有修改之后，你 **必须** 选择一个下标 `i`，使得 `nums[i]` 与所有其他元素 `nums[j]` **互质**。

令：

- `selectedValue` 为修改后 `nums[i]` 的最终值。
- `modificationCost` 为更改的元素总数。

得分定义为 `score = selectedValue - modificationCost`

返回 **最大** 可能得分。

`gcd(a, b)` 表示 `a` 和 `b` 的 **最大公约数**。

**示例 1：**

**输入：** nums = \[3,4,6\], maxVal = 5

**输出：** 4

**解释：**

将 `nums[2]` 从 6 更改为 5，代价为 1。选择 `nums[2] = 5`，因为它与 3 和 4 互质。

- `selectedValue = 5`
- `modificationCost = 1`
- 得分为 `5 - 1 = 4`

**示例 2：**

**输入：** nums = \[1,2,3\], maxVal = 4

**输出：** 3

**解释：**

不需要进行任何修改。选择 `nums[2] = 3`，因为它与 1 和 2 互质。

- `selectedValue = 3`
- `modificationCost = 0`
- 得分为 `3 - 0 = 3`

**示例 3：**

**输入：** nums = \[2,2\], maxVal = 1

**输出：** 1

**解释：**

将 `nums[0]` 从 2 更改为 1，代价为 1。选择 `nums[1] = 2`，因为它与 1 互质。

- `selectedValue = 2`
- `modificationCost = 1`
- 得分为 `2 - 1 = 1`

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 105`
- `1 <= maxVal <= 105`

## English Statement

You are given an integer array `nums` of length `n` and an integer `maxVal`.

You **may** change any element in `nums` to any positive integer **less than or equal** to `maxVal`. Each such change costs 1.

Two integers are **co-prime** if their **greatest common divisor (GCD)** is 1.

After all modifications, you **must** choose an index `i` such that, `nums[i]` is **co-prime** with every other element `nums[j]`.

Let:

- `selectedValue` be the final value of `nums[i]` after modifications.
- `modificationCost` be the total number of elements changed.

The score is defined as `score = selectedValue - modificationCost`.

Return the **maximum** possible score.

**Example 1:**

**Input:** nums = \[3,4,6\], maxVal = 5

**Output:** 4

**Explanation:**

Change `nums[2]` from 6 to 5, which costs 1. Choose `nums[2] = 5`, since it is co-prime with 3 and 4.

- `selectedValue = 5`
- `modificationCost = 1`
- The score is `5 - 1 = 4`

**Example 2:**

**Input:** nums = \[1,2,3\], maxVal = 4

**Output:** 3

**Explanation:**

No modifications are required. Choose `nums[2] = 3`, since it is co-prime with 1 and 2.

- `selectedValue = 3`
- `modificationCost = 0`
- The score is `3 - 0 = 3`

**Example 3:**

**Input:** nums = \[2,2\], maxVal = 1

**Output:** 1

**Explanation:**

Change `nums[0]` from 2 to 1, which costs 1. Choose `nums[1] = 2`, since it is co-prime with 1.

- `selectedValue = 2`
- `modificationCost = 1`
- The score is ​​​​​​​`2 - 1 = 1`

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 105`
- `1 <= maxVal <= 10​​​​​​​5`

## Hints

- For a fixed chosen value `x`, every other element not co-prime with `x` must be changed.
- Precompute how many numbers in `nums` are divisible by each value, then use inclusion-exclusion over the prime factors of `x` to count elements sharing a common factor with `x`.
- Try all possible selected values: existing values in `nums`, and values up to `maxVal` that can be created by changing the selected element.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxScore(self, nums: List[int], maxVal: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxScore(vector<int>& nums, int maxVal) {
        
    }
};
```
