---
id: "3752"
slug: "lexicographically-smallest-negated-permutation-that-sums-to-target"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","math","two-pointers","sorting"]
ac_rate: 38.57142857142857
likes: 7
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/lexicographically-smallest-negated-permutation-that-sums-to-target/"
leetcode_com_url: "https://leetcode.com/problems/lexicographically-smallest-negated-permutation-that-sums-to-target/"
---

# 3752. 字典序最小和为目标值且绝对值是排列的数组 / Lexicographically Smallest Negated Permutation that Sums to Target

## 中文题目

给你一个正整数 `n` 和一个整数 `target`。

请返回一个大小为 `n` 的 **字典序最小** 的整数数组，并满足：

- 其元素 **和** 等于 `target`。
- 其元素的 **绝对值** 组成一个大小为 `n` 的 **排列**。

如果不存在这样的数组，则返回一个空数组。

如果数组 `a` 和 `b` 在第一个不同的位置上，数组 `a` 的元素小于 `b` 的对应元素，则认为数组 `a` **字典序小于** 数组 `b`。

大小为 `n` 的 **排列** 是对整数 `1, 2, ..., n` 的重新排列。

**示例 1：**

**输入：** n = 3, target = 0

**输出：** \[-3,1,2\]

**解释：**

和为 0 且绝对值组成大小为 3 的排列的数组有：

- `[-3, 1, 2]`
- `[-3, 2, 1]`
- `[-2, -1, 3]`
- `[-2, 3, -1]`
- `[-1, -2, 3]`
- `[-1, 3, -2]`
- `[1, -3, 2]`
- `[1, 2, -3]`
- `[2, -3, 1]`
- `[2, 1, -3]`
- `[3, -2, -1]`
- `[3, -1, -2]`

字典序最小的是 `[-3, 1, 2]`。

**示例 2：**

**输入：** n = 1, target = 10000000000

**输出：** \[\]

**解释：**

不存在和为 10000000000 且绝对值组成大小为 1 的排列的数组。因此，答案是 `[]`。

**提示：**

- `1 <= n <= 105`
- `-1010 <= target <= 1010`

## English Statement

You are given a positive integer `n` and an integer `target`.

Return the **lexicographically smallest** array of integers of size `n` such that:

- The **sum** of its elements equals `target`.
- The **absolute values** of its elements form a **permutation** of size `n`.

If no such array exists, return an empty array.

A **permutation** of size `n` is a rearrangement of integers `1, 2, ..., n`.

**Example 1:**

**Input:** n = 3, target = 0

**Output:** \[-3,1,2\]

**Explanation:**

The arrays that sum to 0 and whose absolute values form a permutation of size 3 are:

- `[-3, 1, 2]`
- `[-3, 2, 1]`
- `[-2, -1, 3]`
- `[-2, 3, -1]`
- `[-1, -2, 3]`
- `[-1, 3, -2]`
- `[1, -3, 2]`
- `[1, 2, -3]`
- `[2, -3, 1]`
- `[2, 1, -3]`
- `[3, -2, -1]`
- `[3, -1, -2]`

The lexicographically smallest one is `[-3, 1, 2]`.

**Example 2:**

**Input:** n = 1, target = 10000000000

**Output:** \[\]

**Explanation:**

There are no arrays that sum to 10000000000 and whose absolute values form a permutation of size 1. Therefore, the answer is `[]`.

**Constraints:**

- `1 <= n <= 105`
- `-1010 <= target <= 1010`

## Hints

- Start with all numbers positive: `[1, 2, ..., n]`. Let `S = n * (n + 1) / 2`.
- If `target < -S` or `target > S` or `(S - target) % 2 == 1` then no solution - return `[]`.
- Let `D = S - target` (nonnegative). Flipping `x` to `-x` reduces the sum by `2*x`.
- For `x = n` down to `1`: if `2x <= D` then flip `x` and set `D -= 2x`.
- Build the array using the chosen signs and sort it in ascending order to obtain the lexicographically smallest result.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def lexSmallestNegatedPerm(self, n: int, target: int) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> lexSmallestNegatedPerm(int n, long long target) {
        
    }
};
```
