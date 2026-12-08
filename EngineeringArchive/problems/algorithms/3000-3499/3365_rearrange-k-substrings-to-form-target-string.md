---
id: "3365"
slug: "rearrange-k-substrings-to-form-target-string"
difficulty: "Medium"
category: "Algorithms"
tags: ["hash-table","string","sorting"]
ac_rate: 46.3603225450127
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/rearrange-k-substrings-to-form-target-string/"
leetcode_com_url: "https://leetcode.com/problems/rearrange-k-substrings-to-form-target-string/"
---

# 3365. 重排子字符串以形成目标字符串 / Rearrange K Substrings to Form Target String

## 中文题目

给你两个字符串 `s` 和 `t`（它们互为字母异位词），以及一个整数 `k`。

你的任务是判断是否可以将字符串 `s` 分割成 `k` 个等长的子字符串，然后重新排列这些子字符串，并以任意顺序连接它们，使得最终得到的新字符串与给定的字符串 `t` 相匹配。

如果可以做到，返回 `true`；否则，返回 `false`。

**字母异位词** 是指由另一个单词或短语的所有字母重新排列形成的单词或短语，使用所有原始字母恰好一次。

**子字符串** 是字符串中的一个连续 **非空** 字符序列。

**示例 1：**

**输入：** s = "abcd", t = "cdab", k = 2

**输出：** true

**解释：**

- 将 `s` 分割成 2 个长度为 2 的子字符串：`["ab", "cd"]`。
- 重新排列这些子字符串为 `["cd", "ab"]`，然后连接它们得到 `"cdab"`，与 `t` 相匹配。

**示例 2：**

**输入：** s = "aabbcc", t = "bbaacc", k = 3

**输出：** true

**解释：**

- 将 `s` 分割成 3 个长度为 2 的子字符串：`["aa", "bb", "cc"]`。
- 重新排列这些子字符串为 `["bb", "aa", "cc"]`，然后连接它们得到 `"bbaacc"`，与 `t` 相匹配。

**示例 3：**

**输入：** s = "aabbcc", t = "bbaacc", k = 2

**输出：** false

**解释：**

- 将 `s` 分割成 2 个长度为 3 的子字符串：`["aab", "bcc"]`。
- 这些子字符串无法重新排列形成 `t = "bbaacc"`，所以输出 `false`。

**提示：**

- `1 <= s.length == t.length <= 2 * 105`
- `1 <= k <= s.length`
- `s.length` 能被 `k` 整除。
- `s` 和 `t` 仅由小写英文字母组成。
- 输入保证 `s` 和 `t` 互为字母异位词。

## English Statement

You are given two strings `s` and `t`, both of which are anagrams of each other, and an integer `k`.

Your task is to determine whether it is possible to split the string `s` into `k` equal-sized substrings, rearrange the substrings, and concatenate them in *any order* to create a new string that matches the given string `t`.

Return `true` if this is possible, otherwise, return `false`.

An **anagram** is a word or phrase formed by rearranging the letters of a different word or phrase, using all the original letters exactly once.

A **substring** is a contiguous **non-empty** sequence of characters within a string.

**Example 1:**

**Input:** s = "abcd", t = "cdab", k = 2

**Output:** true

**Explanation:**

- Split `s` into 2 substrings of length 2: `["ab", "cd"]`.
- Rearranging these substrings as `["cd", "ab"]`, and then concatenating them results in `"cdab"`, which matches `t`.

**Example 2:**

**Input:** s = "aabbcc", t = "bbaacc", k = 3

**Output:** true

**Explanation:**

- Split `s` into 3 substrings of length 2: `["aa", "bb", "cc"]`.
- Rearranging these substrings as `["bb", "aa", "cc"]`, and then concatenating them results in `"bbaacc"`, which matches `t`.

**Example 3:**

**Input:** s = "aabbcc", t = "bbaacc", k = 2

**Output:** false

**Explanation:**

- Split `s` into 2 substrings of length 3: `["aab", "bcc"]`.
- These substrings cannot be rearranged to form `t = "bbaacc"`, so the output is `false`.

**Constraints:**

- `1 <= s.length == t.length <= 2 * 105`
- `1 <= k <= s.length`
- `s.length` is divisible by `k`.
- `s` and `t` consist only of lowercase English letters.
- The input is generated such that `s` and `t` are anagrams of each other.

## Hints

- Split `s` into `k` equal-sized substrings, use a map to track frequencies, and check if rearranging them can form `t`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def isPossibleToRearrange(self, s: str, t: str, k: int) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool isPossibleToRearrange(string s, string t, int k) {
        
    }
};
```
