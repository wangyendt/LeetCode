---
id: "4133"
slug: "longest-mirror-subsequence"
difficulty: "Hard"
category: "Algorithms"
tags: []
ac_rate: 54.91183879093199
likes: 0
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/longest-mirror-subsequence/"
leetcode_com_url: "https://leetcode.com/problems/longest-mirror-subsequence/"
---

# 4133. 最长镜像子序列 / Longest Mirror Subsequence

## 中文题目

给你一个整数数组 `nums`。

如果一个 **非空****子序列** 的 **前半部分** 之和等于其 **后半部分** 之和，则称其为 **镜像子序列** 。

对于长度为 **奇数** 的子序列，在比较两部分之和时忽略 **正中间** 的元素。特别地，长度为 1 的子序列始终是镜像子序列。

返回一个整数，表示 `nums` 中 **最长镜像子序列** 的**长度**。

**子序列** 是指从另一个数组中删除一些或不删除元素，且不改变剩余元素顺序所得到的新数组。

**示例 1:**

**输入:** nums = \[4,-5,9,2,3,-4\]

**输出:** 5

**解释:**

- 其中一个最长镜像子序列是 `[4, -5, 9, 3, -4]`。
- 它的前半部分是 `[4, -5]`，和为 `4 + (-5) = -1`。
- 中间元素 9 被忽略。
- 它的后半部分是 `[3, -4]`，和为 `3 + (-4) = -1`。
- 因此，该子序列是一个长度为 5 的镜像子序列。

**示例 2:**

**输入:** nums = \[1,2,1,2\]

**输出:** 4

**解释:**

- 整个数组就是一个镜像子序列。
- 它的前半部分是 `[1, 2]`，和为 `1 + 2 = 3`。
- 它的后半部分是 `[1, 2]`，和为 `1 + 2 = 3`。
- 由于两部分之和相等，所以答案是 4。

**示例 3:**

**输入:** nums = \[1,2,3\]

**输出:** 1

**解释:**

不存在长度为 2 或 3 的镜像子序列，因此答案是 1。

**提示:**

- `1 <= nums.length <= 50`
- `-20 <= nums[i] <= 20`

## English Statement

You are given an integer array `nums`.

A **non-empty** **subsequence** is called a **mirror subsequence** if the sum of its **first half** is equal to the sum of its **second half**.

For subsequences of **odd** length, the **middle** element is ignored when comparing the two halves. In particular, a subsequence of length 1 is always a mirror subsequence.

Return an integer denoting the **length** of the **longest mirror subsequence** in `nums`.

**Example 1:**

**Input:** nums = \[4,-5,9,2,3,-4\]

**Output:** 5

**Explanation:**

- One longest mirror subsequence is `[4, -5, 9, 3, -4]`.
- Its first half is `[4, -5]`, with sum `4 + (-5) = -1`.
- The middle element 9 is ignored.
- Its second half is `[3, -4]`, with sum `3 + (-4) = -1`.
- Thus, this subsequence is a mirror subsequence of length 5.

**Example 2:**

**Input:** nums = \[1,2,1,2\]

**Output:** 4

**Explanation:**

- The entire array is a mirror subsequence.
- Its first half is `[1, 2]`, with sum `1 + 2 = 3`.
- Its second half is `[1, 2]`, with sum `1 + 2 = 3`.
- Since both sums are equal, the answer is 4.

**Example 3:**

**Input:** nums = \[1,2,3\]

**Output:** 1

**Explanation:**

There is no mirror subsequence of length 2 or 3, so the answer is 1.

**Constraints:**

- `1 <= nums.length <= 50`
- `-20 <= nums[i] <= 20`

## Hints

- Try every possible position to split the array into a left part and a right part. To form an even-length mirror subsequence, select the same number of elements from each part so that their sums are equal.
- Build prefix and suffix subset-sum DP tables that track both the number of selected elements and their sum. The small element values keep the sum range manageable.
- For each split, find the largest count c for which some sum is reachable using c elements on both sides. This gives a candidate length of 2c.
- For odd lengths, choose an element as the ignored middle. Match states using elements strictly before and strictly after it, giving a candidate length of 2c + 1.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def longestMirrorSubsequence(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int longestMirrorSubsequence(vector<int>& nums) {
        
    }
};
```
