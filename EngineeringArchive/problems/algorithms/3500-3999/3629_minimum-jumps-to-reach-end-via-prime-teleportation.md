---
id: "3629"
slug: "minimum-jumps-to-reach-end-via-prime-teleportation"
difficulty: "Medium"
category: "Algorithms"
tags: ["breadth-first-search","array","hash-table","math","number-theory"]
ac_rate: 38.365546218487395
likes: 28
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-jumps-to-reach-end-via-prime-teleportation/"
leetcode_com_url: "https://leetcode.com/problems/minimum-jumps-to-reach-end-via-prime-teleportation/"
---

# 3629. 通过质数传送到达终点的最少跳跃次数 / Minimum Jumps to Reach End via Prime Teleportation

## 中文题目

给你一个长度为 `n` 的整数数组 `nums`。

你从下标 0 开始，目标是到达下标 `n - 1`。

在任何下标 `i` 处，你可以执行以下操作之一：

- **移动到相邻格子**：跳到下标 `i + 1` 或 `i - 1`，如果该下标在边界内。
- **质数传送**：如果 `nums[i]` 是一个**质数** `p`，你可以立即跳到任何满足 `nums[j] % p == 0` 的下标 `j` 处，且下标 `j != i` 。

返回到达下标 `n - 1` 所需的 **最少** 跳跃次数。

**质数** 是一个大于 1 的自然数，只有两个因子，1 和它本身。

**示例 1:**

**输入:** nums = \[1,2,4,6\]

**输出:** 2

**解释:**

一个最优的跳跃序列是：

- 从下标 `i = 0` 开始。向相邻下标 1 跳一步。
- 在下标 `i = 1`，`nums[1] = 2` 是一个质数。因此，我们传送到索引 `i = 3`，因为 `nums[3] = 6` 可以被 2 整除。

因此，答案是 2。

**示例 2:**

**输入:** nums = \[2,3,4,7,9\]

**输出:** 2

**解释:**

一个最优的跳跃序列是：

- 从下标 `i = 0` 开始。向相邻下标 `i = 1` 跳一步。
- 在下标 `i = 1`，`nums[1] = 3` 是一个质数。因此，我们传送到下标 `i = 4`，因为 `nums[4] = 9` 可以被 3 整除。

因此，答案是 2。

**示例 3:**

**输入:** nums = \[4,6,5,8\]

**输出:** 3

**解释:**

- 由于无法进行传送，我们通过 `0 → 1 → 2 → 3` 移动。因此，答案是 3。

**提示:**

- `1 <= n == nums.length <= 105`
- `1 <= nums[i] <= 106`

## English Statement

You are given an integer array `nums` of length `n`.

You start at index 0, and your goal is to reach index `n - 1`.

From any index `i`, you may perform one of the following operations:

- **Adjacent Step**: Jump to index `i + 1` or `i - 1`, if the index is within bounds.
- **Prime Teleportation**: If `nums[i]` is a prime number `p`, you may instantly jump to any index `j != i` such that `nums[j] % p == 0`.

Return the **minimum** number of jumps required to reach index `n - 1`.

**Example 1:**

**Input:** nums = \[1,2,4,6\]

**Output:** 2

**Explanation:**

One optimal sequence of jumps is:

- Start at index `i = 0`. Take an adjacent step to index 1.
- At index `i = 1`, `nums[1] = 2` is a prime number. Therefore, we teleport to index `i = 3` as `nums[3] = 6` is divisible by 2.

Thus, the answer is 2.

**Example 2:**

**Input:** nums = \[2,3,4,7,9\]

**Output:** 2

**Explanation:**

One optimal sequence of jumps is:

- Start at index `i = 0`. Take an adjacent step to index `i = 1`.
- At index `i = 1`, `nums[1] = 3` is a prime number. Therefore, we teleport to index `i = 4` since `nums[4] = 9` is divisible by 3.

Thus, the answer is 2.

**Example 3:**

**Input:** nums = \[4,6,5,8\]

**Output:** 3

**Explanation:**

- Since no teleportation is possible, we move through `0 → 1 → 2 → 3`. Thus, the answer is 3.

**Constraints:**

- `1 <= n == nums.length <= 105`
- `1 <= nums[i] <= 106`

## Hints

- Use a breadth-first search.
- Precompute prime factors of each `nums[i]` via a sieve, and build a bucket `bucket[p]` mapping each prime `p` to all indices `j` with `nums[j] % p == 0`.
- During the BFS, when at index `i`, enqueue its adjacent steps (`i+1` and `i-1`) and all indices in `bucket[p]` for each prime `p` dividing `nums[i]`, then clear `bucket[p]` so each prime's bucket is visited only once.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minJumps(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minJumps(vector<int>& nums) {
        
    }
};
```
