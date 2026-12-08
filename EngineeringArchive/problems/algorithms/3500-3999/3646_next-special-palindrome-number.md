---
id: "3646"
slug: "next-special-palindrome-number"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","backtracking"]
ac_rate: 41.46919431279621
likes: 7
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/next-special-palindrome-number/"
leetcode_com_url: "https://leetcode.com/problems/next-special-palindrome-number/"
---

# 3646. 下一个特殊回文数 / Next Special Palindrome Number

## 中文题目

给你一个整数 `n`。

如果一个数满足以下条件，那么它被称为 **特殊数** ：

- 它是一个 **回文数** 。
- 数字中每个数字 `k` 出现 **恰好** `k` 次。

返回 **严格** 大于 `n` 的 **最小** 特殊数。

如果一个整数正向读和反向读都相同，则它是 **回文数** 。例如，`121` 是回文数，而 `123` 不是。

**示例 1:**

**输入:** n = 2

**输出:** 22

**解释:**

22 是大于 2 的最小特殊数，因为它是一个回文数，并且数字 2 恰好出现了 2 次。

**示例 2:**

**输入:** n = 33

**输出:** 212

**解释:**

212 是大于 33 的最小特殊数，因为它是一个回文数，并且数字 1 和 2 恰好分别出现了 1 次和 2 次。

**提示:**

- `0 <= n <= 1015`

## English Statement

You are given an integer `n`.

A number is called **special** if:

- It is a **palindrome**.
- Every digit `k` in the number appears **exactly** `k` times.

Return the **smallest** special number **strictly** greater than `n`.

**Example 1:**

**Input:** n = 2

**Output:** 22

**Explanation:**

22 is the smallest special number greater than 2, as it is a palindrome and the digit 2 appears exactly 2 times.

**Example 2:**

**Input:** n = 33

**Output:** 212

**Explanation:**

212 is the smallest special number greater than 33, as it is a palindrome and the digits 1 and 2 appear exactly 1 and 2 times respectively.

**Constraints:**

- `0 <= n <= 1015`

## Hints

- There are only a few special numbers; preprocess them.
- Use bitmasking to brute‑force all valid selections of digits `k` for the number.
- Generate all permutations of the first half of the digits, then mirror them to form the full palindrome.
- For each `n`, use binary search to find the smallest special number strictly greater than `n`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def specialPalindrome(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long specialPalindrome(long long n) {
        
    }
};
```
