---
id: "3816"
slug: "lexicographically-smallest-string-after-deleting-duplicate-characters"
difficulty: "Hard"
category: "Algorithms"
tags: ["stack","greedy","hash-table","string","monotonic-stack"]
ac_rate: 36.55826558265583
likes: 7
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/lexicographically-smallest-string-after-deleting-duplicate-characters/"
leetcode_com_url: "https://leetcode.com/problems/lexicographically-smallest-string-after-deleting-duplicate-characters/"
---

# 3816. 删除重复字符后的字典序最小字符串 / Lexicographically Smallest String After Deleting Duplicate Characters

## 中文题目

给你一个字符串 `s`，它由小写英文字母组成。

你可以进行如下操作任意次（可能为零次）：

- 选择当前字符串 `s` 中 **至少出现两次** 的任意一个字母并删除其中的一次出现。

返回可以通过这种方式形成的 **字典序最小** 的结果字符串。

如果字符串 `a` 的某个位置与字符串 `b` 不同，且 `a` 在该位置的字母比 `b` 对应位置的字母在字母表中更靠前，则 `a` 被认为是 **字典序更小** 的字符串。如果 `a` 的前 `min(a.length, b.length)` 个字符都与 `b` 相同，则较短的字符串字典序更小。

**示例 1：**

**输入:** s = "aaccb"

**输出:** "aacb"

**解释:**

可以形成字符串 `"acb"`、`"aacb"`、`"accb"` 和 `"aaccb"`。其中 `"aacb"` 是字典序最小的。

例如，可以选择字母 `'c'` 并删除它的第一次出现，得到 `"aacb"`。

**示例 2：**

**输入:** s = "z"

**输出:** "z"

**解释:**

无法进行任何操作。只能形成字符串 `"z"`。

**提示：**

- `1 <= s.length <= 105`
- `s` 仅包含小写英文字母。

## English Statement

You are given a string `s` that consists of lowercase English letters.

You can perform the following operation any number of times (possibly zero times):

- Choose any letter that appears **at least twice** in the current string `s` and delete any **one** occurrence.

Return the **lexicographically smallest** resulting string that can be formed this way.

**Example 1:**

**Input:** s = "aaccb"

**Output:** "aacb"

**Explanation:**

We can form the strings `"acb"`, `"aacb"`, `"accb"`, and `"aaccb"`. `"aacb"` is the lexicographically smallest one.

For example, we can obtain `"aacb"` by choosing `'c'` and deleting its first occurrence.

**Example 2:**

**Input:** s = "z"

**Output:** "z"

**Explanation:**

We cannot perform any operations. The only string we can form is `"z"`.

**Constraints:**

- `1 <= s.length <= 105`
- `s` contains lowercase English letters only.

## Hints

- Solve greedily.
- Each distinct letter must appear at least once in the final string.
- For each letter, maintain a deque of its positions.
- At each step, try letters from `'a'` to `'z'` and pick the smallest letter whose earliest position lies within a safe window.
- Do not pick an occurrence if choosing it would make some other letter impossible to keep.
- Mark positions as used and repeat, always minimizing the next chosen character.

## Similar Questions

- [去除重复字母](https://leetcode.cn/problems/remove-duplicate-letters/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def lexSmallestAfterDeletion(self, s: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string lexSmallestAfterDeletion(string s) {
        
    }
};
```
