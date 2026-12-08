---
id: "3806"
slug: "maximum-bitwise-and-after-increment-operations"
difficulty: "Hard"
category: "Algorithms"
tags: ["greedy","bit-manipulation","array","sorting"]
ac_rate: 46.706586826347305
likes: 7
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-bitwise-and-after-increment-operations/"
leetcode_com_url: "https://leetcode.com/problems/maximum-bitwise-and-after-increment-operations/"
---

# 3806. 增加操作后最大按位与的结果 / Maximum Bitwise AND After Increment Operations

## 中文题目

给你一个整数数组 `nums` 和两个整数 `k` 与 `m`。

你 **最多** 可以执行 `k` 次操作。在每次操作中，你可以选择任意下标 `i` 并将 `nums[i]` **增加** 1。

返回在执行最多 `k` 次操作后，任意大小为 `m` 的 **子集** 的 **按位与** 结果的 **最大** 可能值。

数组的 **子集** 是指从数组中选择的一组元素。

**示例 1：**

**输入：** nums = \[3,1,2\], k = 8, m = 2

**输出：** 6

**解释：**

- 我们需要一个大小为 `m = 2` 的子集。选择下标 `[0, 2]`。
- 使用 3 次操作将 `nums[0] = 3` 增加到 6，并使用 4 次操作将 `nums[2] = 2` 增加到 6。
- 总共使用的操作次数为 7，不大于 `k = 8`。
- 这两个选定的值变为 `[6, 6]`，它们的按位与结果是 `6`，这是可能的最大值。

**示例 2：**

**输入：** nums = \[1,2,8,4\], k = 7, m = 3

**输出：** 4

**解释：**

- 我们需要一个大小为 `m = 3` 的子集。选择下标 `[0, 1, 3]`。
- 使用 3 次操作将 `nums[0] = 1` 增加到 4，使用 2 次操作将 `nums[1] = 2` 增加到 4，并保持 `nums[3] = 4` 不变。
- 总共使用的操作次数为 5，不大于 `k = 7`。
- 这三个选定的值变为 `[4, 4, 4]`，它们的按位与结果是 4，这是可能的最大值。

**示例 3：**

**输入：** nums = \[1,1\], k = 3, m = 2

**输出：** 2

**解释：**

- 我们需要一个大小为 `m = 2` 的子集。选择下标 `[0, 1]`。
- 将两个值分别从 1 增加到 2，各使用 1 次操作。
- 总共使用的操作次数为 2，不大于 `k = 3`。
- 这两个选定的值变为 `[2, 2]`，它们的按位与结果是 2，这是可能的最大值。

**提示：**

- `1 <= n == nums.length <= 5 * 104`
- `1 <= nums[i] <= 109`
- `1 <= k <= 109`
- `1 <= m <= n`

## English Statement

You are given an integer array `nums` and two integers `k` and `m`.

You may perform **at most** `k` operations. In one operation, you may choose any index `i` and **increase** `nums[i]` by 1.

Return an integer denoting the **maximum** possible **bitwise AND** of any **subset** of size `m` after performing up to `k` operations optimally.

**Example 1:**

**Input:** nums = \[3,1,2\], k = 8, m = 2

**Output:** 6

**Explanation:**

- We need a subset of size `m = 2`. Choose indices `[0, 2]`.
- Increase `nums[0] = 3` to 6 using 3 operations, and increase `nums[2] = 2` to 6 using 4 operations.
- The total number of operations used is 7, which is not greater than `k = 8`.
- The two chosen values become `[6, 6]`, and their bitwise AND is `6`, which is the maximum possible.

**Example 2:**

**Input:** nums = \[1,2,8,4\], k = 7, m = 3

**Output:** 4

**Explanation:**

- We need a subset of size `m = 3`. Choose indices `[0, 1, 3]`.
- Increase `nums[0] = 1` to 4 using 3 operations, increase `nums[1] = 2` to 4 using 2 operations, and keep `nums[3] = 4`.
- The total number of operations used is 5, which is not greater than `k = 7`.
- The three chosen values become `[4, 4, 4]`, and their bitwise AND is 4, which is the maximum possible.​​​​​​​

**Example 3:**

**Input:** nums = \[1,1\], k = 3, m = 2

**Output:** 2

**Explanation:**

- We need a subset of size `m = 2`. Choose indices `[0, 1]`.
- Increase both values from 1 to 2 using 1 operation each.
- The total number of operations used is 2, which is not greater than `k = 3`.
- The two chosen values become `[2, 2]`, and their bitwise AND is 2, which is the maximum possible.

**Constraints:**

- `1 <= n == nums.length <= 5 * 104`
- `1 <= nums[i] <= 109`
- `1 <= k <= 109`
- `1 <= m <= n`

## Hints

- Use a greedy bitwise approach.
- Iterate bits from highest to lowest and try setting the current bit in a candidate `res`.
- To test a candidate, for each `num` compute the minimal increments needed so that `(num | candidate) == candidate`; take the smallest `m` costs and check if their sum <= `k`.
- If feasible, keep the bit in `res` and continue with accumulated bits.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maximumAND(self, nums: List[int], k: int, m: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maximumAND(vector<int>& nums, int k, int m) {
        
    }
};
```
