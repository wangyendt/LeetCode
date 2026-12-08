---
id: "3757"
slug: "number-of-effective-subsequences"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","array","math","dynamic-programming","combinatorics"]
ac_rate: 57.80068728522337
likes: 5
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/number-of-effective-subsequences/"
leetcode_com_url: "https://leetcode.com/problems/number-of-effective-subsequences/"
---

# 3757. 有效子序列的数量 / Number of Effective Subsequences

## 中文题目

给你一个整数数组 `nums`。

数组的 **强度** 定义为数组中所有元素的 **按位或 (Bitwise OR)** 。

如果移除某个 **子序列** 会使剩余数组的 **强度严格减少** ，那么该子序列被称为 **有效子序列** 。

返回数组中 **有效子序列** 的数量。由于答案可能很大，请返回结果对 `109 + 7` 取模后的值。

**子序列** 是一个 **非空** 数组，它是由另一个数组删除一些（或不删除任何）元素，并且不改变剩余元素的相对顺序得到的。

空数组的按位或为 0。

**示例 1：**

**输入：** nums = \[1,2,3\]

**输出：** 3

**解释：**

- 数组的按位或为 `1 OR 2 OR 3 = 3`。
- 有效子序列为：

  - `[1, 3]`：剩余元素 `[2]` 的按位或为 2。
  - `[2, 3]`：剩余元素 `[1]` 的按位或为 1。
  - `[1, 2, 3]`：剩余元素 `[]` 的按位或为 0。
- 因此，有效子序列的总数为 3。

**示例 2：**

**输入：** nums = \[7,4,6\]

**输出：** 4

**解释：**

- 数组的按位或为 `7 OR 4 OR 6 = 7`。
- 有效子序列为：

  - `[7]`：剩余元素 `[4, 6]` 的按位或为 6。
  - `[7, 4]`：剩余元素 `[6]` 的按位或为 6。
  - `[7, 6]`：剩余元素 `[4]` 的按位或为 4。
  - `[7, 4, 6]`：剩余元素 `[]` 的按位或为 0。
- 因此，有效子序列的总数为 4。

**示例 3：**

**输入：** nums = \[8,8\]

**输出：** 1

**解释：**

- 数组的按位或为 `8 OR 8 = 8`。
- 只有子序列 `[8, 8]` 是有效的，因为移除它会使剩余数组为空，按位或为 0。
- 因此，有效子序列的总数为 1。

**示例 4：**

**输入：** nums = \[2,2,1\]

**输出：** 5

**解释：**

- 数组的按位或为 `2 OR 2 OR 1 = 3`。
- 有效子序列为：

  - `[1]`：剩余元素 `[2, 2]` 的按位或为 2。
  - `[2, 1]`（包括 `nums[0]` 和 `nums[2]`）：剩余元素 `[2]` 的按位或为 2。
  - `[2, 1]`（包括 `nums[1]` 和 `nums[2]`）：剩余元素 `[2]` 的按位或为 2。
  - `[2, 2]`：剩余元素 `[1]` 的按位或为 1。
  - `[2, 2, 1]`：剩余元素 `[]` 的按位或为 0。
- 因此，有效子序列的总数为 5。

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 106`

## English Statement

You are given an integer array `nums`.

The **strength** of the array is defined as the **bitwise OR** of all its elements.

A **subsequence** is considered **effective** if removing that subsequence **strictly decreases** the strength of the remaining elements.

Return the number of **effective subsequences** in `nums`. Since the answer may be large, return it **modulo** `109 + 7`.

The bitwise OR of an empty array is 0.

**Example 1:**

**Input:** nums = \[1,2,3\]

**Output:** 3

**Explanation:**

- The Bitwise OR of the array is `1 OR 2 OR 3 = 3`.
- Subsequences that are effective are:

  - `[1, 3]`: The remaining element `[2]` has a Bitwise OR of 2.
  - `[2, 3]`: The remaining element `[1]` has a Bitwise OR of 1.
  - `[1, 2, 3]`: The remaining elements `[]` have a Bitwise OR of 0.
- Thus, the total number of effective subsequences is 3.

**Example 2:**

**Input:** nums = \[7,4,6\]

**Output:** 4

**Explanation:**​​​​​​​

- The Bitwise OR of the array is `7 OR 4 OR 6 = 7`.
- Subsequences that are effective are:

  - `[7]`: The remaining elements `[4, 6]` have a Bitwise OR of 6.
  - `[7, 4]`: The remaining element `[6]` has a Bitwise OR of 6.
  - `[7, 6]`: The remaining element `[4]` has a Bitwise OR of 4.
  - `[7, 4, 6]`: The remaining elements `[]` have a Bitwise OR of 0.
- Thus, the total number of effective subsequences is 4.

**Example 3:**

**Input:** nums = \[8,8\]

**Output:** 1

**Explanation:**

- The Bitwise OR of the array is `8 OR 8 = 8`.
- Only the subsequence `[8, 8]` is effective since removing it leaves `[]` which has a Bitwise OR of 0.
- Thus, the total number of effective subsequences is 1.

**Example 4:**

**Input:** nums = \[2,2,1\]

**Output:** 5

**Explanation:**

- The Bitwise OR of the array is `2 OR 2 OR 1 = 3`.
- Subsequences that are effective are:

  - `[1]`: The remaining elements `[2, 2]` have a Bitwise OR of 2.
  - `[2, 1]` (using `nums[0]`, `nums[2]`): The remaining element `[2]` has a Bitwise OR of 2.
  - `[2, 1]` (using `nums[1]`, `nums[2]`): The remaining element `[2]` has a Bitwise OR of 2.
  - `[2, 2]`: The remaining element `[1]` has a Bitwise OR of 1.
  - `[2, 2, 1]`: The remaining elements `[]` have a Bitwise OR of 0.
- Thus, the total number of effective subsequences is 5.

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 106`

## Hints

- The bitwise OR is reduced if a bit is completely removed from the array OR.
- To completely remove a bit, all of its occurrences must be removed from the array.
- Count such subsets and apply inclusion-exclusion on the bits.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countEffective(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countEffective(vector<int>& nums) {
        
    }
};
```
