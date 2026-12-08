---
id: "3164"
slug: "find-the-number-of-good-pairs-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table"]
ac_rate: 39.03143240628024
likes: 56
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-number-of-good-pairs-ii/"
leetcode_com_url: "https://leetcode.com/problems/find-the-number-of-good-pairs-ii/"
---

# 3164. 优质数对的总数 II / Find the Number of Good Pairs II

## 中文题目

给你两个整数数组 `nums1` 和 `nums2`，长度分别为 `n` 和 `m`。同时给你一个**正整数** `k`。

如果 `nums1[i]` 可以被 `nums2[j] * k` 整除，则称数对 `(i, j)` 为 **优质数对**（`0 <= i <= n - 1`, `0 <= j <= m - 1`）。

返回 **优质数对** 的总数。

**示例 1：**

**输入：**nums1 = \[1,3,4\], nums2 = \[1,3,4\], k = 1

**输出：**5

**解释：**

5个优质数对分别是 `(0, 0)`, `(1, 0)`, `(1, 1)`, `(2, 0)`, 和 `(2, 2)`。

**示例 2：**

**输入：**nums1 = \[1,2,4,12\], nums2 = \[2,4\], k = 3

**输出：**2

**解释：**

2个优质数对分别是 `(3, 0)` 和 `(3, 1)`。

**提示：**

- `1 <= n, m <= 105`
- `1 <= nums1[i], nums2[j] <= 106`
- `1 <= k <= 103`

## English Statement

You are given 2 integer arrays `nums1` and `nums2` of lengths `n` and `m` respectively. You are also given a **positive** integer `k`.

A pair `(i, j)` is called **good** if `nums1[i]` is divisible by `nums2[j] * k` (`0 <= i <= n - 1`, `0 <= j <= m - 1`).

Return the total number of **good** pairs.

**Example 1:**

**Input:** nums1 = \[1,3,4\], nums2 = \[1,3,4\], k = 1

**Output:** 5

**Explanation:**

The 5 good pairs are `(0, 0)`, `(1, 0)`, `(1, 1)`, `(2, 0)`, and `(2, 2)`.

**Example 2:**

**Input:** nums1 = \[1,2,4,12\], nums2 = \[2,4\], k = 3

**Output:** 2

**Explanation:**

The 2 good pairs are `(3, 0)` and `(3, 1)`.

**Constraints:**

- `1 <= n, m <= 105`
- `1 <= nums1[i], nums2[j] <= 106`
- `1 <= k <= 103`

## Hints

- Let `f[v]` be the number of occurrences of `v/k` in nums2.
- For each value `v` in nums1, enumerating all its factors `d` (in `sqrt(v)` time) and sum up all the `f[d]` to get the final answer.
- It is also possible to improve the complexity from `len(nums1) * sqrt(v)` to `len(nums1) * log(v)` - How?

## Similar Questions

- [统计可以被 K 整除的下标对数目](https://leetcode.cn/problems/count-array-pairs-divisible-by-k/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def numberOfPairs(self, nums1: List[int], nums2: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long numberOfPairs(vector<int>& nums1, vector<int>& nums2, int k) {
        
    }
};
```
