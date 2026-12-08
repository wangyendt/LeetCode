---
id: "3509"
slug: "maximum-product-of-subsequences-with-an-alternating-sum-equal-to-k"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","hash-table","dynamic-programming"]
ac_rate: 25.95110895256597
likes: 8
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-product-of-subsequences-with-an-alternating-sum-equal-to-k/"
leetcode_com_url: "https://leetcode.com/problems/maximum-product-of-subsequences-with-an-alternating-sum-equal-to-k/"
---

# 3509. 最大化交错和为 K 的子序列乘积 / Maximum Product of Subsequences With an Alternating Sum Equal to K

## 中文题目

给你一个整数数组 `nums` 和两个整数 `k` 与 `limit`，你的任务是找到一个非空的 **子序列**，满足以下条件：

- 它的 **交错和** 等于 `k`。
- 在乘积 **不超过** `limit` 的前提下，**最大化** 其所有数字的乘积。

返回满足条件的子序列的 **乘积** 。如果不存在这样的子序列，则返回 -1。

**子序列** 是指可以通过删除原数组中的某些（或不删除）元素并保持剩余元素顺序得到的新数组。

**交错和** 是指一个 **从下标 0 开始** 的数组中，**偶数下标** 的元素之和减去 **奇数下标** 的元素之和。

**示例 1：**

**输入：** nums = \[1,2,3\], k = 2, limit = 10

**输出：** 6

**解释：**

交错和为 2 的子序列有：

- `[1, 2, 3]`

  - 交错和：`1 - 2 + 3 = 2`
  - 乘积：`1 * 2 * 3 = 6`
- `[2]`

  - 交错和：2
  - 乘积：2

在 limit 内的最大乘积是 6。

**示例 2：**

**输入：** nums = \[0,2,3\], k = -5, limit = 12

**输出：** -1

**解释：**

不存在交错和恰好为 -5 的子序列。

**示例 3：**

**输入：** nums = \[2,2,3,3\], k = 0, limit = 9

**输出：** 9

**解释：**

交错和为 0 的子序列包括：

- `[2, 2]`

  - 交错和：`2 - 2 = 0`
  - 乘积：`2 * 2 = 4`
- `[3, 3]`

  - 交错和：`3 - 3 = 0`
  - 乘积：`3 * 3 = 9`
- `[2, 2, 3, 3]`

  - 交错和：`2 - 2 + 3 - 3 = 0`
  - 乘积：`2 * 2 * 3 * 3 = 36`

子序列 `[2, 2, 3, 3]` 虽然交错和为 `k` 且乘积最大，但 `36 > 9`，超出 limit 。下一个最大且在 limit 范围内的乘积是 9。

**提示：**

- `1 <= nums.length <= 150`
- `0 <= nums[i] <= 12`
- `-105 <= k <= 105`
- `1 <= limit <= 5000`

## English Statement

You are given an integer array `nums` and two integers, `k` and `limit`. Your task is to find a non-empty **subsequence** of `nums` that:

- Has an **alternating sum** equal to `k`.
- **Maximizes** the product of all its numbers *without the product exceeding* `limit`.

Return the *product* of the numbers in such a subsequence. If no subsequence satisfies the requirements, return -1.

The **alternating sum** of a **0-indexed** array is defined as the **sum** of the elements at **even** indices **minus** the **sum** of the elements at **odd** indices.

**Example 1:**

**Input:** nums = \[1,2,3\], k = 2, limit = 10

**Output:** 6

**Explanation:**

The subsequences with an alternating sum of 2 are:

- `[1, 2, 3]`

  - Alternating Sum: `1 - 2 + 3 = 2`
  - Product: `1 * 2 * 3 = 6`
- `[2]`

  - Alternating Sum: 2
  - Product: 2

The maximum product within the limit is 6.

**Example 2:**

**Input:** nums = \[0,2,3\], k = -5, limit = 12

**Output:** -1

**Explanation:**

A subsequence with an alternating sum of exactly -5 does not exist.

**Example 3:**

**Input:** nums = \[2,2,3,3\], k = 0, limit = 9

**Output:** 9

**Explanation:**

The subsequences with an alternating sum of 0 are:

- `[2, 2]`

  - Alternating Sum: `2 - 2 = 0`
  - Product: `2 * 2 = 4`
- `[3, 3]`

  - Alternating Sum: `3 - 3 = 0`
  - Product: `3 * 3 = 9`
- `[2, 2, 3, 3]`

  - Alternating Sum: `2 - 2 + 3 - 3 = 0`
  - Product: `2 * 2 * 3 * 3 = 36`

The subsequence `[2, 2, 3, 3]` has the greatest product with an alternating sum equal to `k`, but `36 > 9`. The next greatest product is 9, which is within the limit.

**Constraints:**

- `1 <= nums.length <= 150`
- `0 <= nums[i] <= 12`
- `-105 <= k <= 105`
- `1 <= limit <= 5000`

## Hints

- Use dynamic programming.
- Save all possible products with a particular sum.
- Handle the case where a subsequence has a product of `0` and an alternating sum of `k`.

## Similar Questions

- [最大交替子序列和](https://leetcode.cn/problems/maximum-alternating-subsequence-sum/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maxProduct(self, nums: List[int], k: int, limit: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxProduct(vector<int>& nums, int k, int limit) {
        
    }
};
```
