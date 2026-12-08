---
id: "3671"
slug: "sum-of-beautiful-subsequences"
difficulty: "Hard"
category: "Algorithms"
tags: ["binary-indexed-tree","array","math","number-theory"]
ac_rate: 43.27304808116453
likes: 6
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/sum-of-beautiful-subsequences/"
leetcode_com_url: "https://leetcode.com/problems/sum-of-beautiful-subsequences/"
---

# 3671. 子序列美丽值求和 / Sum of Beautiful Subsequences

## 中文题目

给你一个长度为 `n` 的整数数组 `nums`。

对于每个 **正整数** `g`，定义 `g` 的 **美丽值** 为 `g` 与 `nums` 中符合要求的子序列数量的乘积，子序列需要 **严格递增** 且最大公约数（GCD）恰好为 `g` 。

请返回所有正整数 `g` 的 **美丽值** 之和。

由于答案可能非常大，请返回结果对 `109 + 7` 取模后的值。

**子序列** 是一个 **非空** 数组，可以通过从另一个数组中删除某些元素（或不删除任何元素）而保持剩余元素顺序不变得到。

**示例 1：**

**输入：**nums = \[1,2,3\]

**输出：**10

**解释：**

所有严格递增子序列及其 GCD 如下：

| 子序列 | GCD |
| --- | --- |
| \[1\] | 1 |
| \[2\] | 2 |
| \[3\] | 3 |
| \[1,2\] | 1 |
| \[1,3\] | 1 |
| \[2,3\] | 1 |
| \[1,2,3\] | 1 |

计算每个 GCD 的美丽值：

| GCD | 子序列数量 | 美丽值 (GCD × 数量) |
| --- | --- | --- |
| 1 | 5 | 1 × 5 = 5 |
| 2 | 1 | 2 × 1 = 2 |
| 3 | 1 | 3 × 1 = 3 |

美丽值总和为 `5 + 2 + 3 = 10`。

**示例 2：**

**输入：**nums = \[4,6\]

**输出：**12

**解释：**

所有严格递增子序列及其 GCD 如下：

| 子序列 | GCD |
| --- | --- |
| \[4\] | 4 |
| \[6\] | 6 |
| \[4,6\] | 2 |

计算每个 GCD 的美丽值：

| GCD | 子序列数量 | 美丽值 (GCD × 数量) |
| --- | --- | --- |
| 2 | 1 | 2 × 1 = 2 |
| 4 | 1 | 4 × 1 = 4 |
| 6 | 1 | 6 × 1 = 6 |

美丽值总和为 `2 + 4 + 6 = 12`。

**提示：**

- `1 <= n == nums.length <= 104`
- `1 <= nums[i] <= 7 × 104`

## English Statement

You are given an integer array `nums` of length `n`.

For every **positive** integer `g`, we define the **beauty** of `g` as the **product** of `g` and the number of **strictly increasing** **subsequences** of `nums` whose greatest common divisor (GCD) is exactly `g`.

Return the **sum** of **beauty** values for all positive integers `g`.

Since the answer could be very large, return it modulo `109 + 7`.

**Example 1:**

**Input:** nums = \[1,2,3\]

**Output:** 10

**Explanation:**

All strictly increasing subsequences and their GCDs are:

| Subsequence | GCD |
| --- | --- |
| \[1\] | 1 |
| \[2\] | 2 |
| \[3\] | 3 |
| \[1,2\] | 1 |
| \[1,3\] | 1 |
| \[2,3\] | 1 |
| \[1,2,3\] | 1 |

Calculating beauty for each GCD:

| GCD | Count of subsequences | Beauty (GCD × Count) |
| --- | --- | --- |
| 1 | 5 | 1 × 5 = 5 |
| 2 | 1 | 2 × 1 = 2 |
| 3 | 1 | 3 × 1 = 3 |

Total beauty is `5 + 2 + 3 = 10`.

**Example 2:**

**Input:** nums = \[4,6\]

**Output:** 12

**Explanation:**

All strictly increasing subsequences and their GCDs are:

| Subsequence | GCD |
| --- | --- |
| \[4\] | 4 |
| \[6\] | 6 |
| \[4,6\] | 2 |

Calculating beauty for each GCD:

| GCD | Count of subsequences | Beauty (GCD × Count) |
| --- | --- | --- |
| 2 | 1 | 2 × 1 = 2 |
| 4 | 1 | 4 × 1 = 4 |
| 6 | 1 | 6 × 1 = 6 |

Total beauty is `2 + 4 + 6 = 12`.

**Constraints:**

- `1 <= n == nums.length <= 104`
- `1 <= nums[i] <= 7 * 104`

## Hints

- Fix a candidate GCD `g` and keep, in the original order, only those array elements divisible by `g`; scale them down to `x / g` so any increasing subsequence here corresponds to a subsequence whose elements are all multiples of `g`.
- Count strictly increasing subsequences of that scaled list by assigning ranks (coordinate compression) and maintaining prefix sums of ways for smaller ranks (you may use a Fenwick tree).
- The count you get, call it `cnt_g`, includes subsequences whose GCD is `g` or any multiple of `g`; it is therefore an overcount for "exactly g".
- To get the number with GCD exactly `g`, process `g` from `max(nums)` down to `1` and subtract counts already assigned to multiples: `F[g] = cnt_g - sum{k=2g,3g,...}*F[k]` (do arithmetic mod `MOD`); descending order ensures multiples are known.
- The final answer is the sum of contributions `g * F[g]` for all `g`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def totalBeauty(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int totalBeauty(vector<int>& nums) {
        
    }
};
```
