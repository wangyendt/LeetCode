---
id: "4010"
slug: "maximize-pair-strength-using-gcd"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","math","enumeration","number-theory"]
ac_rate: 56.58914728682171
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximize-pair-strength-using-gcd/"
leetcode_com_url: "https://leetcode.com/problems/maximize-pair-strength-using-gcd/"
---

# 4010. 数对的最大强度 / Maximize Pair Strength Using GCD

## 中文题目

给你一个整数数组 `nums`。

选择 **恰好一对** 不同下标 `i` 和 `j`。该数对的 **强度** 定义为：

`(nums[i] * nums[j]) / gcd(nums[i], nums[j])2`

返回所有可能数对中的 **最大** 强度。

`gcd(a, b)` 表示 `a` 和 `b` 的 **最大公约数** 。

**示例 1：**

**输入：** nums = \[2,3,5\]

**输出：** 15

**解释：**

选择 `i = 1` 和 `j = 2`，得到强度：

`(3 * 5) / gcd(3, 5)2 = 15 / 1 = 15`，这是所有数对中的最大值。

**示例 2：**

**输入：** nums = \[4,6,8\]

**输出：** 12

**解释：**

选择 `i = 1` 和 `j = 2`，得到强度：

`(6 * 8) / gcd(6, 8)2 = 48 / 4 = 12`，这是所有数对中的最大值。

**示例 3：**

**输入：** nums = \[3,3\]

**输出：** 1

**解释：**

选择 `i = 0` 和 `j = 1`，得到强度：

`(3 * 3) / gcd(3, 3)2 = 9 / 9 = 1`，这是唯一数对的强度。

**提示：**

- `2 <= nums.length <= 2000`
- `1 <= nums[i] <= 105`

## English Statement

You are given an integer array `nums`.

Choose exactly one pair of distinct indices `i` and `j`. The strength of the pair is defined as `(nums[i] * nums[j]) / gcd(nums[i], nums[j])2`.

Return the maximum strength over all possible pairs.

**Example 1:**

**Input:** nums = \[2,3,5\]

**Output:** 15

**Explanation:**

Choosing `i = 1` and `j = 2` gives strength `(3 * 5) / gcd(3, 5)2 = 15 / 1 = 15`, which is the maximum over all pairs.

**Example 2:**

**Input:** nums = \[4,6,8\]

**Output:** 12

**Explanation:**

Choosing `i = 1` and `j = 2` gives strength `(6 * 8) / gcd(6, 8)2 = 48 / 4 = 12`, which is the maximum over all pairs.

**Example 3:**

**Input:** nums = \[3,3\]

**Output:** 1

**Explanation:**

Choosing `i = 0` and `j = 1` gives strength `(3 * 3) / gcd(3, 3)2 = 9 / 9 = 1`, the maximum over all pairs.

**Constraints:**

- `2 <= nums.length <= 2000`
- `1 <= nums[i] <= 105`

## Hints

- Try every pair of distinct indices and compute its strength directly.
- Use 64-bit integers when multiplying the two values.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxPairStrength(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maxPairStrength(vector<int>& nums) {
        
    }
};
```
