---
id: "3901"
slug: "good-subsequence-queries"
difficulty: "Hard"
category: "Algorithms"
tags: ["segment-tree","array","math","number-theory"]
ac_rate: 41.10838302350053
likes: 5
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/good-subsequence-queries/"
leetcode_com_url: "https://leetcode.com/problems/good-subsequence-queries/"
---

# 3901. 好子序列查询 / Good Subsequence Queries

## 中文题目

给你一个长度为 `n` 的整数数组 `nums` 和一个整数 `p`。

如果 `nums` 的一个 **非空子序列** 满足以下条件，则称其为 **好子序列**：

- 其长度 **严格小于** `n`。
- 其所有元素的 **最大公约数（GCD）**恰好等于 `p`。

另给定一个长度为 `q` 的二维整数数组 `queries`，其中 `queries[i] = [indi, vali]` 表示你需要将 `nums[indi]` 更新为 `vali`。

在每次查询更新后，判断当前数组中是否存在 **任意一个好子序列**。

返回一个整数，表示使得数组中存在 **好子序列** 的查询 **次数**。

**子序列** 是指通过删除原序列中的某些元素或不删除任何元素，并且不改变剩余元素相对顺序后得到的序列。

`gcd(a, b)` 表示 `a` 和 `b` 的 **最大公约数**。

**示例 1：**

**输入：** nums = \[4,8,12,16\], p = 2, queries = \[\[0,3\],\[2,6\]\]

**输出：** 1

**解释：**

| i | `[indi, vali]` | 操作 | 更新后的 `nums` | 是否存在好子序列 |
| --- | --- | --- | --- | --- |
| 0 | `[0, 3]` | 将 `nums[0]` 更新为 `3` | `[3, 8, 12, 16]` | 否，因为不存在最大公约数恰好为 `p = 2` 的子序列 |
| 1 | `[2, 6]` | 将 `nums[2]` 更新为 `6` | `[3, 8, 6, 16]` | 是，子序列 `[8, 6]` 的最大公约数恰好为 `p = 2` |

因此，答案是 1。

**示例 2：**

**输入：** nums = \[4,5,7,8\], p = 3, queries = \[\[0,6\],\[1,9\],\[2,3\]\]

**输出：** 2

**解释：**

| i | `[indi, vali]` | 操作 | 更新后的 `nums` | 是否存在好子序列 |
| --- | --- | --- | --- | --- |
| 0 | `[0, 6]` | 将 `nums[0]` 更新为 `6` | `[6, 5, 7, 8]` | 否，因为不存在最大公约数恰好为 `p = 3` 的子序列 |
| 1 | `[1, 9]` | 将 `nums[1]` 更新为 `9` | `[6, 9, 7, 8]` | 是，子序列 `[6, 9]` 的最大公约数恰好为 `p = 3` |
| 2 | `[2, 3]` | 将 `nums[2]` 更新为 `3` | `[6, 9, 3, 8]` | 是，子序列 `[6, 9, 3]` 的最大公约数恰好为 `p = 3` |

因此，答案是 2。

**示例 3：**

**输入：** nums = \[5,7,9\], p = 2, queries = \[\[1,4\],\[2,8\]\]

**输出：** 0

**解释：**

| i | `[indi, vali]` | 操作 | 更新后的 `nums` | 是否存在好子序列 |
| --- | --- | --- | --- | --- |
| 0 | `[1, 4]` | 将 `nums[1]` 更新为 `4` | `[5, 4, 9]` | 否，因为不存在最大公约数恰好为 `p = 2` 的子序列 |
| 1 | `[2, 8]` | 将 `nums[2]` 更新为 `8` | `[5, 4, 8]` | 否，因为不存在最大公约数恰好为 `p = 2` 的子序列 |

因此，答案是 0。

**提示：**

- `2 <= n == nums.length <= 5 * 104`
- `1 <= nums[i] <= 5 * 104`
- `1 <= queries.length <= 5 * 104`
- `queries[i] = [indi, vali]`
- `1 <= vali, p <= 5 * 104`
- `0 <= indi <= n - 1`

## English Statement

You are given an integer array `nums` of length `n` and an integer `p`.

A **non-empty subsequence** of `nums` is called **good** if:

- Its length is **strictly less** than `n`.
- The **greatest common divisor (GCD)** of its elements is **exactly** `p`.

You are also given a 2D integer array `queries` of length `q`, where each `queries[i] = [indi, vali]` indicates that you should update `nums[indi]` to `vali`.

After each query, determine whether there exists **any good subsequence** in the current array.

Return the **number** of queries for which a **good subsequence** exists.

The term `gcd(a, b)` denotes the **greatest common divisor** of `a` and `b`.

**Example 1:**

**Input:** nums = \[4,8,12,16\], p = 2, queries = \[\[0,3\],\[2,6\]\]

**Output:** 1

**Explanation:**

| i | `[indi, vali]` | Operation | Updated `nums` | Any good Subsequence |
| --- | --- | --- | --- | --- |
| 0 | `[0, 3]` | Update `nums[0]` to `3` | `[3, 8, 12, 16]` | No, as no subsequence has GCD exactly `p = 2` |
| 1 | `[2, 6]` | Update `nums[2]` to `6` | `[3, 8, 6, 16]` | Yes, subsequence `[8, 6]` has GCD exactly `p = 2` |

Thus, the answer is 1.

**Example 2:**

**Input:** nums = \[4,5,7,8\], p = 3, queries = \[\[0,6\],\[1,9\],\[2,3\]\]

**Output:** 2

**Explanation:**

| i | `[indi, vali]` | Operation | Updated `nums` | Any good Subsequence |
| --- | --- | --- | --- | --- |
| 0 | `[0, 6]` | Update `nums[0]` to `6` | `[6, 5, 7, 8]` | No, as no subsequence has GCD exactly `p = 3` |
| 1 | `[1, 9]` | Update `nums[1]` to `9` | `[6, 9, 7, 8]` | Yes, subsequence `[6, 9]` has GCD exactly `p = 3` |
| 2 | `[2, 3]` | Update `nums[2]` to `3` | `[6, 9, 3, 8]` | Yes, subsequence `[6, 9, 3]` has GCD exactly `p = 3` |

Thus, the answer is 2.

**Example 3:**

**Input:** nums = \[5,7,9\], p = 2, queries = \[\[1,4\],\[2,8\]\]

**Output:** 0

**Explanation:**

| i | `[indi, vali]` | Operation | Updated `nums` | Any good Subsequence |
| --- | --- | --- | --- | --- |
| 0 | `[1, 4]` | Update `nums[1]` to `4` | `[5, 4, 9]` | No, as no subsequence has GCD exactly `p = 2` |
| 1 | `[2, 8]` | Update `nums[2]` to `8` | `[5, 4, 8]` | No, as no subsequence has GCD exactly `p = 2` |

Thus, the answer is 0.

**Constraints:**

- `2 <= n == nums.length <= 5 * 104`
- `1 <= nums[i] <= 5 * 104`
- `1 <= queries.length <= 5 * 104`
- `queries[i] = [indi, vali]`
- `1 <= vali, p <= 5 * 104`
- `0 <= indi <= n - 1`

## Hints

- Reduce the problem to only elements divisible by `p`. Scale them down by `/p` and reason about primes on the reduced array.
- A subsequence has GCD = `p` exactly when, after division, the chosen elements do not all share any common prime factor.
- Track, for each prime factor, how many active indices contain it. If any prime covers all active elements, the answer is false.
- Check that there is an index whose prime factors do not cover all active elements (so a subsequence of length < `n` can have GCD = `p`).

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countGoodSubseq(self, nums: list[int], p: int, queries: list[list[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countGoodSubseq(vector<int>& nums, int p, vector<vector<int>>& queries) {
        
    }
};
```
