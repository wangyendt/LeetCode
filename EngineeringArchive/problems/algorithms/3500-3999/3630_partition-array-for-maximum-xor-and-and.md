---
id: "3630"
slug: "partition-array-for-maximum-xor-and-and"
difficulty: "Hard"
category: "Algorithms"
tags: ["greedy","bit-manipulation","array","math","enumeration"]
ac_rate: 44.33838051349572
likes: 8
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/partition-array-for-maximum-xor-and-and/"
leetcode_com_url: "https://leetcode.com/problems/partition-array-for-maximum-xor-and-and/"
---

# 3630. 划分数组得到最大异或运算和与运算之和 / Partition Array for Maximum XOR and AND

## 中文题目

给你一个整数数组 `nums`。

将数组划分为 **三** 个（可以为空）子序列 `A`、`B` 和 `C`，使得 `nums` 中的每个元素 **恰好** 属于一个子序列。

你的目标是 **最大化** 以下值：`XOR(A) + AND(B) + XOR(C)`

其中：

- `XOR(arr)` 表示 `arr` 中所有元素的按位异或结果。如果 `arr` 为空，结果定义为 0。
- `AND(arr)` 表示 `arr` 中所有元素的按位与结果。如果 `arr` 为空，结果定义为 0。

返回可实现的最 **大** 值。

**注意:** 如果有多种划分方式得到相同的 **最大** 和，你可以按其中任何一种划分。

**子序列** 是指一个数组通过删除一些或不删除任何元素，不改变剩余元素的顺序得到的元素序列。

**示例 1:**

**输入:** nums = \[2,3\]

**输出:** 5

**解释:**

一个最优划分是：

- `A = [3], XOR(A) = 3`
- `B = [2], AND(B) = 2`
- `C = [], XOR(C) = 0`

最大值为: `XOR(A) + AND(B) + XOR(C) = 3 + 2 + 0 = 5`。因此，答案是 5。

**示例 2:**

**输入:** nums = \[1,3,2\]

**输出:** 6

**解释:**

一个最优划分是：

- `A = [1], XOR(A) = 1`
- `B = [2], AND(B) = 2`
- `C = [3], XOR(C) = 3`

最大值为: `XOR(A) + AND(B) + XOR(C) = 1 + 2 + 3 = 6`。因此，答案是 6。

**示例 3:**

**输入:** nums = \[2,3,6,7\]

**输出:** 15

**解释:**

一个最优划分是：

- `A = [7], XOR(A) = 7`
- `B = [2,3], AND(B) = 2`
- `C = [6], XOR(C) = 6`

最大值为: `XOR(A) + AND(B) + XOR(C) = 7 + 2 + 6 = 15`。因此，答案是 15。

**提示:**

- `1 <= nums.length <= 19`
- `1 <= nums[i] <= 109`

## English Statement

You are given an integer array `nums`.

Partition the array into **three** (possibly empty) subsequences `A`, `B`, and `C` such that every element of `nums` belongs to **exactly** one subsequence.

Your goal is to **maximize** the value of: `XOR(A) + AND(B) + XOR(C)`

where:

- `XOR(arr)` denotes the bitwise XOR of all elements in `arr`. If `arr` is empty, its value is defined as 0.
- `AND(arr)` denotes the bitwise AND of all elements in `arr`. If `arr` is empty, its value is defined as 0.

Return the **maximum** value achievable.

**Note:** If multiple partitions result in the same **maximum** sum, you can consider any one of them.

**Example 1:**

**Input:** nums = \[2,3\]

**Output:** 5

**Explanation:**

One optimal partition is:

- `A = [3], XOR(A) = 3`
- `B = [2], AND(B) = 2`
- `C = [], XOR(C) = 0`

The maximum value of: `XOR(A) + AND(B) + XOR(C) = 3 + 2 + 0 = 5`. Thus, the answer is 5.

**Example 2:**

**Input:** nums = \[1,3,2\]

**Output:** 6

**Explanation:**

One optimal partition is:

- `A = [1], XOR(A) = 1`
- `B = [2], AND(B) = 2`
- `C = [3], XOR(C) = 3`

The maximum value of: `XOR(A) + AND(B) + XOR(C) = 1 + 2 + 3 = 6`. Thus, the answer is 6.

**Example 3:**

**Input:** nums = \[2,3,6,7\]

**Output:** 15

**Explanation:**

One optimal partition is:

- `A = [7], XOR(A) = 7`
- `B = [2,3], AND(B) = 2`
- `C = [6], XOR(C) = 6`

The maximum value of: `XOR(A) + AND(B) + XOR(C) = 7 + 2 + 6 = 15`. Thus, the answer is 15.

**Constraints:**

- `1 <= nums.length <= 19`
- `1 <= nums[i] <= 109`

## Hints

- Brute-force all subsets for `B`.
- Let `s` = XOR of all elements not in `B`.
- We want to choose a value `x` (a subset‐XOR of the "remaining" elements) to maximize `x + (s XOR x)`.
- Observe that `x + (s XOR x) = s + 2 * (x AND ~s)`.
- To do this efficiently, build a linear XOR basis over the values `nums[j] & ~s` for each index `j` not in `B`.
- Finally, greedily extract the maximum `x` from that basis.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maximizeXorAndXor(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maximizeXorAndXor(vector<int>& nums) {
        
    }
};
```
