---
id: "3007"
slug: "maximum-number-that-sum-of-the-prices-is-less-than-or-equal-to-k"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","math","binary-search","dynamic-programming"]
ac_rate: 50.61182987973774
likes: 65
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-number-that-sum-of-the-prices-is-less-than-or-equal-to-k/"
leetcode_com_url: "https://leetcode.com/problems/maximum-number-that-sum-of-the-prices-is-less-than-or-equal-to-k/"
---

# 3007. 价值和小于等于 K 的最大数字 / Maximum Number That Sum of the Prices Is Less Than or Equal to K

## 中文题目

给你一个整数 `k` 和一个整数 `x` 。整数 `num` 的价值是它的二进制表示中在 `x`，`2x`，`3x` 等位置处 **设置位** 的数目（从最低有效位开始）。下面的表格包含了如何计算价值的例子。

| x | num | Binary Representation | Price |
| --- | --- | --- | --- |
| 1 | 13 | 00000**1****1**0**1** | 3 |
| 2 | 13 | 00000**1**101 | 1 |
| 2 | 233 | 0**1**1**1**0**1**001 | 3 |
| 3 | 13 | 000001**1**01 | 1 |
| 3 | 362 | **1**01**1**01010 | 2 |

`num` 的 **累加价值** 是从 `1` 到 `num` 的数字的 **总** 价值。如果 `num` 的累加价值小于或等于 `k` 则被认为是 **廉价** 的。

请你返回 **最大** 的廉价数字。

**示例 1：**

```
输入：k = 9, x = 1
输出：6
解释：由下表所示，6 是最大的廉价数字。
```

| x | num | Binary Representation | Price | Accumulated Price |
| --- | --- | --- | --- | --- |
| 1 | 1 | 00**1** | 1 | 1 |
| 1 | 2 | 0**1**0 | 1 | 2 |
| 1 | 3 | 0**1****1** | 2 | 4 |
| 1 | 4 | **1**00 | 1 | 5 |
| 1 | 5 | **1**0**1** | 2 | 7 |
| 1 | 6 | **1****1**0 | 2 | 9 |
| 1 | 7 | **1****1****1** | 3 | 12 |

**示例 2：**

```
输入：k = 7, x = 2
输出：9
解释：由下表所示，9 是最大的廉价数字。
```

| x | num | Binary Representation | Price | Accumulated Price |
| --- | --- | --- | --- | --- |
| 2 | 1 | 0001 | 0 | 0 |
| 2 | 2 | 00**1**0 | 1 | 1 |
| 2 | 3 | 00**1**1 | 1 | 2 |
| 2 | 4 | 0100 | 0 | 2 |
| 2 | 5 | 0101 | 0 | 2 |
| 2 | 6 | 01**1**0 | 1 | 3 |
| 2 | 7 | 01**1**1 | 1 | 4 |
| 2 | 8 | **1**000 | 1 | 5 |
| 2 | 9 | **1**001 | 1 | 6 |
| 2 | 10 | **1**0**1**0 | 2 | 8 |

**提示：**

- `1 <= k <= 1015`
- `1 <= x <= 8`

## English Statement

You are given an integer `k` and an integer `x`. The price of a number `num` is calculated by the count of set bits at positions `x`, `2x`, `3x`, etc., in its binary representation, starting from the least significant bit. The following table contains examples of how price is calculated.

| x | num | Binary Representation | Price |
| --- | --- | --- | --- |
| 1 | 13 | 00000**1****1**0**1** | 3 |
| 2 | 13 | 00000**1**101 | 1 |
| 2 | 233 | 0**1**1**1**0**1**001 | 3 |
| 3 | 13 | 000001**1**01 | 1 |
| 3 | 362 | **1**01**1**01010 | 2 |

The **accumulated price** of `num` is the **total** price of numbers from `1` to `num`. `num` is considered **cheap** if its accumulated price is less than or equal to `k`.

Return the **greatest** cheap number.

**Example 1:**

**Input:** k = 9, x = 1

**Output:** 6

**Explanation:**

As shown in the table below, `6` is the greatest cheap number.

| x | num | Binary Representation | Price | Accumulated Price |
| --- | --- | --- | --- | --- |
| 1 | 1 | 00**1** | 1 | 1 |
| 1 | 2 | 0**1**0 | 1 | 2 |
| 1 | 3 | 0**1****1** | 2 | 4 |
| 1 | 4 | **1**00 | 1 | 5 |
| 1 | 5 | **1**0**1** | 2 | 7 |
| 1 | 6 | **1****1**0 | 2 | 9 |
| 1 | 7 | **1****1****1** | 3 | 12 |

**Example 2:**

**Input:** k = 7, x = 2

**Output:** 9

**Explanation:**

As shown in the table below, `9` is the greatest cheap number.

| x | num | Binary Representation | Price | Accumulated Price |
| --- | --- | --- | --- | --- |
| 2 | 1 | 0001 | 0 | 0 |
| 2 | 2 | 00**1**0 | 1 | 1 |
| 2 | 3 | 00**1**1 | 1 | 2 |
| 2 | 4 | 0100 | 0 | 2 |
| 2 | 5 | 0101 | 0 | 2 |
| 2 | 6 | 01**1**0 | 1 | 3 |
| 2 | 7 | 01**1**1 | 1 | 4 |
| 2 | 8 | **1**000 | 1 | 5 |
| 2 | 9 | **1**001 | 1 | 6 |
| 2 | 10 | **1**0**1**0 | 2 | 8 |

**Constraints:**

- `1 <= k <= 1015`
- `1 <= x <= 8`

## Hints

- Binary search the answer.
- In each step of the binary search you should calculate the number of the set bits in the `ith` position. Then calculate the sum of them.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def findMaximumNumber(self, k: int, x: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long findMaximumNumber(long long k, int x) {
        
    }
};
```
