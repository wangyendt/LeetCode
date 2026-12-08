---
id: "3788"
slug: "maximum-score-of-a-split"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","prefix-sum"]
ac_rate: 56.91949434464404
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-score-of-a-split/"
leetcode_com_url: "https://leetcode.com/problems/maximum-score-of-a-split/"
---

# 3788. 分割的最大得分 / Maximum Score of a Split

## 中文题目

给你一个长度为 `n` 的整数数组 `nums`。

请你选出一个下标 `i` 以分割数组，该下标满足 `0 <= i < n - 1`。

对于选择的分割下标 `i`：

- 令 `prefixSum(i)` 表示数组前缀的和，即 `nums[0] + nums[1] + ... + nums[i]`。
- 令 `suffixMin(i)` 表示数组后缀的最小值，即 `nums[i + 1], nums[i + 2], ..., nums[n - 1]` 中的最小值。

在下标 `i` 的 **分割得分** 定义为：

`score(i) = prefixSum(i) - suffixMin(i)`

返回所有有效分割下标中 **最大** 的分割得分。

**示例 1：**

**输入：** nums = \[10,-1,3,-4,-5\]

**输出：** 17

**解释：**

最优的分割下标是 `i = 2`，`score(2) = prefixSum(2) - suffixMin(2) = (10 + (-1) + 3) - (-5) = 17`。

**示例 2：**

**输入：** nums = \[-7,-5,3\]

**输出：** -2

**解释：**

最优的分割下标是 `i = 0`，`score(0) = prefixSum(0) - suffixMin(0) = (-7) - (-5) = -2`。

**示例 3：**

**输入：** nums = \[1,1\]

**输出：** 0

**解释：**

唯一有效分割下标是 `i = 0`，`score(0) = prefixSum(0) - suffixMin(0) = 1 - 1 = 0`。

**提示：**

- `2 <= nums.length <= 105`
- `-109​​​​​​​ <= nums[i] <= 109`

## English Statement

You are given an integer array `nums` of length `n`.

Choose an index `i` such that `0 <= i < n - 1`.

For a chosen split index `i`:

- Let `prefixSum(i)` be the sum of `nums[0] + nums[1] + ... + nums[i]`.
- Let `suffixMin(i)` be the minimum value among `nums[i + 1], nums[i + 2], ..., nums[n - 1]`.

The **score** of a split at index `i` is defined as:

`score(i) = prefixSum(i) - suffixMin(i)`

Return an integer denoting the **maximum** score over all valid split indices.

**Example 1:**

**Input:** nums = \[10,-1,3,-4,-5\]

**Output:** 17

**Explanation:**

The optimal split is at `i = 2`, `score(2) = prefixSum(2) - suffixMin(2) = (10 + (-1) + 3) - (-5) = 17`.

**Example 2:**

**Input:** nums = \[-7,-5,3\]

**Output:** -2

**Explanation:**

The optimal split is at `i = 0`, `score(0) = prefixSum(0) - suffixMin(0) = (-7) - (-5) = -2`.

**Example 3:**

**Input:** nums = \[1,1\]

**Output:** 0

**Explanation:**

The only valid split is at `i = 0`, `score(0) = prefixSum(0) - suffixMin(0) = 1 - 1 = 0`.

**Constraints:**

- `2 <= nums.length <= 105`
- `-109​​​​​​​ <= nums[i] <= 109`

## Hints

- Use prefix sum and suffix minimum arrays.
- Precompute the prefix sums of `nums` and the suffix minimums for all valid split positions.
- For each split index `i`, compute `score(i) = prefixSum(i) - suffixMin(i)` and keep track of the maximum value.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maximumScore(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maximumScore(vector<int>& nums) {
        
    }
};
```
