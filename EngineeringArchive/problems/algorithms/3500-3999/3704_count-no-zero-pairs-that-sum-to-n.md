---
id: "3704"
slug: "count-no-zero-pairs-that-sum-to-n"
difficulty: "Hard"
category: "Algorithms"
tags: ["math","dynamic-programming"]
ac_rate: 34.83282674772037
likes: 5
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-no-zero-pairs-that-sum-to-n/"
leetcode_com_url: "https://leetcode.com/problems/count-no-zero-pairs-that-sum-to-n/"
---

# 3704. 统计和为 N 的无零数对 / Count No-Zero Pairs That Sum to N

## 中文题目

一个 **无零** 整数是一个十进制表示中 **不包含数字** 0 的 **正** 整数。

给定一个整数 `n`，计算满足以下条件的数对 `(a, b)` 的数量：

- `a` 和 `b` 都是 **无零** 整数。
- `a + b = n`

返回一个整数，表示此类数对的数量。

**示例 1:**

**输入:** n = 2

**输出:** 1

**解释:**

唯一的数对是 `(1, 1)`。

**示例 2:**

**输入:** n = 3

**输出:** 2

**解释:**

数对有 `(1, 2)` 和 `(2, 1)`。

**示例 3:**

**输入:** n = 11

**输出:** 8

**解释:**

数对有 `(2, 9)`、`(3, 8)`、`(4, 7)`、`(5, 6)`、`(6, 5)`、`(7, 4)`、`(8, 3)` 和 `(9, 2)`。请注意，`(1, 10)` 和 `(10, 1)` 不满足条件，因为 10 在其十进制表示中包含 0。

**提示:**

- `2 <= n <= 1015`

## English Statement

A **no-zero** integer is a **positive** integer that **does not contain the digit** 0 in its decimal representation.

Given an integer `n`, count the number of pairs `(a, b)` where:

- `a` and `b` are **no-zero** integers.
- `a + b = n`

Return an integer denoting the number of such pairs.

**Example 1:**

**Input:** n = 2

**Output:** 1

**Explanation:**

The only pair is `(1, 1)`.

**Example 2:**

**Input:** n = 3

**Output:** 2

**Explanation:**

The pairs are `(1, 2)` and `(2, 1)`.

**Example 3:**

**Input:** n = 11

**Output:** 8

**Explanation:**

The pairs are `(2, 9)`, `(3, 8)`, `(4, 7)`, `(5, 6)`, `(6, 5)`, `(7, 4)`, `(8, 3)`, and `(9, 2)`. Note that `(1, 10)` and `(10, 1)` do not satisfy the conditions because 10 contains 0 in its decimal representation.

**Constraints:**

- `2 <= n <= 1015`

## Hints

- Use digit DP over the decimal representation of `n`.
- At each digit, track whether a carry is present and whether `a` or `b` has used a zero so far.
- Transition by choosing digits for `a` and `b` that add up (with carry) to the current digit of `n`.
- Subtract the cases where either number ends up being zero-containing when `n` itself is no-zero.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countNoZeroPairs(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long countNoZeroPairs(long long n) {
        
    }
};
```
