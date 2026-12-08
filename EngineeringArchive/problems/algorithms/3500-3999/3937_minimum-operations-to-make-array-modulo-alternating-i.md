---
id: "3937"
slug: "minimum-operations-to-make-array-modulo-alternating-i"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","enumeration"]
ac_rate: 45.23955773955774
likes: 5
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-operations-to-make-array-modulo-alternating-i/"
leetcode_com_url: "https://leetcode.com/problems/minimum-operations-to-make-array-modulo-alternating-i/"
---

# 3937. 使数组变为模交替数组的最少操作次数 I / Minimum Operations to Make Array Modulo Alternating I

## 中文题目

给你一个整数数组 `nums` 和一个整数 `k` 。

在一步操作中，你可以将 `nums` 中的任意元素 **增加** 或 **减少** 1 。

如果存在两个 **不同** 的整数 `x` 和 `y` （`0 <= x, y < k`）满足以下条件，则称数组为 **模交替** 数组：

- 对于每个 **偶数** 下标 `i` ，`nums[i] % k == x`
- 对于每个 **奇数** 下标 `i` ，`nums[i] % k == y`

返回使 `nums` 成为 **模交替** 数组所需的 **最少** 操作次数。

**示例 1：**

**输入：** nums = \[1,4,2,8\], k = 3

**输出：** 2

**解释：**

- 让我们为偶数下标选择 `x = 1` ，为奇数下标选择 `y = 2` 。
- 执行以下操作：

  - 将 `nums[1] = 4` 增加 1 ，得到 `nums = [1, 5, 2, 8]` 。
  - 将 `nums[2] = 2` 减少 1 ，得到 `nums = [1, 5, 1, 8]` 。
- 现在，对于偶数下标，`nums[i] % k = 1` ，对于奇数下标，`nums[i] % k = 2` 。
- 因此，所需的总操作次数为 2 。

**示例 2：**

**输入：** nums = \[1,1,1\], k = 3

**输出：** 1

**解释：**

- 将 `nums[1]` 增加 1 得到 `nums = [1, 2, 1]` ，满足 `x = 1` 且 `y = 2` 的条件。
- 因此，所需的总操作次数为 1 。

**提示：**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 109`
- `2 <= k <= 100`

## English Statement

You are given an integer array `nums` and an integer `k`.

In one operation, you can **increase** or **decrease** any element of `nums` by 1.

An array is called **modulo alternating** if there exist two **distinct** integers `x` and `y` (`0 <= x, y < k`) such that:

- For every **even** index `i`, `nums[i] % k == x`
- For every **odd** index `i`, `nums[i] % k == y`

Return the **minimum** number of operations required to make `nums` **modulo alternating**.

**Example 1:**

**Input:** nums = \[1,4,2,8\], k = 3

**Output:** 2

**Explanation:**

- Let's choose `x = 1` for even indices and `y = 2` for odd indices.
- Perform the following operations:

  - Increment `nums[1] = 4` by 1, giving `nums = [1, 5, 2, 8]`.
  - Decrement `nums[2] = 2` by 1, giving `nums = [1, 5, 1, 8]`.
- Now, for even indices, `nums[i] % k = 1`, and for odd indices, `nums[i] % k = 2`.
- Thus, the total number of operations required is 2.

**Example 2:**

**Input:** nums = \[1,1,1\], k = 3

**Output:** 1

**Explanation:**

- Incrementing `nums[1]` by 1 gives `nums = [1, 2, 1]`, which satisfies the condition with `x = 1` and `y = 2`.
- Thus, the total number of operations required is 1.

**Constraints:**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 109`
- `2 <= k <= 100`

## Hints

- Bruteforce for all combinations of `x` and `y`, making sure they are distinct.
- For each element, we either increase it until the condition is satisfied, or decrease. Check both options and pick the one that uses a smaller number of operations.

## Similar Questions

- [使数组变为模交替数组的最少操作次数 II](https://leetcode.cn/problems/minimum-operations-to-make-array-modulo-alternating-ii/) (Hard)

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
