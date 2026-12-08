---
id: "4104"
slug: "count-valid-substrings-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["hash-table","string","enumeration"]
ac_rate: 57.73381294964029
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-valid-substrings-ii/"
leetcode_com_url: "https://leetcode.com/problems/count-valid-substrings-ii/"
---

# 4104. 统计有效子字符串 II / Count Valid Substrings II

## 中文题目

给你一个仅由字符 `'a'`、`'b'` 和 `'c'` 组成的字符串 `s`。

如果一个字符串不包含 `"abc"` 作为 **子序列** ，那么它被称为 **有效的** 。

返回 `s` 中 **有效子串** 的数量。起始或结束下标不同的子串分别计数。

**示例 1：**

**输入：** s = "abac"

**输出：** 9

**解释：**

以下子串不包含 `"abc"` 作为子序列：

- `s[0..0] = "a"`
- `s[0..1] = "ab"`
- `s[0..2] = "aba"`
- `s[1..1] = "b"`
- `s[1..2] = "ba"`
- `s[1..3] = "bac"`
- `s[2..2] = "a"`
- `s[2..3] = "ac"`
- `s[3..3] = "c"`

因此，答案是 9。

**示例 2：**

**输入：** s = "abc"

**输出：** 5

**解释：**

以下子串不包含 `"abc"` 作为子序列：

- `s[0..0] = "a"`
- `s[0..1] = "ab"`
- `s[1..1] = "b"`
- `s[1..2] = "bc"`
- `s[2..2] = "c"`

因此，答案是 5。

**示例 3：**

**输入：** s = "ac"

**输出：** 3

**解释：**

`s` 中的所有子串都不包含 `"abc"`​​​​​​​ 作为子序列。因此，答案是 3。

**提示：**

- `1 <= s.length <= 105`​​​​​​​
- `s` 仅由字符 `'a'`、`'b'` 和 `'c'` 组成。

## English Statement

You are given a string `s` consisting only of the characters `'a'`, `'b'`, and `'c'`.

A string is called **valid** if it does not contain `"abc"` as a **subsequence**.

Return the number of **valid substrings** in `s`. Substrings with different starting or ending indices are counted separately.

**Example 1:**

**Input:** s = "abac"

**Output:** 9

**Explanation:**

The following substrings don't contain `"abc"`​​​​​​​ as a subsequence:

- `s[0..0] = "a"`
- `s[0..1] = "ab"`
- `s[0..2] = "aba"`
- `s[1..1] = "b"`
- `s[1..2] = "ba"`
- `s[1..3] = "bac"`
- `s[2..2] = "a"`
- `s[2..3] = "ac"`
- `s[3..3] = "c"`

Thus, the answer is 9.

**Example 2:**

**Input:** s = "abc"

**Output:** 5

**Explanation:**

The following substrings don't contain `"abc"`​​​​​​​ as a subsequence:

- `s[0..0] = "a"`
- `s[0..1] = "ab"`
- `s[1..1] = "b"`
- `s[1..2] = "bc"`
- `s[2..2] = "c"`​​​​​​​

Thus, the answer is 5.

**Example 3:**

**Input:** s = "ac"

**Output:** 3

**Explanation:**

All substrings in `s` don't contain `"abc"`​​​​​​​ as a subsequence. Thus, the answer is 3.

**Constraints:**

- `1 <= s.length <= 105`​​​​​​​
- `s` only consists of `'a'`, `'b'`, and `'c'` characters.

## Hints

- For each ending index `r`, find the largest starting position `p` of any `"abc"` subsequence entirely within `s[0..r]`. A substring ending at `r` is valid exactly when it starts after `p`.
- Scan from left to right and track the latest `'a'`. When you encounter `'b'`, that latest `'a'` gives the largest possible starting index of an `"ab"` subsequence ending there.
- Maintain the largest starting index of any `"ab"` subsequence seen so far. On each `'c'`, use it to update the largest starting index of an `"abc"` subsequence.
- Initialize missing starting indices to -1. At every ending index `r`, add `r - p` to the answer, where `p` is the largest starting index of an `"abc"` subsequence seen so far. Use a 64-bit total.

## Similar Questions

- [统计有效子字符串 I](https://leetcode.cn/problems/count-valid-substrings-i/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def countValidSubstrings(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long countValidSubstrings(string s) {
        
    }
};
```
