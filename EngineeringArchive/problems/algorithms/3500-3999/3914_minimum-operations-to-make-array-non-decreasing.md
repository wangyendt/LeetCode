---
id: "3914"
slug: "minimum-operations-to-make-array-non-decreasing"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array"]
ac_rate: 66.65933098591549
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-operations-to-make-array-non-decreasing/"
leetcode_com_url: "https://leetcode.com/problems/minimum-operations-to-make-array-non-decreasing/"
---

# 3914. 使数组非递减需要的最小累计值 / Minimum Operations to Make Array Non Decreasing

## 中文题目

给你一个长度为 `n` 的整数数组 `nums`。

一次操作中，你可以选择任意一个 **子数组** `nums[l..r]`，并将该 **子数组** 中的每个元素都增加 `x`，其中 `x` 可以是任意**正**整数。

返回使数组变为 **非递减** 所需的所有操作中，所选 `x` 的值之和可能达到的 **最小值**。

如果对于所有 `0 <= i < n - 1`，都有 `nums[i] <= nums[i + 1]`，则称数组是 **非递减** 的。

**子数组** 是数组中一个连续**、 非空** 的元素序列。

**示例 1：**

**输入：** nums = \[3,3,2,1\]

**输出：** 2

**解释：**

一种最优操作方案为：

- 选择子数组 `[2..3]`，并增加 `x = 1`，得到 `[3, 3, 3, 2]`
- 选择子数组 `[3..3]`，并增加 `x = 1`，得到 `[3, 3, 3, 3]`

数组变为非递减，所选 `x` 的总和为 `1 + 1 = 2`。

**示例 2：**

**输入：** nums = \[5,1,2,3\]

**输出：** 4

**解释：**

一种最优操作方案为：

- 选择子数组 `[1..3]`，并增加 `x = 4`，得到 `[5, 5, 6, 7]`

数组变为非递减，所选 `x` 的总和为 `4`。

**提示：**

- `1 <= n == nums.length <= 105`
- `1 <= nums[i] <= 109`

## English Statement

You are given an integer array `nums` of length `n`.

In one operation, you may choose any **subarray** `nums[l..r]` and **increase** each element in that **subarray** by `x`, where `x` is any **positive** integer.

Return the **minimum** possible **sum** of the values of `x` across all operations required to make the array **non-decreasing**.

An array is **non-decreasing** if `nums[i] <= nums[i + 1]` for all `0 <= i < n - 1`.

**Example 1:**

**Input:** nums = \[3,3,2,1\]

**Output:** 2

**Explanation:**

One optimal set of operations:

- Choose subarray `[2..3]` and add `x = 1` resulting in `[3, 3, 3, 2]`
- Choose subarray `[3..3]` and add `x = 1` resulting in `[3, 3, 3, 3]`

The array becomes non-decreasing, and the total sum of chosen `x` values is `1 + 1 = 2`.

**Example 2:**

**Input:** nums = \[5,1,2,3\]

**Output:** 4

**Explanation:**

One optimal set of operations:

- Choose subarray `[1..3]` and add `x = 4` resulting in `[5, 5, 6, 7]`

The array becomes non-decreasing, and the total sum of chosen `x` values is `4`.

**Constraints:**

- `1 <= n == nums.length <= 105`
- `1 <= nums[i] <= 109`

## Hints

- Focus only on positions where the array decreases (`nums[i] > nums[i + 1]`).
- Each such drop must be fixed by increasing a subarray starting at `i + 1`.
- Observe that you only need to pay for the difference at each drop.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minOperations(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long minOperations(vector<int>& nums) {
        
    }
};
```
