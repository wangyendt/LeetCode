---
id: "3366"
slug: "minimum-array-sum"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming"]
ac_rate: 35.04387131082159
likes: 19
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-array-sum/"
leetcode_com_url: "https://leetcode.com/problems/minimum-array-sum/"
---

# 3366. 最小数组和 / Minimum Array Sum

## 中文题目

给你一个整数数组 `nums` 和三个整数 `k`、`op1` 和 `op2`。

你可以对 `nums` 执行以下操作：

- **操作 1**：选择一个下标 `i`，将 `nums[i]` 除以 2，并 **向上取整** 到最接近的整数。你最多可以执行此操作 `op1` 次，并且每个下标最多只能执行**一次**。
- **操作 2**：选择一个下标 `i`，仅当 `nums[i]` 大于或等于 `k` 时，从 `nums[i]` 中减去 `k`。你最多可以执行此操作 `op2` 次，并且每个下标最多只能执行**一次**。

**注意：** 两种操作可以应用于同一下标，但每种操作最多只能应用一次。

返回在执行任意次数的操作后，`nums` 中所有元素的 **最小** 可能 **和** 。

**示例 1：**

**输入：** nums = \[2,8,3,19,3\], k = 3, op1 = 1, op2 = 1

**输出：** 23

**解释：**

- 对 `nums[1] = 8` 应用操作 2，使 `nums[1] = 5`。
- 对 `nums[3] = 19` 应用操作 1，使 `nums[3] = 10`。
- 结果数组变为 `[2, 5, 3, 10, 3]`，在应用操作后具有最小可能和 23。

**示例 2：**

**输入：** nums = \[2,4,3\], k = 3, op1 = 2, op2 = 1

**输出：** 3

**解释：**

- 对 `nums[0] = 2` 应用操作 1，使 `nums[0] = 1`。
- 对 `nums[1] = 4` 应用操作 1，使 `nums[1] = 2`。
- 对 `nums[2] = 3` 应用操作 2，使 `nums[2] = 0`。
- 结果数组变为 `[1, 2, 0]`，在应用操作后具有最小可能和 3。

**提示：**

- `1 <= nums.length <= 100`
- `0 <= nums[i] <= 105`
- `0 <= k <= 105`
- `0 <= op1, op2 <= nums.length`

## English Statement

You are given an integer array `nums` and three integers `k`, `op1`, and `op2`.

You can perform the following operations on `nums`:

- **Operation 1**: Choose an index `i` and divide `nums[i]` by 2, **rounding up** to the nearest whole number. You can perform this operation at most `op1` times, and not more than **once** per index.
- **Operation 2**: Choose an index `i` and subtract `k` from `nums[i]`, but only if `nums[i]` is greater than or equal to `k`. You can perform this operation at most `op2` times, and not more than **once** per index.

**Note:** Both operations can be applied to the same index, but at most once each.

Return the **minimum** possible **sum** of all elements in `nums` after performing any number of operations.

**Example 1:**

**Input:** nums = \[2,8,3,19,3\], k = 3, op1 = 1, op2 = 1

**Output:** 23

**Explanation:**

- Apply Operation 2 to `nums[1] = 8`, making `nums[1] = 5`.
- Apply Operation 1 to `nums[3] = 19`, making `nums[3] = 10`.
- The resulting array becomes `[2, 5, 3, 10, 3]`, which has the minimum possible sum of 23 after applying the operations.

**Example 2:**

**Input:** nums = \[2,4,3\], k = 3, op1 = 2, op2 = 1

**Output:** 3

**Explanation:**

- Apply Operation 1 to `nums[0] = 2`, making `nums[0] = 1`.
- Apply Operation 1 to `nums[1] = 4`, making `nums[1] = 2`.
- Apply Operation 2 to `nums[2] = 3`, making `nums[2] = 0`.
- The resulting array becomes `[1, 2, 0]`, which has the minimum possible sum of 3 after applying the operations.

**Constraints:**

- `1 <= nums.length <= 100`
- `0 <= nums[i] <= 105`
- `0 <= k <= 105`
- `0 <= op1, op2 <= nums.length`

## Hints

- Think of dynamic programming with states to track progress and remaining operations.
- Use `dp[index][op1][op2]` where each state tracks progress at `index` with `op1` and `op2` operations left.
- At each state, try applying only operation 1, only operation 2, both in sequence, or skip both to find optimal results.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minArraySum(self, nums: List[int], k: int, op1: int, op2: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minArraySum(vector<int>& nums, int k, int op1, int op2) {
        
    }
};
```
