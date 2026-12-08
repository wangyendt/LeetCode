---
id: "3992"
slug: "rearrange-string-to-avoid-character-pair"
difficulty: "Easy"
category: "Algorithms"
tags: ["two-pointers","string","sorting"]
ac_rate: 82.25735617039965
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/rearrange-string-to-avoid-character-pair/"
leetcode_com_url: "https://leetcode.com/problems/rearrange-string-to-avoid-character-pair/"
---

# 3992. 重新排列字符串以避免字符对 / Rearrange String to Avoid Character Pair

## 中文题目

给你一个字符串 `s` 和两个 **不同** 的小写英文字母 `x` 和 `y`。

重新排列 `s` 中的字符来构造一个新的字符串 `t`，使得：

- `t` 是 `s` 的一个 **排列**。
- 在 `t` 中，所有 `y` 都必须在所有 `x` **之前**。

返回 **任意** 一个有效的字符串 `t`。

**排列** 是对一个字符串中所有字符的重新排列。

**示例 1：**

**输入：** s = "aabc", x = "a", y = "c"

**输出：** "cbaa"

**解释：**

字符串 `"cbaa"` 是 `"aabc"` 的一个排列，且每次出现的 `'c'` 都在每次出现的 `'a'` 之前。

**示例 2：**

**输入：** s = "dcab", x = "d", y = "b"

**输出：** "cabd"

**解释：**

字符串 `"cabd"` 是 `"dcab"` 的一个排列，且每次出现的 `'b'` 都在每次出现的 `'d'` 之前。

**示例 3：**

**输入：** s = "axe", x = "o", y = "x"

**输出：** "axe"

**解释：**

字符串 `"axe"` 已经有效。因为 `'o'` 没有在字符串中出现，所以自动满足要求的条件。

**提示：**

- `1 <= s.length <= 100`
- `s` 仅由小写英文字母组成。
- `x` 和 `y` 都是小写英文字母。
- `x != y`

## English Statement

You are given a string `s` and two distinct lowercase English letters `x` and `y`.

Rearrange the characters of `s` to construct a new string `t` such that:

- `t` is a permutation of `s`.
- Every occurrence of `y` appears before every occurrence of `x` in `t`.

Return any valid string `t`.

**Example 1:**

**Input:** s = "aabc", x = "a", y = "c"

**Output:** "cbaa"

**Explanation:**

The string `"cbaa"` is a permutation of `"aabc"`, and every occurrence of `'c'` appears before every occurrence of `'a'`.

**Example 2:**

**Input:** s = "dcab", x = "d", y = "b"

**Output:** "cabd"

**Explanation:**

The string `"cabd"` is a permutation of `"dcab"`, and every occurrence of `'b'` appears before every occurrence of `'d'`.

**Example 3:**

**Input:** s = "axe", x = "o", y = "x"

**Output:** "axe"

**Explanation:**

The string `"axe"` is already valid. Since `'o'` does not occur in the string, the required condition is automatically satisfied.

**Constraints:**

- `1 <= s.length <= 100`
- `s` consists of lowercase English letters.
- `x` and `y` are lowercase English letters.
- `x != y`

## Hints

- Only the relative order between occurrences of `x` and `y` matters.
- One approach is to place all occurrences of `y` before all other characters, and place all occurrences of `x` after them.
- Another approach is to sort the characters of `s`. If `x < y`, sort in descending order; otherwise, sort in ascending order.

  After sorting this way, every occurrence of `y` will appear before every occurrence of `x`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def rearrangeString(self, s: str, x: str, y: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string rearrangeString(string s, char x, char y) {
        
    }
};
```
