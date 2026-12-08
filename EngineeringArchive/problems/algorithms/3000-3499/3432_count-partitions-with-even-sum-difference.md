---
id: "3432"
slug: "count-partitions-with-even-sum-difference"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","math","prefix-sum"]
ac_rate: 87.71423497025131
likes: 19
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-partitions-with-even-sum-difference/"
leetcode_com_url: "https://leetcode.com/problems/count-partitions-with-even-sum-difference/"
---

# 3432. 统计元素和差值为偶数的分区方案 / Count Partitions with Even Sum Difference

## 中文题目

给你一个长度为 `n` 的整数数组 `nums` 。

**分区** 是指将数组按照下标 `i` （`0 <= i < n - 1`）划分成两个 **非空** 子数组，其中：

- 左子数组包含区间 `[0, i]` 内的所有下标。
- 右子数组包含区间 `[i + 1, n - 1]` 内的所有下标。

对左子数组和右子数组先求元素 **和** 再做 **差** ，统计并返回差值为 **偶数** 的 **分区** 方案数。

**示例 1：**

**输入：**nums = \[10,10,3,7,6\]

**输出：**4

**解释：**

共有 4 个满足题意的分区方案：

- `[10]`、`[10, 3, 7, 6]` 元素和的差值为 `10 - 26 = -16` ，是偶数。
- `[10, 10]`、`[3, 7, 6]` 元素和的差值为 `20 - 16 = 4`，是偶数。
- `[10, 10, 3]`、`[7, 6]` 元素和的差值为 `23 - 13 = 10`，是偶数。
- `[10, 10, 3, 7]`、`[6]` 元素和的差值为 `30 - 6 = 24`，是偶数。

**示例 2：**

**输入：**nums = \[1,2,2\]

**输出：**0

**解释：**

不存在元素和的差值为偶数的分区方案。

**示例 3：**

**输入：**nums = \[2,4,6,8\]

**输出：**3

**解释：**

所有分区方案都满足元素和的差值为偶数。

**提示：**

- `2 <= n == nums.length <= 100`
- `1 <= nums[i] <= 100`

## English Statement

You are given an integer array `nums` of length `n`.

A **partition** is defined as an index `i` where `0 <= i < n - 1`, splitting the array into two **non-empty** subarrays such that:

- Left subarray contains indices `[0, i]`.
- Right subarray contains indices `[i + 1, n - 1]`.

Return the number of **partitions** where the **difference** between the **sum** of the left and right subarrays is **even**.

**Example 1:**

**Input:** nums = \[10,10,3,7,6\]

**Output:** 4

**Explanation:**

The 4 partitions are:

- `[10]`, `[10, 3, 7, 6]` with a sum difference of `10 - 26 = -16`, which is even.
- `[10, 10]`, `[3, 7, 6]` with a sum difference of `20 - 16 = 4`, which is even.
- `[10, 10, 3]`, `[7, 6]` with a sum difference of `23 - 13 = 10`, which is even.
- `[10, 10, 3, 7]`, `[6]` with a sum difference of `30 - 6 = 24`, which is even.

**Example 2:**

**Input:** nums = \[1,2,2\]

**Output:** 0

**Explanation:**

No partition results in an even sum difference.

**Example 3:**

**Input:** nums = \[2,4,6,8\]

**Output:** 3

**Explanation:**

All partitions result in an even sum difference.

**Constraints:**

- `2 <= n == nums.length <= 100`
- `1 <= nums[i] <= 100`

## Hints

- If the parity of the sum is even, the partition is valid; otherwise, there is no partition.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countPartitions(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countPartitions(vector<int>& nums) {
        
    }
};
```
