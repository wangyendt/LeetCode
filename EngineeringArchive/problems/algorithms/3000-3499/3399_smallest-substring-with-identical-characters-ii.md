---
id: "3399"
slug: "smallest-substring-with-identical-characters-ii"
difficulty: "Hard"
category: "Algorithms"
tags: ["string","binary-search"]
ac_rate: 46.8236277514628
likes: 7
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/smallest-substring-with-identical-characters-ii/"
leetcode_com_url: "https://leetcode.com/problems/smallest-substring-with-identical-characters-ii/"
---

# 3399. 字符相同的最短子字符串 II / Smallest Substring With Identical Characters II

## 中文题目

给你一个长度为 `n` 的二进制字符串 `s` 和一个整数 `numOps`。

你可以对 `s` 执行以下操作，**最多** `numOps` 次：

- 选择任意下标 `i`（其中 `0 <= i < n`），并 **翻转** `s[i]`，即如果 `s[i] == '1'`，则将 `s[i]` 改为 `'0'`，反之亦然。

你需要 **最小化** `s` 的最长 **相同 子字符串** 的长度，**相同子字符串**是指子字符串中的所有字符都相同。

返回执行所有操作后可获得的 **最小** 长度。

**示例 1：**

**输入:** s = "000001", numOps = 1

**输出:** 2

**解释:**

将 `s[2]` 改为 `'1'`，`s` 变为 `"001001"`。最长的所有字符相同的子串为 `s[0..1]` 和 `s[3..4]`。

**示例 2：**

**输入:** s = "0000", numOps = 2

**输出:** 1

**解释:**

将 `s[0]` 和 `s[2]` 改为 `'1'`，`s` 变为 `"1010"`。

**示例 3：**

**输入:** s = "0101", numOps = 0

**输出:** 1

**提示：**

- `1 <= n == s.length <= 105`
- `s` 仅由 `'0'` 和 `'1'` 组成。
- `0 <= numOps <= n`

## English Statement

You are given a binary string `s` of length `n` and an integer `numOps`.

You are allowed to perform the following operation on `s` **at most** `numOps` times:

- Select any index `i` (where `0 <= i < n`) and **flip** `s[i]`. If `s[i] == '1'`, change `s[i]` to `'0'` and vice versa.

You need to **minimize** the length of the **longest** substring of `s` such that all the characters in the substring are **identical**.

Return the **minimum** length after the operations.

**Example 1:**

**Input:** s = "000001", numOps = 1

**Output:** 2

**Explanation:**

By changing `s[2]` to `'1'`, `s` becomes `"001001"`. The longest substrings with identical characters are `s[0..1]` and `s[3..4]`.

**Example 2:**

**Input:** s = "0000", numOps = 2

**Output:** 1

**Explanation:**

By changing `s[0]` and `s[2]` to `'1'`, `s` becomes `"1010"`.

**Example 3:**

**Input:** s = "0101", numOps = 0

**Output:** 1

**Constraints:**

- `1 <= n == s.length <= 105`
- `s` consists only of `'0'` and `'1'`.
- `0 <= numOps <= n`

## Hints

- Binary search for the answer.
- Group the same digits by size of `(mid + 1)` and ignore any remainder. Flip one in each group (the last one).
- For the last group, we can flip the 2nd last one.
- What if the answer was 1?

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minLength(self, s: str, numOps: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minLength(string s, int numOps) {
        
    }
};
```
