---
id: "3855"
slug: "sum-of-k-digit-numbers-in-a-range"
difficulty: "Hard"
category: "Algorithms"
tags: ["math","divide-and-conquer","combinatorics","number-theory"]
ac_rate: 52.12298682284041
likes: 5
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/sum-of-k-digit-numbers-in-a-range/"
leetcode_com_url: "https://leetcode.com/problems/sum-of-k-digit-numbers-in-a-range/"
---

# 3855. 给定范围内 K 位数字之和 / Sum of K-Digit Numbers in a Range

## 中文题目

给你三个整数 `l`、`r` 和 `k`。

考虑所有由 **恰好** `k` 位数字组成的整数里，每一位数字都是从整数范围 `[l, r]`（闭区间）中独立选择的。如果该范围内包含 0，则允许出现前导零。

返回一个整数，代表 **所有此类数字之和**。由于答案可能很大，请将其对 `109 + 7` **取模** 后返回。

**示例 1：**

**输入：** l = 1, r = 2, k = 2

**输出：** 66

**解释：**

- 使用范围 `[1, 2]` 内的 `k = 2` 位数字形成的所有数字为 `11, 12, 21, 22`。
- 总和为 `11 + 12 + 21 + 22 = 66`。

**示例 2：**

**输入：** l = 0, r = 1, k = 3

**输出：** 444

**解释：**

- 使用范围 `[0, 1]` 内的 `k = 3` 位数字形成的所有数字为 `000, 001, 010, 011, 100, 101, 110, 111`。
- 这些去掉前导零后的数字为 `0, 1, 10, 11, 100, 101, 110, 111`。
- 总和为 444。

**示例 3：**

**输入：** l = 5, r = 5, k = 10

**输出：** 555555520

**解释：**

- 5555555555 是唯一一个由范围 `[5, 5]` 内 `k = 10` 位数字组成的有效数字。
- 总和为 `5555555555 % (109 + 7) = 555555520`。

**提示：**

- `0 <= l <= r <= 9`
- `1 <= k <= 109`

## English Statement

You are given three integers `l`, `r`, and `k`.

Consider all possible integers consisting of **exactly** `k` digits, where each digit is chosen independently from the integer range `[l, r]` (inclusive). If 0 is included in the range, leading zeros are allowed.

Return an integer representing the **sum of all such numbers.**​​​​​​​ Since the answer may be very large, return it **modulo** `109 + 7`.

**Example 1:**

**Input:** l = 1, r = 2, k = 2

**Output:** 66

**Explanation:**

- All numbers formed using `k = 2` digits in the range `[1, 2]` are `11, 12, 21, 22`.
- The total sum is `11 + 12 + 21 + 22 = 66`.

**Example 2:**

**Input:** l = 0, r = 1, k = 3

**Output:** 444

**Explanation:**

- All numbers formed using `k = 3` digits in the range `[0, 1]` are `000, 001, 010, 011, 100, 101, 110, 111`​​​​​​​.
- These numbers without leading zeros are `0, 1, 10, 11, 100, 101, 110, 111`.
- The total sum is 444.

**Example 3:**

**Input:** l = 5, r = 5, k = 10

**Output:** 555555520

**Explanation:**​​​​​​​

- 5555555555 is the only valid number consisting of `k = 10` digits in the range `[5, 5]`.
- The total sum is `5555555555 % (109 + 7) = 555555520`.

**Constraints:**

- `0 <= l <= r <= 9`
- `1 <= k <= 109`

## Hints

- Use combinatorics.
- For some position `p` among the `k` digits, the sum is `10^p * (l + (l+1) + ... + r) * (r - l + 1)^(k-1)`.
- Summing `p` over `[0, k-1]` gives `(l + (l+1) + ... + r) * (r - l + 1)^(k-1) * (10^k - 1) / 9`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def sumOfNumbers(self, l: int, r: int, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int sumOfNumbers(int l, int r, int k) {
        
    }
};
```
