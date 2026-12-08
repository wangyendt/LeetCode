---
id: "3470"
slug: "permutations-iv"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","math","combinatorics","enumeration"]
ac_rate: 42.932728647014365
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/permutations-iv/"
leetcode_com_url: "https://leetcode.com/problems/permutations-iv/"
---

# 3470. 全排列 IV / Permutations IV

## 中文题目

给你两个整数 `n` 和 `k`，一个 **交替排列** 是前 `n` 个正整数的排列，且任意相邻 **两个** 元素不都为奇数或都为偶数。

返回第 **k** 个 **交替排列** ，并按 **字典序** 排序。如果有效的 **交替排列** 少于 `k` 个，则返回一个空列表。

**示例 1**

**输入：**n = 4, k = 6

**输出：**\[3,4,1,2\]

**解释：**

`[1, 2, 3, 4]` 的交替排列按字典序排序后为：

1. `[1, 2, 3, 4]`
2. `[1, 4, 3, 2]`
3. `[2, 1, 4, 3]`
4. `[2, 3, 4, 1]`
5. `[3, 2, 1, 4]`
6. `[3, 4, 1, 2]` ← 第 6 个排列
7. `[4, 1, 2, 3]`
8. `[4, 3, 2, 1]`

由于 `k = 6`，我们返回 `[3, 4, 1, 2]`。

**示例 2**

**输入：**n = 3, k = 2

**输出：**\[3,2,1\]

**解释：**

`[1, 2, 3]` 的交替排列按字典序排序后为：

1. `[1, 2, 3]`
2. `[3, 2, 1]` ← 第 2 个排列

由于 `k = 2`，我们返回 `[3, 2, 1]`。

**示例 3**

**输入：**n = 2, k = 3

**输出：**\[\]

**解释：**

`[1, 2]` 的交替排列按字典序排序后为：

1. `[1, 2]`
2. `[2, 1]`

只有 2 个交替排列，但 `k = 3` 超出了范围。因此，我们返回一个空列表 `[]`。

**提示：**

- `1 <= n <= 100`
- `1 <= k <= 1015`

## English Statement

Given two integers, `n` and `k`, an **alternating permutation** is a permutation of the first `n` positive integers such that no **two** adjacent elements are both odd or both even.

Return the **k-th** **alternating permutation** sorted in *lexicographical order*. If there are fewer than `k` valid **alternating permutations**, return an empty list.

**Example 1:**

**Input:** n = 4, k = 6

**Output:** \[3,4,1,2\]

**Explanation:**

The lexicographically-sorted alternating permutations of `[1, 2, 3, 4]` are:

1. `[1, 2, 3, 4]`
2. `[1, 4, 3, 2]`
3. `[2, 1, 4, 3]`
4. `[2, 3, 4, 1]`
5. `[3, 2, 1, 4]`
6. `[3, 4, 1, 2]` ← 6th permutation
7. `[4, 1, 2, 3]`
8. `[4, 3, 2, 1]`

Since `k = 6`, we return `[3, 4, 1, 2]`.

**Example 2:**

**Input:** n = 3, k = 2

**Output:** \[3,2,1\]

**Explanation:**

The lexicographically-sorted alternating permutations of `[1, 2, 3]` are:

1. `[1, 2, 3]`
2. `[3, 2, 1]` ← 2nd permutation

Since `k = 2`, we return `[3, 2, 1]`.

**Example 3:**

**Input:** n = 2, k = 3

**Output:** \[\]

**Explanation:**

The lexicographically-sorted alternating permutations of `[1, 2]` are:

1. `[1, 2]`
2. `[2, 1]`

There are only 2 alternating permutations, but `k = 3`, which is out of range. Thus, we return an empty list `[]`.

**Constraints:**

- `1 <= n <= 100`
- `1 <= k <= 1015`

## Hints

- If `n` is odd, the first number must be odd.
- If `n` is even, the first number can be either odd or even.
- From smallest to largest, place each number and subtract the number of permutations from `k`.
- The number of permutations can be calculated using factorials.

## Similar Questions

- [全排列 III](https://leetcode.cn/problems/permutations-iii/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def permute(self, n: int, k: int) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> permute(int n, long long k) {
        
    }
};
```
