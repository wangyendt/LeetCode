---
id: "3934"
slug: "smallest-unique-subarray"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","hash-table","binary-search","suffix-array","hash-function","rolling-hash"]
ac_rate: 64.88357457520453
likes: 21
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/smallest-unique-subarray/"
leetcode_com_url: "https://leetcode.com/problems/smallest-unique-subarray/"
---

# 3934. 最短唯一子数组 / Smallest Unique Subarray

## 中文题目

给你一个整数数组 `nums` 。

找出 `nums` 中与其他任何 **子数组** 均 **不** **相同** 的 **子数组** 的 **最小** 长度。

返回一个整数，表示此类 **子数组** 的 **最小可能长度** 。

**子数组** 是数组中的一个连续的非空元素序列。

如果两个 **子数组** 具有相同的长度，并且对应位置的元素也相同，则认为这两个 **子数组** 是相同的。

**示例 1：**

**输入：** nums = \[3,3,3\]

**输出：** 3

**解释：**

- 长度为 1 的子数组：`[3]` → 出现 3 次
- 长度为 2 的子数组：`[3, 3]` → 出现 2 次
- 长度为 3 的子数组：`[3, 3, 3]` → 出现 1 次

子数组 `[3, 3, 3]` 是唯一的，因此最小唯一子数组的长度为 3。

**示例 2：**

**输入：** nums = \[2,1,2,3,3\]

**输出：** 1

**解释：**

长度为 1 的子数组：

- `[2]` → 出现 2 次
- `[1]` → 出现 1 次
- `[3]` → 出现 2 次

子数组 `[1]` 是唯一的，因此最小唯一子数组的长度为 1。

**示例 3：**

**输入：** nums = \[1,1,2,2,1\]

**输出：** 2

**解释：**

长度为 1 的子数组：

- `[1]` → 出现 3 次
- `[2]` → 出现 2 次

长度为 2 的子数组：

- `[1, 1]` → 出现 1 次
- `[1, 2]` → 出现 1 次
- `[2, 2]` → 出现 1 次
- `[2, 1]` → 出现 1 次

至少有一个长度为 2 的子数组是唯一的，因此最小唯一子数组的长度为 2。

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 105`

## English Statement

You are given an integer array `nums`.

Find the **minimum** length of a subarray that is **not** **identical** to any other **subarray** in `nums`.

Return an integer denoting the **minimum possible length** of such a **subarray**.

Two **subarrays** are considered identical if they have the same length and the same elements in corresponding positions.

**Example 1:**

**Input:** nums = \[3,3,3\]

**Output:** 3

**Explanation:**

- Subarrays of length 1: `[3]` → appears 3 times
- Subarrays of length 2: `[3, 3]` → appears 2 times
- Subarrays of length 3: `[3, 3, 3]` → appears once

The subarray `[3, 3, 3]` is unique, so the smallest unique subarray length is 3.

**Example 2:**

**Input:** nums = \[2,1,2,3,3\]

**Output:** 1

**Explanation:**

Subarrays of length 1:

- `[2]` → appears 2 times
- `[1]` → appears once
- `[3]` → appears 2 times

The subarray `[1]` is unique, so the smallest unique subarray length is 1.

**Example 3:**

**Input:** nums = \[1,1,2,2,1\]

**Output:** 2

**Explanation:**

Subarrays of length 1:

- `[1]` → appears 3 times
- `[2]` → appears 2 times

Subarrays of length 2:

- `[1, 1]` → appears once
- `[1, 2]` → appears once
- `[2, 2]` → appears once
- `[2, 1]` → appears once

There is at least one subarray of length 2 that is unique, so the smallest unique subarray length is 2.

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 105`

## Hints

- Think in terms of checking a fixed length `len`: count all subarrays of length `len`, and see whether any one appears exactly once.
- Use rolling hash so each subarray can be represented in `O(1)` after preprocessing, instead of comparing arrays directly.
- The answer can be binary searched because if there is a unique subarray of length `len`, then there is also a unique subarray of some length `> len`.
- For each checked length, store frequencies of hashes in a hashmap. If any hash has frequency 1, that length works.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def smallestUniqueSubarray(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int smallestUniqueSubarray(vector<int>& nums) {
        
    }
};
```
