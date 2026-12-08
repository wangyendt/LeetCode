---
id: "1027"
slug: "longest-arithmetic-subsequence"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","binary-search","dynamic-programming"]
ac_rate: 51.53166308023363
likes: 448
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/longest-arithmetic-subsequence/"
leetcode_com_url: "https://leetcode.com/problems/longest-arithmetic-subsequence/"
---

# 1027. 最长等差数列 / Longest Arithmetic Subsequence

## 中文题目

给定一个整数数组 `nums`，返回 `nums` 中最长等差子序列的长度。

**注意**：

- **子序列** 是由另一个数组删除一些（也可以不删除）元素后得到的数组，并且不改变剩余元素之间的相对顺序。
- 如果对于所有 `0 <= i < seq.length - 1`，`seq[i + 1] - seq[i]` 的值都相同，则称序列 `seq` 为等差序列。

**示例 1：**

**输入：** nums = \[3, 6, 9, 12\]

**输出：** 4

**解释：** 整个数组本身就是一个公差为 3 的等差序列，因此最长等差子序列为 `[3, 6, 9, 12]`，长度为 4。

**示例 2：**

**输入：** nums = \[9, 4, 7, 2, 10\]

**输出：** 3

**解释：** 最长等差子序列为 `[4, 7, 10]`（下标分别为 `1`、`2`、`4`），公差为 3。不存在长度为 4 的等差子序列。

**示例 3：**

**输入：** nums = \[20, 1, 15, 3, 10, 5, 8\]

**输出：** 4

**解释：** 最长等差子序列为 `[20, 15, 10, 5]`（下标分别为 `0`、`2`、`4`、`5`），公差为 -5。

**提示：**

- `2 <= nums.length <= 1500`
- `0 <= nums[i] <= 500`

## English Statement

Given an array `nums` of integers, return *the length of the longest arithmetic subsequence in* `nums`.

**Note** that:

- A **subsequence** is an array that can be derived from another array by deleting some or no elements without changing the order of the remaining elements.
- A sequence `seq` is arithmetic if `seq[i + 1] - seq[i]` are all the same value (for `0 <= i < seq.length - 1`).

**Example 1:**

**Input:** nums = \[3, 6, 9, 12\]

**Output:** 4

**Explanation:** The whole array is already an arithmetic sequence with a common difference of 3, so the longest arithmetic subsequence is `[3, 6, 9, 12]`, of length 4.

**Example 2:**

**Input:** nums = \[9, 4, 7, 2, 10\]

**Output:** 3

**Explanation:** The longest arithmetic subsequence is `[4, 7, 10]` (indices `1`, `2`, `4`), with a common difference of 3. There is no arithmetic subsequence of length 4.

**Example 3:**

**Input:** nums = \[20, 1, 15, 3, 10, 5, 8\]

**Output:** 4

**Explanation:** The longest arithmetic subsequence is `[20, 15, 10, 5]` (indices `0`, `2`, `4`, `5`), with a common difference of -5.

**Constraints:**

- `2 <= nums.length <= 1500`
- `0 <= nums[i] <= 500`

## Hints

_No hints available._

## Similar Questions

- [摧毁一系列目标](https://leetcode.cn/problems/destroy-sequential-targets/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def longestArithSeqLength(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int longestArithSeqLength(vector<int>& nums) {
        
    }
};
```
