---
id: "3115"
slug: "maximum-prime-difference"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","math","number-theory","primality-test"]
ac_rate: 64.64010422321138
likes: 45
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-prime-difference/"
leetcode_com_url: "https://leetcode.com/problems/maximum-prime-difference/"
---

# 3115. 质数的最大距离 / Maximum Prime Difference

## 中文题目

给你一个整数数组 `nums`。

返回两个（不一定不同的）质数在 `nums` 中 **下标** 的 **最大距离**。

**示例 1：**

**输入：** nums = \[4,2,9,5,3\]

**输出：** 3

**解释：** `nums[1]`、`nums[3]` 和 `nums[4]` 是质数。因此答案是 `|4 - 1| = 3`。

**示例 2：**

**输入：** nums = \[4,8,2,8\]

**输出：** 0

**解释：** `nums[2]` 是质数。因为只有一个质数，所以答案是 `|2 - 2| = 0`。

**提示：**

- `1 <= nums.length <= 3 * 105`
- `1 <= nums[i] <= 100`
- 输入保证 `nums` 中至少有一个质数。

## English Statement

You are given an integer array `nums`.

Return an integer that is the **maximum** distance between the **indices** of two (not necessarily different) prime numbers in `nums`*.*

**Example 1:**

**Input:** nums = \[4,2,9,5,3\]

**Output:** 3

**Explanation:** `nums[1]`, `nums[3]`, and `nums[4]` are prime. So the answer is `|4 - 1| = 3`.

**Example 2:**

**Input:** nums = \[4,8,2,8\]

**Output:** 0

**Explanation:** `nums[2]` is prime. Because there is just one prime number, the answer is `|2 - 2| = 0`.

**Constraints:**

- `1 <= nums.length <= 3 * 105`
- `1 <= nums[i] <= 100`
- The input is generated such that the number of prime numbers in the `nums` is at least one.

## Hints

- Find all prime numbers in the `nums`.
- Find the first and the last prime number in the `nums`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maximumPrimeDifference(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maximumPrimeDifference(vector<int>& nums) {
        
    }
};
```
