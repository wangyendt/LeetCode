---
id: "3824"
slug: "minimum-k-to-reduce-array-within-limit"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","binary-search"]
ac_rate: 40.426233109963746
likes: 7
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-k-to-reduce-array-within-limit/"
leetcode_com_url: "https://leetcode.com/problems/minimum-k-to-reduce-array-within-limit/"
---

# 3824. 减小数组使其满足条件的最小 K 值 / Minimum K to Reduce Array Within Limit

## 中文题目

给你一个 **正** 整数数组 `nums`。

对于一个正整数 `k`，定义 `nonPositive(nums, k)` 为使 `nums` 的每个元素都变为 **非正数** 所需的 **最小** **操作** 次数。在一次操作中，你可以选择一个下标 `i` 并将 `nums[i]` 减少 `k`。

返回一个整数，表示满足 `nonPositive(nums, k) <= k2` 的 `k` 的 **最小** 值。

**示例 1：**

**输入：** nums = \[3,7,5\]

**输出：** 3

**解释：**

当 `k = 3` 时，`nonPositive(nums, k) = 6 <= k2`。

- 减少 `nums[0] = 3` 一次。`nums[0]` 变为 `3 - 3 = 0`。
- 减少 `nums[1] = 7` 三次。`nums[1]` 变为 `7 - 3 - 3 - 3 = -2`。
- 减少 `nums[2] = 5` 两次。`nums[2]` 变为 `5 - 3 - 3 = -1`。

**示例 2：**

**输入：** nums = \[1\]

**输出：** 1

**解释：**

当 `k = 1` 时，`nonPositive(nums, k) = 1 <= k2`。

- 减少 `nums[0] = 1` 一次。`nums[0]` 变为 `1 - 1 = 0`。

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 105`

## English Statement

You are given a **positive** integer array `nums`.

For a positive integer `k`, define `nonPositive(nums, k)` as the **minimum** number of **operations** needed to make every element of `nums` **non-positive**. In one operation, you can choose an index `i` and reduce `nums[i]` by `k`.

Return an integer denoting the **minimum** value of `k` such that `nonPositive(nums, k) <= k2`.

**Example 1:**

**Input:** nums = \[3,7,5\]

**Output:** 3

**Explanation:**

When `k = 3`, `nonPositive(nums, k) = 6 <= k2`.

- Reduce `nums[0] = 3` one time. `nums[0]` becomes `3 - 3 = 0`.
- Reduce `nums[1] = 7` three times. `nums[1]` becomes `7 - 3 - 3 - 3 = -2`.
- Reduce `nums[2] = 5` two times. `nums[2]` becomes `5 - 3 - 3 = -1`.

**Example 2:**

**Input:** nums = \[1\]

**Output:** 1

**Explanation:**

When `k = 1`, `nonPositive(nums, k) = 1 <= k2`.

- Reduce `nums[0] = 1` one time. `nums[0]` becomes `1 - 1 = 0`.

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 105`

## Hints

- Use binary search

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minimumK(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumK(vector<int>& nums) {
        
    }
};
```
