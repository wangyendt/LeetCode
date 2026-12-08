---
id: "3896"
slug: "minimum-operations-to-transform-array-into-alternating-prime"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","math","two-pointers","binary-search","number-theory","sorting"]
ac_rate: 53.31306990881459
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-operations-to-transform-array-into-alternating-prime/"
leetcode_com_url: "https://leetcode.com/problems/minimum-operations-to-transform-array-into-alternating-prime/"
---

# 3896. 将数组转换为交替质数数组的最少操作次数 / Minimum Operations to Transform Array into Alternating Prime

## 中文题目

给你一个整数数组 `nums`。

如果满足以下条件，则认为数组是 **交替质数** 数组：

- **偶数** 下标（从 0 开始）处的元素是 **质数**。
- **奇数** 下标处的元素是 **非质数**。

在一次操作中，你可以将任何元素 **增加** 1。

返回将 `nums` 转换为 **交替质数** 数组所需的 **最少** 操作次数。

**质数** 是指大于 1 且仅有两个因数（1 和其本身）的自然数。

**示例 1：**

**输入：** nums = \[1,2,3,4\]

**输出：** 3

**解释：**

- 下标 0 处的元素必须是质数。将 `nums[0] = 1` 增加到 2，使用 1 次操作。
- 下标 1 处的元素必须是非质数。将 `nums[1] = 2` 增加到 4，使用 2 次操作。
- 下标 2 处的元素已经是质数。
- 下标 3 处的元素已经是非质数。

总操作次数 = `1 + 2 = 3`。

**示例 2：**

**输入：** nums = \[5,6,7,8\]

**输出：** 0

**解释：**

- 下标 0 和 2 处的元素已经是质数。
- 下标 1 和 3 处的元素已经是非质数。

不需要任何操作。

**示例 3：**

**输入：** nums = \[4,4\]

**输出：** 1

**解释：**

- 下标 0 处的元素必须是质数。将 `nums[0] = 4` 增加到 5，使用 1 次操作。
- 下标 1 处的元素已经是非质数。

总操作次数 = 1。

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 105`

## English Statement

You are given an integer array `nums`.

An array is considered **alternating prime** if:

- Elements at **even** indices (0-based) are **prime** numbers.
- Elements at **odd** indices are **non-prime** numbers.

In one operation, you may **increment** any element by 1.

Return the **minimum** number of operations required to transform `nums` into an **alternating prime** array.

A **prime** number is a natural number greater than 1 with only two factors, 1 and itself.

**Example 1:**

**Input:** nums = \[1,2,3,4\]

**Output:** 3

**Explanation:**

- The element at index 0 must be prime. Increment `nums[0] = 1` to 2, using 1 operation.
- The element at index 1 must be non-prime. Increment `nums[1] = 2` to 4, using 2 operations.
- The element at index 2 is already prime.
- The element at index 3 is already non-prime.

Total operations = `1 + 2 = 3`.

**Example 2:**

**Input:** nums = \[5,6,7,8\]

**Output:** 0

**Explanation:**

- The elements at indices 0 and 2 are already prime.
- The elements at indices 1 and 3 are already non-prime.

No operations are needed.

**Example 3:**

**Input:** nums = \[4,4\]

**Output:** 1

**Explanation:**

- The element at index 0 must be prime. Increment `nums[0] = 4` to 5, using 1 operation.
- The element at index 1 is already non-prime.

Total operations = 1.

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 105`

## Hints

- Each index can be handled independently. Focus on making each element valid with the minimum increments.
- For even indices, find the smallest prime `>= nums[i]`.
- For odd indices, find the smallest non-prime `>= nums[i]`.
- Precompute primes efficiently (e.g., Sieve of Eratosthenes) to quickly check or jump to the next valid number.
- For odd indices, note that any number > 2 becomes non-prime after at most 1 increment (except 2).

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
    int minOperations(vector<int>& nums) {
        
    }
};
```
