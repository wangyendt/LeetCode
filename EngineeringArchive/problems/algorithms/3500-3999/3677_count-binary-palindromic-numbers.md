---
id: "3677"
slug: "count-binary-palindromic-numbers"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","math"]
ac_rate: 31.762256293772477
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-binary-palindromic-numbers/"
leetcode_com_url: "https://leetcode.com/problems/count-binary-palindromic-numbers/"
---

# 3677. 统计二进制回文数字的数目 / Count Binary Palindromic Numbers

## 中文题目

给你一个 **非负** 整数 `n`。

如果一个 **非负** 整数的二进制表示（不含前导零）正着读和倒着读都一样，则称该数为 **二进制回文数**。

返回满足 `0 <= k <= n` 且 `k` 的二进制表示是回文数的整数 `k` 的数量。

**注意：** 数字 0 被认为是二进制回文数，其表示为 `"0"`。

**示例 1:**

**输入:** n = 9

**输出:** 6

**解释:**

在范围 `[0, 9]` 内，二进制表示为回文数的整数 `k` 有：

- `0 → "0"`
- `1 → "1"`
- `3 → "11"`
- `5 → "101"`
- `7 → "111"`
- `9 → "1001"`

`[0, 9]` 中的所有其他值的二进制形式都不是回文。因此，计数为 6。

**示例 2:**

**输入:** n = 0

**输出:** 1

**解释:**

由于 `"0"` 是一个回文数，所以计数为 1。

**提示:**

- `0 <= n <= 1015`

## English Statement

You are given a **non-negative** integer `n`.

A **non-negative** integer is called **binary-palindromic** if its binary representation (written without leading zeros) reads the same forward and backward.

Return the number of integers `k` such that `0 <= k <= n` and the binary representation of `k` is a palindrome.

**Note:** The number 0 is considered binary-palindromic, and its representation is `"0"`.

**Example 1:**

**Input:** n = 9

**Output:** 6

**Explanation:**

The integers `k` in the range `[0, 9]` whose binary representations are palindromes are:

- `0 → "0"`
- `1 → "1"`
- `3 → "11"`
- `5 → "101"`
- `7 → "111"`
- `9 → "1001"`

All other values in `[0, 9]` have non-palindromic binary forms. Therefore, the count is 6.

**Example 2:**

**Input:** n = 0

**Output:** 1

**Explanation:**

Since `"0"` is a palindrome, the count is 1.

**Constraints:**

- `0 <= n <= 1015`

## Hints

- Try to think in terms of binary string length rather than brute forcing all numbers `<= n`.
- How many binary palindromes exist for a given length `L`? (only the first half determines the whole number.)
- You can pre-count all palindromes of `length < len(n)` directly using powers of 2.
- For palindromes of `length = len(n)`, extract the prefix of `n`, mirror it, and check if it exceeds `n`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countBinaryPalindromes(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countBinaryPalindromes(long long n) {
        
    }
};
```
