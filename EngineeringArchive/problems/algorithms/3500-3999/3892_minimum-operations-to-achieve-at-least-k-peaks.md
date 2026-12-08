---
id: "3892"
slug: "minimum-operations-to-achieve-at-least-k-peaks"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","dynamic-programming"]
ac_rate: 39.949252889766
likes: 6
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-operations-to-achieve-at-least-k-peaks/"
leetcode_com_url: "https://leetcode.com/problems/minimum-operations-to-achieve-at-least-k-peaks/"
---

# 3892. 产生至少 K 个峰值的最少操作次数 / Minimum Operations to Achieve At Least K Peaks

## 中文题目

给你一个长度为 `n` 的循环整数数组 `nums`。

如果下标 `i` 对应的值 **严格大于** 其相邻元素，则该下标是一个 **峰值** ：

- 如果 `i > 0`，下标 `i` 的 **前一个** 相邻元素是 `nums[i - 1]`，否则是 `nums[n - 1]`。
- 如果 `i < n - 1`，下标 `i` 的 **后一个** 相邻元素是 `nums[i + 1]`，否则是 `nums[0]`。

你可以执行以下操作 **任意** 次数：

- 选择任意下标 `i` 并将 `nums[i]` **增加** 1。

返回使数组包含 **至少** `k` 个峰值所需的 **最小** 操作数。如果不可能，返回 -1。

**示例 1：**

**输入：** nums = \[2,1,2\], k = 1

**输出：** 1

**解释：**

- 为了实现至少 `k = 1` 个峰值，我们可以将 `nums[2] = 2` 增加到 3。
- 执行此操作后，`nums[2] = 3` 严格大于其相邻元素 `nums[0] = 2` 和 `nums[1] = 1`。
- 因此，所需的最小操作数是 1。

**示例 2：**

**输入：** nums = \[4,5,3,6\], k = 2

**输出：** 0

**解释：**

- 数组在零次操作下已经包含至少 `k = 2` 个峰值。
- 下标 1：`nums[1] = 5` 严格大于其相邻元素 `nums[0] = 4` 和 `nums[2] = 3`。
- 下标 3：`nums[3] = 6` 严格大于其相邻元素 `nums[2] = 3` 和 `nums[0] = 4`。
- 因此，所需的最小操作数是 0。

**示例 3：**

**输入：** nums = \[3,7,3\], k = 2

**输出：** -1

**解释：**

在这个数组中不可能有至少 `k = 2` 个峰值。因此，答案是 -1。

**提示：**

- `2 <= n == nums.length <= 5000`
- `-105 <= nums[i] <= 105`
- `0 <= k <= n`

## English Statement

You are given a ​​​​​​​circular integer array​​​​​​​ `nums` of length `n`.

An index `i` is a **peak** if its value is **strictly greater** than its neighbors:

- The **previous** neighbor of `i` is `nums[i - 1]` if `i > 0`, otherwise `nums[n - 1]`.
- The **next** neighbor of `i` is `nums[i + 1]` if `i < n - 1`, otherwise `nums[0]`.

You are allowed to perform the following operation **any** number of times:

- Choose any index `i` and **increase** `nums[i]` by 1.

Return an integer denoting the **minimum** number of operations required to make the array contain **at least** `k` peaks. If it is impossible, return -1.

**Example 1:**

**Input:** nums = \[2,1,2\], k = 1

**Output:** 1

**Explanation:**

- To achieve at least `k = 1` peak, we can increase `nums[2] = 2` to 3.
- After this operation, `nums[2] = 3` is strictly greater than its neighbors `nums[0] = 2` and `nums[1] = 1`.
- Therefore, the minimum number of operations required is 1.

**Example 2:**

**Input:** nums = \[4,5,3,6\], k = 2

**Output:** 0

**Explanation:**

- The array already contains at least `k = 2` peaks with zero operations.
- Index 1: `nums[1] = 5` is strictly greater than its neighbors `nums[0] = 4` and `nums[2] = 3`.
- Index 3: `nums[3] = 6` is strictly greater than its neighbors `nums[2] = 3` and `nums[0] = 4`.
- Therefore, the minimum number of operations required is 0.

**Example 3:**

**Input:** nums = \[3,7,3\], k = 2

**Output:** -1

**Explanation:**

It is impossible to have at least `k = 2` peaks in this array. Therefore, the answer is -1.

**Constraints:**

- `2 <= n == nums.length <= 5000`
- `-105 <= nums[i] <= 105`
- `0 <= k <= n`​​​​​​​

## Hints

- Use dynamic programming.
- There are a few cases to handle: when the first element is a peak, when the last element is a peak, and when neither the first nor the last element is a peak.
- After fixing the case, solve with dynamic programming states `dp[i][j]`, where `dp[i][j]` is the minimum number of operations needed to make `j` peaks from the first `i` values in `nums`.

## Similar Questions

- [Minimum Operations to Achieve at Least K Peaks II](https://leetcode.cn/problems/minimum-operations-to-achieve-at-least-k-peaks-ii/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def minOperations(self, nums: list[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minOperations(vector<int>& nums, int k) {
        
    }
};
```
