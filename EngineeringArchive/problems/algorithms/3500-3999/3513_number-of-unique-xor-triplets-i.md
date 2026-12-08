---
id: "3513"
slug: "number-of-unique-xor-triplets-i"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","array","math"]
ac_rate: 58.03494700658837
likes: 19
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/number-of-unique-xor-triplets-i/"
leetcode_com_url: "https://leetcode.com/problems/number-of-unique-xor-triplets-i/"
---

# 3513. 不同 XOR 三元组的数目 I / Number of Unique XOR Triplets I

## 中文题目

给你一个长度为 `n` 的整数数组 `nums`，其中 `nums` 是范围 `[1, n]` 内所有数的 **排列** 。

**XOR 三元组** 定义为三个元素的异或值 `nums[i] XOR nums[j] XOR nums[k]`，其中 `i <= j <= k`。

返回所有可能三元组 `(i, j, k)` 中 **不同** 的 XOR 值的数量。

**排列** 是一个集合中所有元素的重新排列。

**示例 1：**

**输入：** nums = \[1,2\]

**输出：** 2

**解释：**

所有可能的 XOR 三元组值为：

- `(0, 0, 0) → 1 XOR 1 XOR 1 = 1`
- `(0, 0, 1) → 1 XOR 1 XOR 2 = 2`
- `(0, 1, 1) → 1 XOR 2 XOR 2 = 1`
- `(1, 1, 1) → 2 XOR 2 XOR 2 = 2`

不同的 XOR 值为 `{1, 2}`，因此输出为 2。

**示例 2：**

**输入：** nums = \[3,1,2\]

**输出：** 4

**解释：**

可能的 XOR 三元组值包括：

- `(0, 0, 0) → 3 XOR 3 XOR 3 = 3`
- `(0, 0, 1) → 3 XOR 3 XOR 1 = 1`
- `(0, 0, 2) → 3 XOR 3 XOR 2 = 2`
- `(0, 1, 2) → 3 XOR 1 XOR 2 = 0`

不同的 XOR 值为 `{0, 1, 2, 3}`，因此输出为 4。

**提示：**

- `1 <= n == nums.length <= 105`
- `1 <= nums[i] <= n`
- `nums` 是从 `1` 到 `n` 的整数的一个排列。

## English Statement

You are given an integer array `nums` of length `n`, where `nums` is a **permutation** of the numbers in the range `[1, n]`.

A **XOR triplet** is defined as the XOR of three elements `nums[i] XOR nums[j] XOR nums[k]` where `i <= j <= k`.

Return the number of **unique** XOR triplet values from all possible triplets `(i, j, k)`.

**Example 1:**

**Input:** nums = \[1,2\]

**Output:** 2

**Explanation:**

The possible XOR triplet values are:

- `(0, 0, 0) → 1 XOR 1 XOR 1 = 1`
- `(0, 0, 1) → 1 XOR 1 XOR 2 = 2`
- `(0, 1, 1) → 1 XOR 2 XOR 2 = 1`
- `(1, 1, 1) → 2 XOR 2 XOR 2 = 2`

The unique XOR values are `{1, 2}`, so the output is 2.

**Example 2:**

**Input:** nums = \[3,1,2\]

**Output:** 4

**Explanation:**

The possible XOR triplet values include:

- `(0, 0, 0) → 3 XOR 3 XOR 3 = 3`
- `(0, 0, 1) → 3 XOR 3 XOR 1 = 1`
- `(0, 0, 2) → 3 XOR 3 XOR 2 = 2`
- `(0, 1, 2) → 3 XOR 1 XOR 2 = 0`

The unique XOR values are `{0, 1, 2, 3}`, so the output is 4.

**Constraints:**

- `1 <= n == nums.length <= 105`
- `1 <= nums[i] <= n`
- `nums` is a permutation of integers from `1` to `n`.

## Hints

- What is the maximum and minimum value we can obtain using the given numbers?
- Can we generate all numbers within that range?
- For `n >= 3` we can obtain all numbers in `[0, 2^(msb(n) + 1) - 1]`, where `msb(n)` is the index of the most significant bit in `n`’s binary representation (i.e., the highest power of 2 less than or equal to `n`). Handle the case when `n <= 2` separately.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def uniqueXorTriplets(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int uniqueXorTriplets(vector<int>& nums) {
        
    }
};
```
