---
id: "3539"
slug: "find-sum-of-array-product-of-magical-sequences"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","array","math","dynamic-programming","bitmask","combinatorics"]
ac_rate: 70.0285025213769
likes: 25
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-sum-of-array-product-of-magical-sequences/"
leetcode_com_url: "https://leetcode.com/problems/find-sum-of-array-product-of-magical-sequences/"
---

# 3539. 魔法序列的数组乘积之和 / Find Sum of Array Product of Magical Sequences

## 中文题目

给你两个整数 `m` 和 `k`，和一个整数数组 `nums`。

一个整数序列 `seq` 如果满足以下条件，被称为 **魔法** 序列：

- `seq` 的序列长度为 `m`。
- `0 <= seq[i] < nums.length`
- `2seq[0] + 2seq[1] + ... + 2seq[m - 1]` 的 **二进制形式** 有 `k` 个 **置位**。

这个序列的 **数组乘积** 定义为 `prod(seq) = (nums[seq[0]] * nums[seq[1]] * ... * nums[seq[m - 1]])`。

返回所有有效 **魔法** 序列的 **数组乘积** 的 **总和** 。

由于答案可能很大，返回结果对 `109 + 7` **取模**。

**置位** 是指一个数字的二进制表示中值为 1 的位。

**示例 1:**

**输入:** m = 5, k = 5, nums = \[1,10,100,10000,1000000\]

**输出:** 991600007

**解释:**

所有 `[0, 1, 2, 3, 4]` 的排列都是魔法序列，每个序列的数组乘积是 10<sup>13</sup>。

**示例 2:**

**输入:** m = 2, k = 2, nums = \[5,4,3,2,1\]

**输出:** 170

**解释:**

魔法序列有 `[0, 1]`，`[0, 2]`，`[0, 3]`，`[0, 4]`，`[1, 0]`，`[1, 2]`，`[1, 3]`，`[1, 4]`，`[2, 0]`，`[2, 1]`，`[2, 3]`，`[2, 4]`，`[3, 0]`，`[3, 1]`，`[3, 2]`，`[3, 4]`，`[4, 0]`，`[4, 1]`，`[4, 2]` 和 `[4, 3]`。

**示例 3:**

**输入:** m = 1, k = 1, nums = \[28\]

**输出:** 28

**解释:**

唯一的魔法序列是 `[0]`。

**提示:**

- `1 <= k <= m <= 30`
- `1 <= nums.length <= 50`
- `1 <= nums[i] <= 108`

## English Statement

You are given two integers, `m` and `k`, and an integer array `nums`.

A sequence of integers `seq` is called **magical** if:

- `seq` has a size of `m`.
- `0 <= seq[i] < nums.length`
- The **binary representation** of `2seq[0] + 2seq[1] + ... + 2seq[m - 1]` has `k` **set bits**.

The **array product** of this sequence is defined as `prod(seq) = (nums[seq[0]] * nums[seq[1]] * ... * nums[seq[m - 1]])`.

Return the **sum** of the **array products** for all valid **magical** sequences.

Since the answer may be large, return it **modulo** `109 + 7`.

A **set bit** refers to a bit in the binary representation of a number that has a value of 1.

**Example 1:**

**Input:** m = 5, k = 5, nums = \[1,10,100,10000,1000000\]

**Output:** 991600007

**Explanation:**

All permutations of `[0, 1, 2, 3, 4]` are magical sequences, each with an array product of 10<sup>13</sup>.

**Example 2:**

**Input:** m = 2, k = 2, nums = \[5,4,3,2,1\]

**Output:** 170

**Explanation:**

The magical sequences are `[0, 1]`, `[0, 2]`, `[0, 3]`, `[0, 4]`, `[1, 0]`, `[1, 2]`, `[1, 3]`, `[1, 4]`, `[2, 0]`, `[2, 1]`, `[2, 3]`, `[2, 4]`, `[3, 0]`, `[3, 1]`, `[3, 2]`, `[3, 4]`, `[4, 0]`, `[4, 1]`, `[4, 2]`, and `[4, 3]`.

**Example 3:**

**Input:** m = 1, k = 1, nums = \[28\]

**Output:** 28

**Explanation:**

The only magical sequence is `[0]`.

**Constraints:**

- `1 <= k <= m <= 30`
- `1 <= nums.length <= 50`
- `1 <= nums[i] <= 108`

## Hints

- Use Dynamic Programming
- Let `dp[i][j][mask]` be the state after choosing `i` numbers (indices)
- The partial sum `S = 2^(seq[0]) + 2^(seq[1]) + ... + 2^(seq[i - 1])` has produced exactly `j` set bits once you’ve fully propagated any carries
- The `mask` represents the "window" of lower-order bits from `S` that have not yet been fully processed (i.e. bits that might later create new set bits when additional terms are added)
- Use combinatorics
- How many ways are there to permute a sequence of entities where some are repetitive?

## Similar Questions

- [除了自身以外数组的乘积](https://leetcode.cn/problems/product-of-array-except-self/) (Medium)
- [仅含置位位的最小整数](https://leetcode.cn/problems/smallest-number-with-all-set-bits/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def magicalSum(self, m: int, k: int, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int magicalSum(int m, int k, vector<int>& nums) {
        
    }
};
```
