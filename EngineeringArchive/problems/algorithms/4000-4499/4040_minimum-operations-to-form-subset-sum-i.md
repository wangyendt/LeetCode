---
id: "4040"
slug: "minimum-operations-to-form-subset-sum-i"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming"]
ac_rate: 64.47688564476886
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-operations-to-form-subset-sum-i/"
leetcode_com_url: "https://leetcode.com/problems/minimum-operations-to-form-subset-sum-i/"
---

# 4040. 构造子集和的最少操作次数 I / Minimum Operations to Form Subset Sum I

## 中文题目

给你一个整数数组 `nums` 和一个整数 `sum`。

一次 **操作** 中，选择一个当前值为 `x` 的元素，并将其替换为 `2 * x` 或 `floor(x / 2)`。

对于每个元素，对其执行的所有 **乘法** 操作都必须发生在任何 **除法** 操作之前。

返回所需的 **最少** 操作次数，使得操作后的数组中存在一个 **子集**，其元素之和 **恰好** 等于 `sum`。如果无法做到，则返回 `-1`。

数组的 **子集** 是从数组中选择若干个元素得到的集合，也可以不选择任何元素。

`floor()` 函数返回除法结果的整数部分。

**示例 1：**

**输入：** nums = \[5,6,10\], sum = 4

**输出：** 3

**解释：**

- 将 `nums[0] = 5` 连续除以 2 两次：`5 → 2 → 1`，需要 2 次操作。
- 将 `nums[1] = 6` 除以 2 一次：`6 → 3`，需要 1 次操作。
- 执行这些操作后，`nums = [1, 3, 10]`。子集 `{1, 3}` 的元素和为 4，总共使用了 3 次操作。

**示例 2：**

**输入：** nums = \[10,2\], sum = 13

**输出：** 3

**解释：**

- 将 `nums[0] = 10` 除以 2 一次：`10 → 5`，需要 1 次操作。
- 将 `nums[1] = 2` 连续乘以 2 两次：`2 → 4 → 8`，需要 2 次操作。
- 执行这些操作后，`nums = [5, 8]`。子集 `{5, 8}` 的元素和为 13，总共使用了 3 次操作。

**示例 3：**

**输入：** nums = \[6,3\], sum = 8

**输出：** -1

**解释：**

- 不存在任何操作序列，能够使 `nums` 的某个子集的元素和等于 8，因此答案为 `-1`。

**提示：**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 500`
- `1 <= sum <= 5000`

## English Statement

You are given an integer array `nums` and an integer `sum`.

In one **operation**, choose an element with current value `x` and replace it with either `2 * x` or `floor(x / 2)`.

For each element, all **multiplication** operations performed on it must occur **before** any **division** operations performed on it.

Return the **minimum** number of operations needed so that some subset of the resulting array has a sum **exactly** equal to `sum`. If it is impossible, return -1.

The `floor()` function returns the integer part of the division.

**Example 1:**

**Input:** nums = \[5,6,10\], sum = 4

**Output:** 3

**Explanation:**

- Divide `nums[0] = 5` twice: `5 → 2 → 1`, costing 2 operations.
- Divide `nums[1] = 6` once: `6 → 3`, costing 1 operation.
- After these operations, `nums = [1, 3, 10]`. The subset `{1, 3}` sums to 4 using 3 operations in total.

**Example 2:**

**Input:** nums = \[10,2\], sum = 13

**Output:** 3

**Explanation:**

- Divide `nums[0] = 10` once: `10 → 5`, costing 1 operation.
- Multiply `nums[1] = 2` twice: `2 → 4 → 8`, costing 2 operations.
- After these operations, `nums = [5, 8]`. The subset `{5, 8}` sums to 13 using 3 operations in total.

**Example 3:**

**Input:** nums = \[6,3\], sum = 8

**Output:** -1

**Explanation:**​​​​​​​

- No sequence of operations lets a subset of `nums` sum to 8, so the answer is -1.

**Constraints:**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 500`
- `1 <= sum <= 5000`

## Hints

- Consider what values a single element `x` can end with. Because every multiplication must precede every division, any multiplication immediately canceled by a later division does not help. The relevant positive values are obtained by repeatedly doubling `x` or repeatedly applying `floor(x / 2)`.
- For every element, compute the minimum number of operations needed to obtain each useful value at most `sum`. Then use a knapsack-style DP where each element may either be excluded from the subset or contribute one of its reachable values.

## Similar Questions

- [构造子集和的最少操作次数 II](https://leetcode.cn/problems/minimum-operations-to-form-subset-sum-ii/) (Hard)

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
