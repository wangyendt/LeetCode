---
id: "2862"
slug: "maximum-element-sum-of-a-complete-subset-of-indices"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","math","number-theory"]
ac_rate: 53.11229946524064
likes: 24
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-element-sum-of-a-complete-subset-of-indices/"
leetcode_com_url: "https://leetcode.com/problems/maximum-element-sum-of-a-complete-subset-of-indices/"
---

# 2862. 完全子集的最大元素和 / Maximum Element-Sum of a Complete Subset of Indices

## 中文题目

给你一个下标从 **1** 开始、由 `n` 个整数组成的数组。你需要从 `nums` 选择一个 **完全集**，其中每对元素下标的乘积都是一个 完全平方数，例如选择 `ai` 和 `aj` ，`i * j` 一定是完全平方数。

返回 **完全子集** 所能取到的 **最大元素和** 。

**示例 1：**

**输入：**nums = \[8,7,3,5,7,2,4,9\]

**输出：**16

**解释：**

我们选择下标为 2 和 8 的元素，并且 `2 * 8` 是一个完全平方数。

**示例 2：**

**输入：**nums = \[8,10,3,8,1,13,7,9,4\]

**输出：**20

**解释：**

我们选择下标为 1, 4, 9 的元素。`1 * 4`, `1 * 9`, `4 * 9` 是完全平方数。

**提示：**

- `1 <= n == nums.length <= 104`
- `1 <= nums[i] <= 109`

## English Statement

You are given a **1****-indexed** array `nums`. Your task is to select a **complete subset** from `nums` where every pair of selected indices multiplied is a perfect square,. i. e. if you select `ai` and `aj`, `i * j` must be a perfect square.

Return the *sum* of the complete subset with the *maximum sum*.

**Example 1:**

**Input:** nums = \[8,7,3,5,7,2,4,9\]

**Output:** 16

**Explanation:**

We select elements at indices 2 and 8 and `2 * 8` is a perfect square.

**Example 2:**

**Input:** nums = \[8,10,3,8,1,13,7,9,4\]

**Output:** 20

**Explanation:**

We select elements at indices 1, 4, and 9. `1 * 4`, `1 * 9`, `4 * 9` are perfect squares.

**Constraints:**

- `1 <= n == nums.length <= 104`
- `1 <= nums[i] <= 109`

## Hints

- Define **P(x)** as the product of primes **p** with odd exponents in **x**'s factorization. Examples: For `x = 18`, factorization `21 × 32`, **P(18) = 2**; for `x = 45`, factorization `32 × 51`, **P(45) = 5**; for `x = 50`, factorization `21 × 52`, **P(50) = 2**; for `x = 210`, factorization `21 × 31 × 51 × 71`, **P(210) = 210**.
- If `P(i) = P(j)`, `nums[i]` and `nums[j]` can be grouped together.
- Pick the group with the largest sum.

## Similar Questions

- [带限制的子序列和](https://leetcode.cn/problems/constrained-subsequence-sum/) (Hard)
- [最大交替子序列和](https://leetcode.cn/problems/maximum-alternating-subsequence-sum/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maximumSum(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maximumSum(vector<int>& nums) {
        
    }
};
```
