---
id: "4073"
slug: "count-good-strings"
difficulty: "Hard"
category: "Algorithms"
tags: []
ac_rate: 60.933211344922235
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-good-strings/"
leetcode_com_url: "https://leetcode.com/problems/count-good-strings/"
---

# 4073. 统计好字符串数目 / Count Good Strings

## 中文题目

给你一个整数 `n`。

如果一个字符串仅由字符 `'a'` 和 `'b'` 组成，且满足以下条件之一，则该字符串被认为是 **好的** ：

- 它只包含 **一种** 字符，且其长度为 **奇数** 。
- 它可以写成 `s = s1 + s2` 的形式，其中 `s1` 和 `s2` 是 **非空的好** 字符串，且 `s1` 的最后一个字符与 `s2` 的第一个字符不同。

返回长度为 `n` 的 **好的** 字符串的数量，模 `109 + 7`。

这里，`+` 表示字符串拼接。

**示例 1：**

**输入：** n = 4

**输出：** 6

**解释：**

- 好的字符串有 `"aaab"`、`"abbb"`、`"baaa"`、`"bbba"`、`"abab"` 和 `"baba"`。
- 例如，`"aaab" = "aaa" + "b"`。这两个部分都是好的，因为每个部分都只包含一种字符且长度为奇数，并且它们在边界处的字符不同。
- 同样地，`"ab" = "a" + "b"` 是好的，所以 `"abab" = "ab" + "ab"` 也是好的，因为它们的边界字符不同。
- 因此，答案为 6。

**示例 2：**

**输入：** n = 3

**输出：** 4

**解释：**

好的字符串有 `"aaa"`、`"bbb"`、`"aba"` 和 `"bab"`。因此，答案为 4。

**示例 3：**

**输入：** n = 2

**输出：** 2

**解释：**

好的字符串有 `"ab"` 和 `"ba"`。因此，答案为 2。

**提示：**

- `1 <= n <= 1015`

## English Statement

You are given an integer `n`.

A string is considered **good** if it consists only of the characters `'a'` and `'b'`, and one of the following holds:

- It contains exactly one **distinct** character, and its length is **odd**.
- It can be written as `s = s1 + s2`, where `s1` and `s2` are **non-empty good** strings, and the last character of `s1` is different from the first character of `s2`.

Return the number of **good** strings of length `n`, modulo `109 + 7`.

Here, `+` denotes string concatenation.

**Example 1:**

**Input:** n = 4

**Output:** 6

**Explanation:**

- The good strings are `"aaab"`, `"abbb"`, `"baaa"`, `"bbba"`, `"abab"`, and `"baba"`.
- For example, `"aaab" = "aaa" + "b"`. Both parts are good because each contains one distinct character and has odd length, and their characters at the boundary are different.
- Also, `"ab" = "a" + "b"` is good, so `"abab" = "ab" + "ab"` is good because the boundary characters are different.
- Thus, the answer is 6.

**Example 2:**

**Input:** n = 3

**Output:** 4

**Explanation:**

The good strings are `"aaa"`, `"bbb"`, `"aba"`, and `"bab"`. Thus, the answer is 4.

**Example 3:**

**Input:** n = 2

**Output:** 2

**Explanation:**

The good strings are `"ab"` and `"ba"`. Thus, the answer is 2.

**Constraints:**

- `1 <= n <= 1015`

## Hints

- **1a (Fast Doubling)**: A string is good exactly when every maximal run of identical characters has odd length.
- **1b (Fast Doubling)**: Counting ordered sequences of odd run lengths gives the Fibonacci numbers. Account for the two choices of the first character, then compute the required Fibonacci number using fast doubling.
- **2a (Matrix Exponentiation)**: Let `f[n]` count ordered sequences of positive odd integers summing to `n`. Show that `f[1] = f[2] = 1` and `f[n] = f[n - 1] + f[n - 2]` for `n >= 3`.
- **2b (Matrix Exponentiation)**: Represent this recurrence with a two-state transition matrix and use binary exponentiation. Multiply the result by the number of choices for the first character.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countGoodStrings(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countGoodStrings(long long n) {
        
    }
};
```
