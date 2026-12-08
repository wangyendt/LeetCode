---
id: "3780"
slug: "maximum-sum-of-three-numbers-divisible-by-three"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","sorting","heap-priority-queue"]
ac_rate: 55.601122382905245
likes: 7
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-sum-of-three-numbers-divisible-by-three/"
leetcode_com_url: "https://leetcode.com/problems/maximum-sum-of-three-numbers-divisible-by-three/"
---

# 3780. 能被 3 整除的三元组最大和 / Maximum Sum of Three Numbers Divisible by Three

## 中文题目

给你一个整数数组 `nums`。

你的任务是从 `nums` 中选择 **恰好三个** 整数，使得它们的和能被 3 整除。

返回这类三元组可能产生的 **最大** 和。如果不存在这样的三元组，返回 0。

**示例 1:**

**输入:** nums = \[4,2,3,1\]

**输出:** 9

**解释:**

总和能被 3 整除的有效三元组为：

- `(4, 2, 3)`，和为 `4 + 2 + 3 = 9`。
- `(2, 3, 1)`，和为 `2 + 3 + 1 = 6`。

因此，答案是 9。

**示例 2:**

**输入:** nums = \[2,1,5\]

**输出:** 0

**解释:**

没有三元组的和能被 3 整除，所以答案是 0。

**提示:**

- `3 <= nums.length <= 105`
- `1 <= nums[i] <= 105`

## English Statement

You are given an integer array `nums`.

Your task is to choose **exactly three** integers from `nums` such that their sum is divisible by three.

Return the **maximum** possible sum of such a triplet. If no such triplet exists, return 0.

**Example 1:**

**Input:** nums = \[4,2,3,1\]

**Output:** 9

**Explanation:**

The valid triplets whose sum is divisible by 3 are:

- `(4, 2, 3)` with a sum of `4 + 2 + 3 = 9`.
- `(2, 3, 1)` with a sum of `2 + 3 + 1 = 6`.

Thus, the answer is 9.

**Example 2:**

**Input:** nums = \[2,1,5\]

**Output:** 0

**Explanation:**

No triplet forms a sum divisible by 3, so the answer is 0.

**Constraints:**

- `3 <= nums.length <= 105`
- `1 <= nums[i] <= 105`

## Hints

- Split numbers into groups by `x % 3`.
- Only four valid combinations for `sum % 3 == 0`.
- Possible combinations are `0 + 0 + 0`, `1 + 1 + 1`, `2 + 2 + 2`, `0 + 1 + 2`.
- Sort groups descending, try each combo using top values.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maximumSum(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maximumSum(vector<int>& nums) {
        
    }
};
```
