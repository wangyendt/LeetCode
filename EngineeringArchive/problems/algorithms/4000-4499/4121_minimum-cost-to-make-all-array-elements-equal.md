---
id: "4121"
slug: "minimum-cost-to-make-all-array-elements-equal"
difficulty: "Medium"
category: "Algorithms"
tags: []
ac_rate: 46.24254473161034
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-cost-to-make-all-array-elements-equal/"
leetcode_com_url: "https://leetcode.com/problems/minimum-cost-to-make-all-array-elements-equal/"
---

# 4121. 使数组中所有元素相等的最小成本 / Minimum Cost to Make All Array Elements Equal

## 中文题目

给你一个长度为 `n` 的整数数组 `nums`。

你可以从以下操作中 **任意** 选择，执行 **任意** 次，顺序 **任意**。

- **前缀操作**：选择一个满足 `0 < i < n - 1` 的下标 `i`，将下标从 0 到 `i - 1` 的 **所有** 元素设为 `nums[i]`。该操作的成本为 `i * nums[i]`。
- **后缀操作**：选择一个满足 `0 < i < n - 1` 的下标 `i`，将下标从 `i + 1` 到 `n - 1` 的 **所有** 元素设为 `nums[i]`。该操作的成本为 `(n - i - 1) * nums[i]`。

操作的成本根据 `nums[i]` 的 **当前** 值计算。所选前缀或后缀中的每个元素都计入成本，即使该元素已经等于 `nums[i]`。

返回使 `nums` 中 **所有** 元素都相等所需的 **最小总成本**。

**示例 1：**

**输入：** nums = \[1,2,3\]

**输出：** 4

**解释：**

以下是一种达到最小成本的操作序列：

| nums | 操作 | i | 修改后的 nums | 成本 |
| --- | --- | --- | --- | --- |
| \[1, 2, 3\] | 后缀 | 1 | \[1, 2, 2\] | (3 - 1 - 1) \* 2 = 2 |
| \[1, 2, 2\] | 前缀 | 1 | \[2, 2, 2\] | 1 \* 2 = 2 |

因此，总成本为 `2 + 2 = 4`。

**示例 2：**

**输入：** nums = \[3,3,3,6,3,3\]

**输出：** 9

**解释：**

以下是一种达到最小成本的操作序列：

| nums | 操作 | i | 修改后的 nums | 成本 |
| --- | --- | --- | --- | --- |
| \[3, 3, 3, 6, 3, 3\] | 后缀 | 2 | \[3, 3, 3, 3, 3, 3\] | (6 - 2 - 1) \* 3 = 9 |

因此，总成本为 9。

**示例 3：**

**输入：** nums = \[3,4,4,5,4,4,3\]

**输出：** 20

**解释：**

以下是一种达到最小成本的操作序列：

| nums | 操作 | i | 修改后的 nums | 成本 |
| --- | --- | --- | --- | --- |
| \[3, 4, 4, 5, 4, 4, 3\] | 前缀 | 4 | \[4, 4, 4, 4, 4, 4, 3\] | 4 \* 4 = 16 |
| \[4, 4, 4, 4, 4, 4, 3\] | 后缀 | 5 | \[4, 4, 4, 4, 4, 4, 4\] | (7 - 5 - 1) \* 4 = 4 |

因此，总成本为 `16 + 4 = 20`。

**提示：**

- `3 <= n == nums.length <= 105`
- `1 <= nums[i] <= 109`

## English Statement

You are given an integer array `nums` of length `n`.

You may perform **any** of the following operations **any** number of times, in **any** order.

- **Prefix operation**: Choose an index `i` such that `0 < i < n - 1`, and set **all** elements from index 0 to `i - 1` to `nums[i]`. The cost of this operation is `i * nums[i]`.
- **Suffix operation**: Choose an index `i` such that `0 < i < n - 1`, and set **all** elements from index `i + 1` to `n - 1` to `nums[i]`. The cost of this operation is `(n - i - 1) * nums[i]`.

The cost is based on the **current** value of `nums[i]` and includes every element in the chosen prefix or suffix, even if it already equals `nums[i]`.

Return the **minimum total cost** required to make **all** elements of `nums` equal.

**Example 1:**

**Input:** nums = \[1,2,3\]

**Output:** 4

**Explanation:**

One sequence of operations that achieves the minimum cost is as follows:

| nums | Operation | i | Modified nums | Cost |
| --- | --- | --- | --- | --- |
| \[1, 2, 3\] | Suffix | 1 | \[1, 2, 2\] | (3 - 1 - 1) \* 2 = 2 |
| \[1, 2, 2\] | Prefix | 1 | \[2, 2, 2\] | 1 \* 2 = 2 |

Hence, the total cost is `2 + 2 = 4`.

**Example 2:**

**Input:** nums = \[3,3,3,6,3,3\]

**Output:** 9

**Explanation:**

One sequence of operations that achieves the minimum cost is as follows:

| nums | Operation | i | Modified nums | Cost |
| --- | --- | --- | --- | --- |
| \[3, 3, 3, 6, 3, 3\] | Suffix | 2 | \[3, 3, 3, 3, 3, 3\] | (6 - 2 - 1) \* 3 = 9 |

Hence, the total cost is 9.

**Example 3:**

**Input:** nums = \[3,4,4,5,4,4,3\]

**Output:** 20

**Explanation:**

One sequence of operations that achieves the minimum cost is as follows:

| nums | Operation | i | Modified nums | Cost |
| --- | --- | --- | --- | --- |
| \[3, 4, 4, 5, 4, 4, 3\] | Prefix | 4 | \[4, 4, 4, 4, 4, 4, 3\] | 4 \* 4 = 16 |
| \[4, 4, 4, 4, 4, 4, 3\] | Suffix | 5 | \[4, 4, 4, 4, 4, 4, 4\] | (7 - 5 - 1) \* 4 = 4 |

Hence, the total cost is `16 + 4 = 20`.

**Constraints:**

- `3 <= n == nums.length <= 105`
- `1 <= nums[i] <= 109`

## Hints

- Consider a maximal contiguous block of equal values `v`. Can you preserve that block and change everything outside it to `v`?
- A block can supply the final value only if it contains an interior index, since neither endpoint is a valid operation pivot.
- For an eligible block of length `len`, at most two operations suffice, with total cost `(n - len) * v`. If the block touches an endpoint, only the operation on the other side is needed.
- For a fixed final value, the positions never overwritten by operations assigning that value form a contiguous block of its original occurrences. Thus, keeping a longest eligible block is optimal.
- Scan all maximal equal-value blocks and minimize their candidate costs.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minCost(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long minCost(vector<int>& nums) {
        
    }
};
```
