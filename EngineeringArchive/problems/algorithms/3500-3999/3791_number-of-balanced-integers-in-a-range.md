---
id: "3791"
slug: "number-of-balanced-integers-in-a-range"
difficulty: "Hard"
category: "Algorithms"
tags: ["dynamic-programming"]
ac_rate: 50.02900232018561
likes: 5
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/number-of-balanced-integers-in-a-range/"
leetcode_com_url: "https://leetcode.com/problems/number-of-balanced-integers-in-a-range/"
---

# 3791. 给定范围内平衡整数的数目 / Number of Balanced Integers in a Range

## 中文题目

给你两个整数 `low` 和 `high`。

如果一个整数同时满足以下 **两个** 条件，则称其为 **平衡** 整数：

- 它 **至少** 包含两位数字。
- **偶数位置上的数字之和** 等于 **奇数位置上的数字之和**（最左边的数字位置为 1）。

返回一个整数，表示区间 `[low, high]`（包含两端）内平衡整数的数量。

**示例 1：**

**输入：** low = 1, high = 100

**输出：** 9

**解释：**

1 到 100 之间共有 9 个平衡数，分别是 11、22、33、44、55、66、77、88 和 99。

**示例 2：**

**输入：** low = 120, high = 129

**输出：** 1

**解释：**

只有 121 是平衡的，因为偶数位置与奇数位置上的数字之和都为 2。

**示例 3：**

**输入：** low = 1234, high = 1234

**输出：** 0

**解释：**

1234 不是平衡的，因为奇数位置上的数字之和 `(1 + 3 = 4)` 不等于偶数位置上的数字之和 `(2 + 4 = 6)`。

**提示：**

- `1 <= low <= high <= 1015`

## English Statement

You are given two integers `low` and `high`.

An integer is called **balanced** if it satisfies **both** of the following conditions:

- It contains **at least** two digits.
- The **sum of digits at even positions** is equal to the **sum of digits at odd positions** (the leftmost digit has position 1).

Return an integer representing the number of balanced integers in the range `[low, high]` (both inclusive).

**Example 1:**

**Input:** low = 1, high = 100

**Output:** 9

**Explanation:**

The 9 balanced numbers between 1 and 100 are 11, 22, 33, 44, 55, 66, 77, 88, and 99.

**Example 2:**

**Input:** low = 120, high = 129

**Output:** 1

**Explanation:**

Only 121 is balanced because the sum of digits at even and odd positions are both 2.

**Example 3:**

**Input:** low = 1234, high = 1234

**Output:** 0

**Explanation:**

1234 is not balanced because the sum of digits at odd positions `(1 + 3 = 4)` does not equal the sum at even positions `(2 + 4 = 6)`.

**Constraints:**

- `1 <= low <= high <= 1015`

## Hints

- Use digit dynamic programming.
- Let `f(x)` be the number of balanced integers in `[1, x]`; the answer is `f(high) - f(low - 1)`.
- Track the difference `sum(odd positions) - sum(even positions)` while building from the most significant digit, and require it to be zero at the end.
- Ignore leading zeros during transitions.
- Enforce the length constraint by counting only when at least two digits have been placed.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countBalanced(self, low: int, high: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long countBalanced(long long low, long long high) {
        
    }
};
```
