---
id: "3722"
slug: "lexicographically-smallest-string-after-reverse"
difficulty: "Medium"
category: "Algorithms"
tags: ["two-pointers","binary-search","enumeration"]
ac_rate: 60.11014948859166
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/lexicographically-smallest-string-after-reverse/"
leetcode_com_url: "https://leetcode.com/problems/lexicographically-smallest-string-after-reverse/"
---

# 3722. 反转后字典序最小的字符串 / Lexicographically Smallest String After Reverse

## 中文题目

给你一个由小写英文字母组成的、长度为 `n` 的字符串 `s`。

你 必须执行 **恰好** 一次操作：选择一个整数 `k`，满足 `1 <= k <= n`，然后执行以下两个选项之一：

- 反转 `s` 的 **前** `k` 个字符，或
- 反转 `s` 的 **后** `k` 个字符。

返回在 **恰好** 执行一次此类操作后可以获得的 **字典序最小** 的字符串。

如果字符串 `a` 和字符串 `b` 在第一个不同的位置上，`a` 中的字母在字母表中比 `b` 中对应的字母出现得更早，则称字符串 `a` **字典序小于** 字符串 `b`。如果前 `min(a.length, b.length)` 个字符都相同，则较短的字符串字典序较小。

**示例 1:**

**输入:** s = "dcab"

**输出:** "acdb"

**解释:**

- 选择 `k = 3`，反转前 3 个字符。
- 将 `"dca"` 反转为 `"acd"`，得到的字符串 `s = "acdb"`，这是可获得的字典序最小的字符串。

**示例 2:**

**输入:** s = "abba"

**输出:** "aabb"

**解释:**

- 选择 `k = 3`，反转后 3 个字符。
- 将 `"bba"` 反转为 `"abb"`，得到的字符串是 `"aabb"`，这是可获得的字典序最小的字符串。

**示例 3:**

**输入:** s = "zxy"

**输出:** "xzy"

**解释:**

- 选择 `k = 2`，反转前 2 个字符。
- 将 `"zx"` 反转为 `"xz"`，得到的字符串是 `"xzy"`，这是可获得的字典序最小的字符串。

**提示:**

- `1 <= n == s.length <= 1000`
- `s` 由小写英文字母组成。

## English Statement

You are given a string `s` of length `n` consisting of lowercase English letters.

You must perform **exactly** one operation by choosing any integer `k` such that `1 <= k <= n` and either:

- reverse the **first** `k` characters of `s`, or
- reverse the **last** `k` characters of `s`.

Return the **lexicographically smallest** string that can be obtained after **exactly** one such operation.

**Example 1:**

**Input:** s = "dcab"

**Output:** "acdb"

**Explanation:**

- Choose `k = 3`, reverse the first 3 characters.
- Reverse `"dca"` to `"acd"`, resulting string `s = "acdb"`, which is the lexicographically smallest string achievable.

**Example 2:**

**Input:** s = "abba"

**Output:** "aabb"

**Explanation:**

- Choose `k = 3`, reverse the last 3 characters.
- Reverse `"bba"` to `"abb"`, so the resulting string is `"aabb"`, which is the lexicographically smallest string achievable.

**Example 3:**

**Input:** s = "zxy"

**Output:** "xzy"

**Explanation:**

- Choose `k = 2`, reverse the first 2 characters.
- Reverse `"zx"` to `"xz"`, so the resulting string is `"xzy"`, which is the lexicographically smallest string achievable.

**Constraints:**

- `1 <= n == s.length <= 1000`
- `s` consists of lowercase English letters.

## Hints

- Use bruteforce

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def lexSmallest(self, s: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string lexSmallest(string s) {
        
    }
};
```
