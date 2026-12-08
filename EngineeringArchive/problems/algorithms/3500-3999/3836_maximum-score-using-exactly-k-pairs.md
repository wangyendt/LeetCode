---
id: "3836"
slug: "maximum-score-using-exactly-k-pairs"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","dynamic-programming"]
ac_rate: 60.67198452985255
likes: 11
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-score-using-exactly-k-pairs/"
leetcode_com_url: "https://leetcode.com/problems/maximum-score-using-exactly-k-pairs/"
---

# 3836. 恰好 K 个下标对的最大得分 / Maximum Score Using Exactly K Pairs

## 中文题目

给你两个长度分别为 `n` 和 `m` 的整数数组 `nums1` 和 `nums2`，以及一个整数 `k`。

你必须 **恰好** 选择 `k` 对下标 `(i1, j1), (i2, j2), ..., (ik, jk)`，使得：

- `0 <= i1 < i2 < ... < ik < n`
- `0 <= j1 < j2 < ... < jk < m`

对于每对选择的下标 `(i, j)`，你将获得 `nums1[i] * nums2[j]` 的得分。

总 **得分** 是所有选定下标对的乘积的 **总和**。

返回一个整数，表示可以获得的 **最大** 总得分。

**示例 1:**

**输入：** nums1 = \[1,3,2\], nums2 = \[4,5,1\], k = 2

**输出：** 22

**解释：**

一种最优的下标对选择方案是：

- `(i1, j1) = (1, 0)`，得分为 `3 * 4 = 12`
- `(i2, j2) = (2, 1)`，得分为 `2 * 5 = 10`

总得分为 `12 + 10 = 22`。

**示例 2:**

**输入：** nums1 = \[-2,0,5\], nums2 = \[-3,4,-1,2\], k = 2

**输出：** 26

**解释：**

一种最优的下标对选择方案是：

- `(i1, j1) = (0, 0)`，得分为 `-2 * -3 = 6`
- `(i2, j2) = (2, 1)`，得分为 `5 * 4 = 20`

总得分为 `6 + 20 = 26`。

**示例 3:**

**输入：** nums1 = \[-3,-2\], nums2 = \[1,2\], k = 2

**输出：** -7

**解释：**

最优的下标对选择方案是：

- `(i1, j1) = (0, 0)`，得分为 `-3 * 1 = -3`
- `(i2, j2) = (1, 1)`，得分为 `-2 * 2 = -4`

总得分为 `-3 + (-4) = -7`。

**提示：**

- `1 <= n == nums1.length <= 100`
- `1 <= m == nums2.length <= 100`
- `-106 <= nums1[i], nums2[i] <= 106`
- `1 <= k <= min(n, m)`

## English Statement

You are given two integer arrays `nums1` and `nums2` of lengths `n` and `m` respectively, and an integer `k`.

You must choose **exactly** `k` pairs of indices `(i1, j1), (i2, j2), ..., (ik, jk)` such that:

- `0 <= i1 < i2 < ... < ik < n`
- `0 <= j1 < j2 < ... < jk < m`

For each chosen pair `(i, j)`, you gain a score of `nums1[i] * nums2[j]`.

The total **score** is the **sum** of the products of all selected pairs.

Return an integer representing the **maximum** achievable total score.

**Example 1:**

**Input:** nums1 = \[1,3,2\], nums2 = \[4,5,1\], k = 2

**Output:** 22

**Explanation:**

One optimal choice of index pairs is:

- `(i1, j1) = (1, 0)` which scores `3 * 4 = 12`
- `(i2, j2) = (2, 1)` which scores `2 * 5 = 10`

This gives a total score of `12 + 10 = 22`.

**Example 2:**

**Input:** nums1 = \[-2,0,5\], nums2 = \[-3,4,-1,2\], k = 2

**Output:** 26

**Explanation:**

One optimal choice of index pairs is:

- `(i1, j1) = (0, 0)` which scores `-2 * -3 = 6`
- `(i2, j2) = (2, 1)` which scores `5 * 4 = 20`

The total score is `6 + 20 = 26`.

**Example 3:**

**Input:** nums1 = \[-3,-2\], nums2 = \[1,2\], k = 2

**Output:** -7

**Explanation:**

The optimal choice of index pairs is:

- `(i1, j1) = (0, 0)` which scores `-3 * 1 = -3`
- `(i2, j2) = (1, 1)` which scores `-2 * 2 = -4`

The total score is `-3 + (-4) = -7`.

**Constraints:**

- `1 <= n == nums1.length <= 100`
- `1 <= m == nums2.length <= 100`
- `-106 <= nums1[i], nums2[i] <= 106`
- `1 <= k <= min(n, m)`

## Hints

- Use dynamic programming
- Let dynamic programming states `dp(i, j, k)`, denote the maximum `k-th` pair sum you can get from the first `nums1[0..i]` and `nums2[0..j]`
- Transition: `dp(i, j, t) = max(dp(i - 1, j, t), dp(i, j - 1, t), dp(i - 1, j - 1, t - 1) + nums1[i] * nums2[j])`

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxScore(self, nums1: List[int], nums2: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maxScore(vector<int>& nums1, vector<int>& nums2, int k) {
        
    }
};
```
