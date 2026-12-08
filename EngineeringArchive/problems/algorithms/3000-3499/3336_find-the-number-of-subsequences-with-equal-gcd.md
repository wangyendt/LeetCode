---
id: "3336"
slug: "find-the-number-of-subsequences-with-equal-gcd"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","math","dynamic-programming","greatest-common-divisor","number-theory","euclidean-algorithm"]
ac_rate: 72.60246913580247
likes: 30
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-number-of-subsequences-with-equal-gcd/"
leetcode_com_url: "https://leetcode.com/problems/find-the-number-of-subsequences-with-equal-gcd/"
---

# 3336. 最大公约数相等的子序列数量 / Find the Number of Subsequences With Equal GCD

## 中文题目

给你一个整数数组 `nums`。

请你统计所有满足以下条件的 **非空** 子序列 对 `(seq1, seq2)` 的数量：

- 子序列 `seq1` 和 `seq2` **不相交**，意味着 `nums` 中 **不存在** 同时出现在两个序列中的下标。
- `seq1` 元素的 GCD 等于 `seq2` 元素的 GCD。

返回满足条件的子序列对的总数。

由于答案可能非常大，请返回其对 `109 + 7` **取余** 的结果。

**示例 1：**

**输入：** nums = \[1,2,3,4\]

**输出：** 10

**解释：**

元素 GCD 等于 1 的子序列对有：

- `([1, 2, 3, 4], [1, 2, 3, 4])`
- `([1, 2, 3, 4], [1, 2, 3, 4])`
- `([1, 2, 3, 4], [1, 2, 3, 4])`
- `([1, 2, 3, 4], [1, 2, 3, 4])`
- `([1, 2, 3, 4], [1, 2, 3, 4])`
- `([1, 2, 3, 4], [1, 2, 3, 4])`
- `([1, 2, 3, 4], [1, 2, 3, 4])`
- `([1, 2, 3, 4], [1, 2, 3, 4])`
- `([1, 2, 3, 4], [1, 2, 3, 4])`
- `([1, 2, 3, 4], [1, 2, 3, 4])`

**示例 2：**

**输入：** nums = \[10,20,30\]

**输出：** 2

**解释：**

元素 GCD 等于 10 的子序列对有：

- `([10, 20, 30], [10, 20, 30])`
- `([10, 20, 30], [10, 20, 30])`

**示例 3：**

**输入：** nums = \[1,1,1,1\]

**输出：** 50

**提示：**

- `1 <= nums.length <= 200`
- `1 <= nums[i] <= 200`

## English Statement

You are given an integer array `nums`.

Your task is to find the number of pairs of **non-empty** subsequences `(seq1, seq2)` of `nums` that satisfy the following conditions:

- The subsequences `seq1` and `seq2` are **disjoint**, meaning **no index** of `nums` is common between them.
- The GCD of the elements of `seq1` is equal to the GCD of the elements of `seq2`.

Return the total number of such pairs.

Since the answer may be very large, return it **modulo** `109 + 7`.

**Example 1:**

**Input:** nums = \[1,2,3,4\]

**Output:** 10

**Explanation:**

The subsequence pairs which have the GCD of their elements equal to 1 are:

- `([1, 2, 3, 4], [1, 2, 3, 4])`
- `([1, 2, 3, 4], [1, 2, 3, 4])`
- `([1, 2, 3, 4], [1, 2, 3, 4])`
- `([1, 2, 3, 4], [1, 2, 3, 4])`
- `([1, 2, 3, 4], [1, 2, 3, 4])`
- `([1, 2, 3, 4], [1, 2, 3, 4])`
- `([1, 2, 3, 4], [1, 2, 3, 4])`
- `([1, 2, 3, 4], [1, 2, 3, 4])`
- `([1, 2, 3, 4], [1, 2, 3, 4])`
- `([1, 2, 3, 4], [1, 2, 3, 4])`

**Example 2:**

**Input:** nums = \[10,20,30\]

**Output:** 2

**Explanation:**

The subsequence pairs which have the GCD of their elements equal to 10 are:

- `([10, 20, 30], [10, 20, 30])`
- `([10, 20, 30], [10, 20, 30])`

**Example 3:**

**Input:** nums = \[1,1,1,1\]

**Output:** 50

**Constraints:**

- `1 <= nums.length <= 200`
- `1 <= nums[i] <= 200`

## Hints

- Use dynamic programming to store number of subsequences up till index `i` with GCD `g1` and `g2`.

## Similar Questions

- [找出数组的最大公约数](https://leetcode.cn/problems/find-greatest-common-divisor-of-array/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def subsequencePairCount(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int subsequencePairCount(vector<int>& nums) {
        
    }
};
```
