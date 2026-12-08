---
id: "3514"
slug: "number-of-unique-xor-triplets-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","array","math","enumeration"]
ac_rate: 53.33082659647803
likes: 16
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/number-of-unique-xor-triplets-ii/"
leetcode_com_url: "https://leetcode.com/problems/number-of-unique-xor-triplets-ii/"
---

# 3514. 不同 XOR 三元组的数目 II / Number of Unique XOR Triplets II

## 中文题目

给你一个整数数组 `nums` 。

**XOR 三元组** 定义为三个元素的异或值 `nums[i] XOR nums[j] XOR nums[k]`，其中 `i <= j <= k`。

返回所有可能三元组 `(i, j, k)` 中 **不同** 的 XOR 值的数量。

**示例 1：**

**输入：** nums = \[1,3\]

**输出：** 2

**解释：**

所有可能的 XOR 三元组值为：

- `(0, 0, 0) → 1 XOR 1 XOR 1 = 1`
- `(0, 0, 1) → 1 XOR 1 XOR 3 = 3`
- `(0, 1, 1) → 1 XOR 3 XOR 3 = 1`
- `(1, 1, 1) → 3 XOR 3 XOR 3 = 3`

不同的 XOR 值为 `{1, 3}` 。因此输出为 2 。

**示例 2：**

**输入：** nums = \[6,7,8,9\]

**输出：** 4

**解释：**

不同的 XOR 值为 `{6, 7, 8, 9}` 。因此输出为 4 。

**提示：**

- `1 <= nums.length <= 1500`
- `1 <= nums[i] <= 1500`

## English Statement

You are given an integer array `nums`.

A **XOR triplet** is defined as the XOR of three elements `nums[i] XOR nums[j] XOR nums[k]` where `i <= j <= k`.

Return the number of **unique** XOR triplet values from all possible triplets `(i, j, k)`.

**Example 1:**

**Input:** nums = \[1,3\]

**Output:** 2

**Explanation:**

The possible XOR triplet values are:

- `(0, 0, 0) → 1 XOR 1 XOR 1 = 1`
- `(0, 0, 1) → 1 XOR 1 XOR 3 = 3`
- `(0, 1, 1) → 1 XOR 3 XOR 3 = 1`
- `(1, 1, 1) → 3 XOR 3 XOR 3 = 3`

The unique XOR values are `{1, 3}`. Thus, the output is 2.

**Example 2:**

**Input:** nums = \[6,7,8,9\]

**Output:** 4

**Explanation:**

The possible XOR triplet values are `{6, 7, 8, 9}`. Thus, the output is 4.

**Constraints:**

- `1 <= nums.length <= 1500`
- `1 <= nums[i] <= 1500`

## Hints

- What is the maximum possible XOR value achievable by any triplet?
- Let the maximum possible XOR value be stored in `max_xor`.
- For each index `i`, consider all pairs of indices `(j, k)` such that `i <= j <= k`. For each such pair, compute the triplet XOR as `nums[i] XOR nums[j] XOR nums[k]`.
- You can optimize the calculation by precomputing or reusing intermediate XOR results. For example, after fixing an index `i`, compute XORs of pairs `(j, k)` in `O(n2)` time instead of checking all three indices independently.
- Finally, count the number of unique XOR values obtained from all triplets.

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
