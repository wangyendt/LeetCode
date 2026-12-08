---
id: "4041"
slug: "minimum-operations-to-form-subset-sum-ii"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","dynamic-programming"]
ac_rate: 65.87993842996408
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-operations-to-form-subset-sum-ii/"
leetcode_com_url: "https://leetcode.com/problems/minimum-operations-to-form-subset-sum-ii/"
---

# 4041. 构造子集和的最少操作次数 II / Minimum Operations to Form Subset Sum II

## 中文题目

给你一个整数数组 `nums` 和一个整数 `sum`。

一次 **操作** 中，选择一个当前值为 `x` 的元素，并将其替换为 `2 * x` 或 `floor(x / 2)`。

对于每个元素，**乘法** 操作和 **除法** 操作可以按照任意顺序执行。

返回所需的 **最少** 操作次数，使得操作后的数组中存在一个 **子集**，其元素之和 **恰好** 等于 `sum`。如果无法做到，则返回 `-1`。

数组的**子集**是从数组中选择若干个元素得到的集合，也可以不选择任何元素。

`floor()` 函数返回除法结果的整数部分。

**示例 1：**

**输入：** nums = \[10,2\], sum = 13

**输出：** 3

**解释：**

- 将 `nums[0] = 10` 除以 2 一次：`10 → 5`，需要 1 次操作。
- 将 `nums[1] = 2` 连续乘以 2 两次：`2 → 4 → 8`，需要 2 次操作。
- 执行这些操作后，`nums = [5, 8]`。子集 `{5, 8}` 的元素和为 13，总共使用了 3 次操作。

**示例 2：**

**输入：** nums = \[6,3\], sum = 8

**输出：** 2

**解释：**

- 通过 2 次操作将 `nums[1] = 3` 变为 2：

  - 先将 `nums[1]` 除以 2，得到 1。
  - 再将 `nums[1] = 1` 乘以 2，得到 2。
- 执行这些操作后，`nums = [6, 2]`。子集 `{6, 2}` 的元素和为 8，总共使用了 2 次操作。

**示例 3：**

**输入：** nums = \[2,2\], sum = 7

**输出：** -1

**解释：**

- 不存在任何操作序列，能够使 `nums` 的某个子集的元素和等于 7，因此答案为 `-1`。

**提示：**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 500`
- `1 <= sum <= 5000`

## English Statement

You are given an integer array `nums` and an integer `sum`.

In one **operation**, choose an element with current value `x` and replace it with either `2 * x` or `floor(x / 2)`.

For each element, **multiplication** and **division** operations may be performed in any order.

Return the **minimum** number of operations needed so that some subset of the resulting array has a sum **exactly** equal to `sum`. If it is impossible, return -1.

The `floor()` function returns the integer part of the division.

**Example 1:**

**Input:** nums = \[10,2\], sum = 13

**Output:** 3

**Explanation:**

- Divide `nums[0] = 10` once: `10 → 5`, costing 1 operation.
- Multiply `nums[1] = 2` twice: `2 → 4 → 8`, costing 2 operations.
- After these operations, `nums = [5, 8]`. The subset `{5, 8}` sums to 13 using 3 operations in total.

**Example 2:**

**Input:** nums = \[6,3\], sum = 8

**Output:** 2

**Explanation:**​​​​​​​

- Turn `nums[1] = 3` into 2 using 2 operations:

  - Divide `nums[1]` to get 1.
  - Multiply `nums[1] = 1` to get 2.
- After these operations, `nums = [6, 2]`. The subset `{6, 2}` sums to 8 using 2 operations in total.

**Example 3:**

**Input:** nums = \[2,2\], sum = 7

**Output:** -1

**Explanation:**

- No sequence of operations lets a subset of `nums` sum to 7, so the answer is -1.

**Constraints:**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 500`
- `1 <= sum <= 5000`

## Hints

- In a shortest sequence of operations on one element, a multiplication followed later by a division can be canceled when they become adjacent. This lets you characterize an optimal sequence as some number of divisions followed by some number of multiplications.
- Enumerate the values of the form obtained by repeatedly dividing `x`, then repeatedly doubling the result, keeping only values at most `sum` and the minimum cost for each. Combine these per-element choices with knapsack DP.

## Similar Questions

- [构造子集和的最少操作次数 I](https://leetcode.cn/problems/minimum-operations-to-form-subset-sum-i/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minOperations(self, nums: list[int], sum: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minOperations(vector<int>& nums, int sum) {
        
    }
};
```
