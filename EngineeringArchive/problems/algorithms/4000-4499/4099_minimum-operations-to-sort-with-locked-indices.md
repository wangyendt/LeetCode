---
id: "4099"
slug: "minimum-operations-to-sort-with-locked-indices"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","binary-indexed-tree","segment-tree","array","divide-and-conquer","sorting","merge-sort"]
ac_rate: 49.786552828175026
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-operations-to-sort-with-locked-indices/"
leetcode_com_url: "https://leetcode.com/problems/minimum-operations-to-sort-with-locked-indices/"
---

# 4099. 将锁定数组排序的最少操作次数 / Minimum Operations to Sort With Locked Indices

## 中文题目

给你一个长度为 `n` 的整数数组 `nums`，其中 `nums` 是范围 `[1, n]` 内整数的一个 **排列**。

同时给你一个长度为 `n` 的 **二进制** 数组 `locked` 和一个整数 `k`。

- `locked[i] = 1` 表示下标 `i` 已锁定。
- `locked[i] = 0` 表示下标 `i` 已解锁。

你可以按 **任意顺序** 执行以下操作：

- **交换：**选择一个下标 `i`，需满足下标 `i` 和 `i + 1` 当前都处于解锁状态，然后交换 `nums[i]` 和 `nums[i + 1]`。
- **解锁：**选择一个下标 `i`，满足 `locked[i] = 1`，并通过将 `locked[i] = 0` 来 **永久** 解锁它。

你可以执行任意次数的交换操作，但 **最多** 只能执行 `k` 次解锁操作。

返回将 `nums` 排序为 **严格递增** 顺序所需的 **最小总操作次数** 。如果不可能，则返回 -1。

**示例 1：**

**输入：** nums = \[2,1,3,4\], locked = \[0,1,0,1\], k = 1

**输出：** 2

**解释：**

- 解锁下标 1。数组 `locked` 变为 `[0,0,0,1]`。
- 交换 `nums[0]` 和 `nums[1]`。数组 `nums` 变为 `[1,2,3,4]`。

总操作次数为 `1 + 1 = 2`。

**示例 2：**

**输入：** nums = \[3,1,2\], locked = \[1,0,1\], k = 2

**输出：** 4

**解释：**

- 解锁下标 0 和 2。此时所有下标都已解锁。
- 交换下标 0 和 1。数组 `nums` 变为 `[1,3,2]`。
- 交换下标 1 和 2。数组 `nums` 变为 `[1,2,3]`。

总操作次数为 `2 + 2 = 4`。

**示例 3：**

**输入：** nums = \[2,3,1\], locked = \[1,0,0\], k = 0

**输出：** -1

**解释：**

下标 0 被锁定，因此它的值无法被移动。由于 `k = 0`，无法解锁任何下标。因此，无法对数组进行排序。

**提示：**

- `1 <= n == nums.length == locked.length <= 2000`
- `1 <= nums[i] <= n`
- `0 <= locked[i] <= 1`
- `nums` 是范围 `[1, n]` 内整数的一个排列。
- `0 <= k <= n`

## English Statement

You are given an integer array `nums` of length `n`, where `nums` is a **permutation** of the integers in the range `[1, n]`.

You are also given a **binary** array `locked` of length `n` and an integer `k`.

- `locked[i] = 1` means index `i` is locked.
- `locked[i] = 0` means index `i` is unlocked.

You may perform the following operations in **any order**:

- **Swap:** Choose an index `i` such that both indices `i` and `i + 1` are currently unlocked, and swap `nums[i]` and `nums[i + 1]`.
- **Unlock:** Choose an index `i` such that `locked[i] = 1` and **permanently** unlock it by setting `locked[i] = 0`.

You may perform any number of swap operations but **at most** `k` unlock operations.

Return the **minimum total number of operations** required to sort `nums` in **strictly increasing** order. If it is impossible, return -1.

**Example 1:**

**Input:** nums = \[2,1,3,4\], locked = \[0,1,0,1\], k = 1

**Output:** 2

**Explanation:**

- Unlock index 1. The array `locked` becomes `[0,0,0,1]`.
- Swap `nums[0]` and `nums[1]`. The array `nums` becomes `[1,2,3,4]`.

The total number of operations is `1 + 1 = 2`.

**Example 2:**

**Input:** nums = \[3,1,2\], locked = \[1,0,1\], k = 2

**Output:** 4

**Explanation:**

- Unlock indices 0 and 2. All indices are now unlocked.
- Swap indices 0 and 1. The array `nums` becomes `[1,3,2]`.
- Swap indices 1 and 2. The array `nums` becomes `[1,2,3]`.

The total number of operations is `2 + 2 = 4`.

**Example 3:**

**Input:** nums = \[2,3,1\], locked = \[1,0,0\], k = 0

**Output:** -1

**Explanation:**

Index 0 is locked, so its value cannot be moved. Since `k = 0`, no indices can be unlocked. Therefore, sorting the array is impossible.

**Constraints:**

- `1 <= n == nums.length == locked.length <= 2000`
- `1 <= nums[i] <= n`
- `0 <= locked[i] <= 1`
- `nums` is a permutation of the integers in the range `[1, n]`.
- `0 <= k <= n`

Can you solve this in `O(nlog(n))`?

## Hints

- **1a (Prefix Analysis)**: Sorting by adjacent swaps requires at least the inversion count, and that number of swaps is achievable whenever the necessary positions are unlocked.
- **1b (Prefix Analysis)**: A locked index `i` can remain locked exactly when `nums[i] == i + 1` and `max(nums[0..i]) == i + 1`. Otherwise, its element must move or another element must cross that position.
- **1c (Prefix Analysis)**: Count the locked positions that must be unlocked. If their number exceeds `k`, return -1. Otherwise, add that number to the inversion count.
- **2a (Inversion Intervals)**: For every inversion `i < j` with `nums[i] > nums[j]`, every position in `[i, j]` must be unlocked before sorting can finish.
- **2b (Inversion Intervals)**: Enumerate inversions and use a difference array to mark the union of their intervals. Count the initially locked positions in this union, check the unlock budget, and add their count to the number of inversions.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minOperations(self, nums: list[int], locked: list[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minOperations(vector<int>& nums, vector<int>& locked, int k) {
        
    }
};
```
