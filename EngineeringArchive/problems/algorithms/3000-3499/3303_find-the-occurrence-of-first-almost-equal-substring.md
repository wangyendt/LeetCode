---
id: "3303"
slug: "find-the-occurrence-of-first-almost-equal-substring"
difficulty: "Hard"
category: "Algorithms"
tags: ["string","string-matching","knuth-morris-pratt-algorithm"]
ac_rate: 34.16212534059945
likes: 12
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-occurrence-of-first-almost-equal-substring/"
leetcode_com_url: "https://leetcode.com/problems/find-the-occurrence-of-first-almost-equal-substring/"
---

# 3303. 第一个几乎相等子字符串的下标 / Find the Occurrence of First Almost Equal Substring

## 中文题目

给你两个字符串 `s` 和 `pattern` 。

如果一个字符串 `x` 修改 **至多** 一个字符会变成 `y` ，那么我们称它与 `y` **几乎相等** 。

请你返回 `s` 中下标 **最小** 的 子字符串 ，它与 `pattern` **几乎相等** 。如果不存在，返回 `-1` 。

**子字符串** 是字符串中的一个 **非空**、连续的字符序列。

**示例 1：**

**输入：**s = "abcdefg", pattern = "bcdffg"

**输出：**1

**解释：**

将子字符串 `s[1..6] == "bcdefg"` 中 `s[4]` 变为 `"f"` ，得到 `"bcdffg"` 。

**示例 2：**

**输入：**s = "ababbababa", pattern = "bacaba"

**输出：**4

**解释：**

将子字符串 `s[4..9] == "bababa"` 中 `s[6]` 变为 `"c"` ，得到 `"bacaba"` 。

**示例 3：**

**输入：**s = "abcd", pattern = "dba"

**输出：**-1

**示例 4：**

**输入：**s = "dde", pattern = "d"

**输出：**0

**提示：**

- `1 <= pattern.length < s.length <= 105`
- `s` 和 `pattern` 都只包含小写英文字母。

**进阶：**如果题目变为 **至多** `k` 个 **连续** 字符可以被修改，你可以想出解法吗？

## English Statement

You are given two strings `s` and `pattern`.

A string `x` is called **almost equal** to `y` if you can change **at most** one character in `x` to make it *identical* to `y`.

Return the **smallest** *starting index* of a substring in `s` that is **almost equal** to `pattern`. If no such index exists, return `-1`.

A **substring** is a contiguous **non-empty** sequence of characters within a string.

**Example 1:**

**Input:** s = "abcdefg", pattern = "bcdffg"

**Output:** 1

**Explanation:**

The substring `s[1..6] == "bcdefg"` can be converted to `"bcdffg"` by changing `s[4]` to `"f"`.

**Example 2:**

**Input:** s = "ababbababa", pattern = "bacaba"

**Output:** 4

**Explanation:**

The substring `s[4..9] == "bababa"` can be converted to `"bacaba"` by changing `s[6]` to `"c"`.

**Example 3:**

**Input:** s = "abcd", pattern = "dba"

**Output:** -1

**Example 4:**

**Input:** s = "dde", pattern = "d"

**Output:** 0

**Constraints:**

- `1 <= pattern.length < s.length <= 105`
- `s` and `pattern` consist only of lowercase English letters.

**Follow-up:** Could you solve the problem if **at most** `k` **consecutive** characters can be changed?

## Hints

- Let `dp1[i]` represent the maximum length of a substring of `s` starting at index `i` that is also a prefix of `pattern`.
- Let `dp2[i]` represent the maximum length of a substring of `s` ending at index `i` that is also a suffix of `pattern`.
- Consider a window of size `pattern.length`. If `dp1[i] + i == i + pattern.length - 1 - dp2[i + pattern.length - 1]`, what does this signify?

## Similar Questions

- [检查两个字符串是否几乎相等](https://leetcode.cn/problems/check-whether-two-strings-are-almost-equivalent/) (Easy)
- [统计近似相等数对 II](https://leetcode.cn/problems/count-almost-equal-pairs-ii/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def minStartingIndex(self, s: str, pattern: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minStartingIndex(string s, string pattern) {
        
    }
};
```
