---
id: "3983"
slug: "subsequence-after-one-replacement"
difficulty: "Medium"
category: "Algorithms"
tags: ["two-pointers","string"]
ac_rate: 29.153776160145586
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/subsequence-after-one-replacement/"
leetcode_com_url: "https://leetcode.com/problems/subsequence-after-one-replacement/"
---

# 3983. 一次替换后的子序列 / Subsequence After One Replacement

## 中文题目

给你两个由小写英文字母组成的字符串 `s` 和 `t`。

你最多可以选择 `s` 中的一个下标，并将该下标处的字符 **替换** 为任意小写英文字母。

如果可以使 `s` 成为 `t` 的一个 **子序列**，则返回 `true`；否则返回 `false`。

**子序列** 是指通过删除另一个字符串中的某些字符或不删除任何字符，并且不改变剩余字符相对顺序后得到的字符串。

**示例 1：**

**输入：** s = "cat", t = "chat"

**输出：** true

**解释：**

- 将 `s[1]` 从 `'a'` 替换为 `'h'`，得到字符串 `"cht"`。
- `"cht"` 是 `"chat"` 的子序列，因为可以按顺序匹配 `'c'`、`'h'` 和 `'t'`。

**示例 2：**

**输入：** s = "plane", t = "apple"

**输出：** false

**解释：**

- 字符 `'p'`、`'l'` 和 `'e'` 可以在 `t` 中匹配，但其余字符无法在保持所需顺序的前提下匹配。
- 即使替换 `s` 中的任意一个字符，也无法使 `s` 成为 `t` 的子序列。

**提示：**

- `1 <= s.length, t.length <= 105`
- `s` 和 `t` 仅由小写英文字母组成。

## English Statement

You are given two strings `s` and `t` consisting of lowercase English letters.

You may choose **at most** one index in `s` and replace the character at that index with any lowercase English letter.

Return `true` if it is possible to make `s` a subsequence of `t`; otherwise, return `false`.

**Example 1:**

**Input:** s = "cat", t = "chat"

**Output:** true

**Explanation:**

- Replace `s[1]` from `'a'` to `'h'`. The resulting string is `"cht"`.
- `"cht"` is a subsequence of `"chat"` because we can match `'c'`, `'h'`, and `'t'` in order.

**Example 2:**

**Input:** s = "plane", t = "apple"

**Output:** false

**Explanation:**

- The characters `'p'`, `'l'`, and `'e'` can be matched in `t`, but the remaining characters cannot be matched while preserving the required order.
- Even after replacing any one character in `s`, it is impossible to make `s` a subsequence of `t`.

**Constraints:**

- `1 <= s.length, t.length <= 105`
- `s` and `t` consist only of lowercase English letters.

## Hints

- If `s.length > t.length`, the answer is `false`.
- First check whether `s` is already a subsequence of `t`.
- For each index `i` in `s`, compute the earliest position in `t` after matching `s[0..i-1]`, and the latest position in `t` before matching `s[i+1..s.length - 1]`.
- Try each index `i` of `s` as the character to replace. The characters before `i` and after `i` must still be matchable in order inside `t`, with at least one unused position between them for the replaced character.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool canMakeSubsequence(string s, string t) {
        
    }
};
```
