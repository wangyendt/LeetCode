---
id: "3458"
slug: "select-k-disjoint-special-substrings"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","hash-table","string","dynamic-programming","sorting"]
ac_rate: 23.535204332840966
likes: 17
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/select-k-disjoint-special-substrings/"
leetcode_com_url: "https://leetcode.com/problems/select-k-disjoint-special-substrings/"
---

# 3458. 选择 K 个互不重叠的特殊子字符串 / Select K Disjoint Special Substrings

## 中文题目

给你一个长度为 `n` 的字符串 `s` 和一个整数 `k`，判断是否可以选择 `k` 个互不重叠的 **特殊子字符串** 。

**特殊子字符串** 是满足以下条件的子字符串：

- 子字符串中的任何字符都不应该出现在字符串其余部分中。
- 子字符串不能是整个字符串 `s`。

**注意：**所有 `k` 个子字符串必须是互不重叠的，即它们不能有任何重叠部分。

如果可以选择 `k` 个这样的互不重叠的特殊子字符串，则返回 `true`；否则返回 `false`。

**子字符串** 是字符串中的连续、**非空**字符序列。

**示例 1：**

**输入：** s = "abcdbaefab", k = 2

**输出：** true

**解释：**

- 我们可以选择两个互不重叠的特殊子字符串：`"cd"` 和 `"ef"`。
- `"cd"` 包含字符 `'c'` 和 `'d'`，它们没有出现在字符串的其他部分。
- `"ef"` 包含字符 `'e'` 和 `'f'`，它们没有出现在字符串的其他部分。

**示例 2：**

**输入：** s = "cdefdc", k = 3

**输出：** false

**解释：**

最多可以找到 2 个互不重叠的特殊子字符串：`"e"` 和 `"f"`。由于 `k = 3`，输出为 `false`。

**示例 3：**

**输入：** s = "abeabe", k = 0

**输出：** true

**提示：**

- `2 <= n == s.length <= 5 * 104`
- `0 <= k <= 26`
- `s` 仅由小写英文字母组成。

## English Statement

Given a string `s` of length `n` and an integer `k`, determine whether it is possible to select `k` disjoint **special substrings**.

A **special substring** is a substring where:

- Any character present inside the substring should not appear outside it in the string.
- The substring is not the entire string `s`.

**Note** that all `k` substrings must be disjoint, meaning they cannot overlap.

Return `true` if it is possible to select `k` such disjoint special substrings; otherwise, return `false`.

**Example 1:**

**Input:** s = "abcdbaefab", k = 2

**Output:** true

**Explanation:**

- We can select two disjoint special substrings: `"cd"` and `"ef"`.
- `"cd"` contains the characters `'c'` and `'d'`, which do not appear elsewhere in `s`.
- `"ef"` contains the characters `'e'` and `'f'`, which do not appear elsewhere in `s`.

**Example 2:**

**Input:** s = "cdefdc", k = 3

**Output:** false

**Explanation:**

There can be at most 2 disjoint special substrings: `"e"` and `"f"`. Since `k = 3`, the output is `false`.

**Example 3:**

**Input:** s = "abeabe", k = 0

**Output:** true

**Constraints:**

- `2 <= n == s.length <= 5 * 104`
- `0 <= k <= 26`
- `s` consists only of lowercase English letters.

## Hints

- There are at most 26 start points (which are the first occurrence of each letter) and at most 26 end points (which are the last occurrence of each letter) of the substring.
- Starting from each character, build the smallest special substring interval containing it.
- Use dynamic programming on the obtained intervals to check if it's possible to pick at least `k` disjoint intervals.

## Similar Questions

- [查找最长的自包含子串](https://leetcode.cn/problems/find-longest-self-contained-substring/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def maxSubstringLength(self, s: str, k: int) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool maxSubstringLength(string s, int k) {
        
    }
};
```
